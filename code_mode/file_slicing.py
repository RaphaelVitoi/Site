"""Selective document slicing (PDF, XLSX, text/JSONL) with visual chart/image warnings."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

import openpyxl
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.worksheet.worksheet import Worksheet
from pypdf import PdfReader

_RANGE_RE = re.compile(r"^([A-Za-z]{1,3})(\d+):([A-Za-z]{1,3})(\d+)$")
_MAX_XLSX_ROWS = 200
_MAX_XLSX_COLS = 30


def resolve_safe_path(raw_path: str, allowed_roots: tuple[Path, ...]) -> Path:
    """Resolve path and enforce containment within allowed_roots."""
    candidate = Path(raw_path).expanduser()
    if not candidate.is_absolute():
        candidate = (allowed_roots[0] / candidate) if allowed_roots else candidate
    resolved = candidate.resolve()
    for root in allowed_roots:
        if resolved.is_relative_to(root.resolve()):
            return resolved
    raise PermissionError(f"Access denied outside allowed workspace roots: {resolved}")


def _parse_page_spec(spec: str, total_pages: int) -> list[int]:
    """Parse 1-indexed page expressions like '1-3,7' into sorted unique indices."""
    if not spec.strip():
        return [1] if total_pages >= 1 else []
    pages: set[int] = set()
    for part in spec.split(","):
        token = part.strip()
        if not token:
            continue
        if "-" in token:
            left, right = token.split("-", 1)
            start = max(1, int(left.strip()))
            end = min(total_pages, int(right.strip()))
            if start <= end:
                pages.update(range(start, end + 1))
        else:
            num = int(token)
            if 1 <= num <= total_pages:
                pages.add(num)
    return sorted(pages)


def _flatten_outline(outline: list[Any], depth: int = 0) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for node in outline:
        if isinstance(node, list):
            items.extend(_flatten_outline(node, depth + 1))
        else:
            title = getattr(node, "title", str(node))
            items.append({"title": str(title), "depth": depth})
            if len(items) >= 60:
                break
    return items[:60]


def _page_image_count(page: Any) -> int:
    try:
        return len(page.images)
    except Exception:  # noqa: BLE001
        return 0


def _slice_pdf_toc(reader: PdfReader, path: Path) -> dict[str, Any]:
    total = len(reader.pages)
    raw_outline = getattr(reader, "outline", []) or []
    outline = _flatten_outline(raw_outline) if isinstance(raw_outline, list) else []
    previews: list[dict[str, Any]] = []
    pages_with_images: list[int] = []
    for idx, page in enumerate(reader.pages, start=1):
        img_count = _page_image_count(page)
        if img_count > 0:
            pages_with_images.append(idx)
        if idx <= 10:
            text = (page.extract_text() or "").strip()
            lines = [ln.strip() for ln in text.splitlines() if ln.strip()][:2]
            previews.append({"page": idx, "preview": " | ".join(lines)[:200], "images": img_count})
    return {
        "kind": "pdf",
        "mode": "toc",
        "path": str(path),
        "page_count": total,
        "outline": outline,
        "page_previews": previews,
        "pages_with_images": pages_with_images,
        "visual_warning": (
            "Pages with embedded images/charts require image-mode inspection; text extraction skips figures."
            if pages_with_images
            else ""
        ),
    }


def _slice_pdf_pages(reader: PdfReader, path: Path, pages: str, max_chars: int) -> dict[str, Any]:
    total = len(reader.pages)
    selected = _parse_page_spec(pages, total)
    chunks: list[dict[str, Any]] = []
    remaining = max(200, max_chars)
    truncated = False
    pages_with_images: list[int] = []
    for page_num in selected:
        page = reader.pages[page_num - 1]
        img_count = _page_image_count(page)
        if img_count > 0:
            pages_with_images.append(page_num)
        text = (page.extract_text() or "").strip()
        if len(text) > remaining:
            text = text[:remaining]
            truncated = True
        remaining = max(0, remaining - len(text))
        chunks.append({"page": page_num, "images": img_count, "text": text})
        if remaining == 0:
            truncated = True
            break

    return {
        "kind": "pdf",
        "mode": "pages",
        "path": str(path),
        "page_count": total,
        "selected_pages": selected,
        "pages": chunks,
        "truncated": truncated,
        "pages_with_images": pages_with_images,
        "visual_warning": (
            f"Pages {pages_with_images} contain images/diagrams; inspect visually if chart values are needed."
            if pages_with_images
            else ""
        ),
    }


def slice_pdf(
    path: Path,
    *,
    mode: str = "toc",
    pages: str = "",
    max_chars: int = 4000,
) -> dict[str, Any]:
    """Read only TOC or targeted pages from a PDF, flagging embedded visual figures."""
    reader = PdfReader(str(path))
    if mode == "toc":
        return _slice_pdf_toc(reader, path)
    return _slice_pdf_pages(reader, path, pages, max_chars)


def _parse_cell_range(cell_range: str, max_row: int, max_col: int) -> tuple[int, int, int, int]:
    cleaned = cell_range.strip()
    if not cleaned:
        return 1, min(max_row, 30), 1, min(max_col, 12)
    match = _RANGE_RE.fullmatch(cleaned)
    if not match:
        raise ValueError(f"Invalid cell_range {cell_range!r}; expected e.g. 'A1:F25'.")
    c1 = column_index_from_string(match.group(1).upper())
    r1 = int(match.group(2))
    c2 = column_index_from_string(match.group(3).upper())
    r2 = int(match.group(4))
    if r1 > r2 or c1 > c2 or r1 < 1 or c1 < 1:
        raise ValueError(f"Invalid inverted cell_range {cell_range!r}.")
    r2 = min(r2, r1 + _MAX_XLSX_ROWS - 1)
    c2 = min(c2, c1 + _MAX_XLSX_COLS - 1)
    return r1, r2, c1, c2


def _slice_xlsx_toc(wb: Any, path: Path) -> dict[str, Any]:
    sheets_info: list[dict[str, Any]] = []
    sheets_with_charts: list[str] = []
    for title in wb.sheetnames:
        ws = wb[title]
        if not isinstance(ws, Worksheet):
            sheets_info.append({"name": title, "kind": "chartsheet", "charts": 1})
            sheets_with_charts.append(title)
            continue
        charts_count = len(getattr(ws, "_charts", []))
        if charts_count > 0:
            sheets_with_charts.append(title)
        max_col = int(ws.max_column or 1)
        max_row = int(ws.max_row or 1)
        headers = [ws.cell(1, col).value for col in range(1, min(max_col, 20) + 1)]
        sheets_info.append(
            {
                "name": title,
                "max_row": max_row,
                "max_column": max_col,
                "headers_row1": headers,
                "charts": charts_count,
            }
        )
    return {
        "kind": "xlsx",
        "mode": "toc",
        "path": str(path),
        "sheets": sheets_info,
        "sheets_with_charts": sheets_with_charts,
        "visual_warning": (
            f"Sheets {sheets_with_charts} contain charts not visible in cell text extraction."
            if sheets_with_charts
            else ""
        ),
    }


def _slice_xlsx_range(
    wb: Any,
    path: Path,
    sheet: str,
    cell_range: str,
    max_chars: int,
) -> dict[str, Any]:
    target_name = sheet.strip() or wb.sheetnames[0]
    if target_name not in wb.sheetnames:
        raise ValueError(f"Unknown sheet {target_name!r}; available: {wb.sheetnames}")
    ws = wb[target_name]
    if not isinstance(ws, Worksheet):
        raise ValueError(f"Sheet {target_name!r} is a chartsheet without tabular cells; inspect visually.")
    max_row = int(ws.max_row or 1)
    max_col = int(ws.max_column or 1)
    r1, r2, c1, c2 = _parse_cell_range(cell_range, max(max_row, 1), max(max_col, 1))
    rows: list[list[Any]] = []
    used_chars = 0
    truncated = False
    for r in range(r1, r2 + 1):
        row_vals = [ws.cell(r, c).value for c in range(c1, c2 + 1)]
        row_len = len(str(row_vals))
        if used_chars + row_len > max(200, max_chars) and rows:
            truncated = True
            break
        rows.append(row_vals)
        used_chars += row_len
    charts_count = len(getattr(ws, "_charts", []))
    return {
        "kind": "xlsx",
        "mode": "range",
        "path": str(path),
        "sheet": target_name,
        "range": f"{get_column_letter(c1)}{r1}:{get_column_letter(c2)}{r2}",
        "rows": rows,
        "truncated": truncated,
        "charts": charts_count,
        "visual_warning": (
            f"Sheet {target_name!r} contains {charts_count} chart(s); cell slicing does not read chart graphics."
            if charts_count > 0
            else ""
        ),
    }


def slice_xlsx(
    path: Path,
    *,
    mode: str = "toc",
    sheet: str = "",
    cell_range: str = "",
    max_chars: int = 4000,
) -> dict[str, Any]:
    """Read sheet index or bounded cell range from XLSX while flagging embedded charts."""
    wb = openpyxl.load_workbook(str(path), read_only=False, data_only=True)
    try:
        if mode == "toc":
            return _slice_xlsx_toc(wb, path)
        return _slice_xlsx_range(wb, path, sheet, cell_range, max_chars)
    finally:
        wb.close()


def slice_text(
    path: Path,
    *,
    start_line: int = 1,
    end_line: int = 100,
    max_chars: int = 4000,
) -> dict[str, Any]:
    """Read a bounded line window from text, Markdown, JSON, JSONL, or CSV files."""
    start = max(1, start_line)
    end = max(start, min(end_line, start + 400))
    selected: list[str] = []
    total_lines = 0
    used = 0
    truncated = False
    limit = max(200, max_chars)
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for idx, line in enumerate(handle, start=1):
            total_lines = idx
            if start <= idx <= end:
                if used + len(line) > limit:
                    remaining = max(0, limit - used)
                    if remaining > 0:
                        selected.append(line[:remaining])
                    truncated = True
                    used = limit
                elif not truncated:
                    selected.append(line)
                    used += len(line)
    return {
        "kind": "text",
        "path": str(path),
        "total_lines": total_lines,
        "start_line": start,
        "end_line": min(end, total_lines),
        "content": "".join(selected),
        "truncated": truncated,
    }


def slice_document(
    raw_path: str,
    *,
    allowed_roots: tuple[Path, ...],
    mode: str = "toc",
    pages: str = "",
    sheet: str = "",
    cell_range: str = "",
    start_line: int = 1,
    end_line: int = 100,
    max_chars: int = 4000,
) -> dict[str, Any]:
    """Dispatch selective slicing by file extension under strict root containment."""
    resolved = resolve_safe_path(raw_path, allowed_roots)
    if not resolved.is_file():
        raise FileNotFoundError(f"Document not found: {resolved}")
    suffix = resolved.suffix.lower()
    if suffix == ".pdf":
        return slice_pdf(resolved, mode=mode, pages=pages, max_chars=max_chars)
    if suffix in {".xlsx", ".xlsm"}:
        return slice_xlsx(resolved, mode=mode, sheet=sheet, cell_range=cell_range, max_chars=max_chars)
    return slice_text(resolved, start_line=start_line, end_line=end_line, max_chars=max_chars)
