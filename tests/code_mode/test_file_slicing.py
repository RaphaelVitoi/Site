"""Tests for selective document slicing (PDF, XLSX with charts, text, and path traversal guard)."""

from __future__ import annotations

from pathlib import Path

import openpyxl
from openpyxl.chart import BarChart, Reference
from pypdf import PdfWriter
import pytest

from code_mode.file_slicing import slice_document


def test_slice_xlsx_toc_range_and_chart_warning(tmp_path: Path) -> None:
    xlsx_path = tmp_path / "metrics.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    assert ws is not None
    ws.title = "Revenue"
    ws.append(["Tier", "Region", "OpenTickets"])
    ws.append(["gold", "EU", 12])
    ws.append(["silver", "US", 7])

    chart = BarChart()
    data = Reference(ws, min_col=3, min_row=1, max_row=3)
    chart.add_data(data, titles_from_data=True)
    ws.add_chart(chart, "E2")
    wb.save(xlsx_path)

    toc = slice_document(str(xlsx_path), allowed_roots=(tmp_path,), mode="toc")
    assert toc["kind"] == "xlsx"
    assert toc["sheets_with_charts"] == ["Revenue"]
    assert "chart" in toc["visual_warning"].lower()

    sliced = slice_document(
        str(xlsx_path),
        allowed_roots=(tmp_path,),
        mode="range",
        sheet="Revenue",
        cell_range="A1:C3",
    )
    assert sliced["rows"] == [["Tier", "Region", "OpenTickets"], ["gold", "EU", 12], ["silver", "US", 7]]
    assert sliced["charts"] == 1
    assert sliced["visual_warning"]


def test_slice_pdf_toc_and_pages(tmp_path: Path) -> None:
    pdf_path = tmp_path / "report.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.add_blank_page(width=200, height=200)
    writer.add_outline_item(title="Executive Summary", page_number=0)
    writer.add_outline_item(title="Appendix", page_number=1)
    with pdf_path.open("wb") as fh:
        writer.write(fh)

    toc = slice_document(str(pdf_path), allowed_roots=(tmp_path,), mode="toc")
    assert toc["kind"] == "pdf"
    assert toc["page_count"] == 2
    assert len(toc["outline"]) == 2

    pages = slice_document(str(pdf_path), allowed_roots=(tmp_path,), mode="pages", pages="2")
    assert pages["selected_pages"] == [2]
    assert len(pages["pages"]) == 1


def test_slice_text_and_reject_path_traversal(tmp_path: Path) -> None:
    workspace = tmp_path / "workspace"
    outside = tmp_path / "outside.txt"
    workspace.mkdir()
    outside.write_text("secret", encoding="utf-8")

    notes = workspace / "notes.jsonl"
    notes.write_text("\n".join(f'{{"line": {i}}}' for i in range(1, 21)), encoding="utf-8")

    res = slice_document(str(notes), allowed_roots=(workspace,), start_line=5, end_line=7)
    assert res["total_lines"] == 20
    assert res["start_line"] == 5
    assert res["end_line"] == 7
    assert '"line": 6' in res["content"]

    with pytest.raises(PermissionError, match="outside allowed"):
        slice_document(str(outside), allowed_roots=(workspace,))
