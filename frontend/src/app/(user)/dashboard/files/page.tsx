'use client';

import { useState, useEffect, useRef, useMemo, useCallback } from 'react';
import { useVirtualizer } from '@tanstack/react-virtual';
import { fetchJson, isAbortError } from '@/lib/client-fetch';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import {
  UniversalDocumentViewer,
  formatFileSize as formatSize,
  type FileCategory,
  type FileItem,
  type FileContent,
} from '@/components/files/UniversalDocumentViewer';

interface SourceTree {
  source: string;
  kind?: string;
  description?: string;
  path: string;
  total_count?: number;
  truncated?: boolean;
  files: FileItem[];
}

type QuickFilter = 'all' | 'docs' | 'governance' | 'skills' | 'code';
type ExplorerViewMode = 'tree' | 'list';

interface FolderNode {
  readonly name: string;
  readonly fullPath: string;
  readonly folders: FolderNode[];
  readonly files: FileItem[];
  readonly fileCount: number;
}

const EXPLORER_STATE_KEY = 'files-explorer-state-v1';

interface ExplorerPersistedState {
  readonly expandedFolders: Record<string, boolean>;
  readonly collapsedSources: Record<string, boolean>;
  readonly viewMode: ExplorerViewMode;
}

function loadExplorerState(): ExplorerPersistedState {
  const fallback: ExplorerPersistedState = {
    expandedFolders: {},
    collapsedSources: {},
    viewMode: 'tree',
  };
  if (typeof window === 'undefined') return fallback;
  try {
    const raw = window.localStorage.getItem(EXPLORER_STATE_KEY);
    if (!raw) return fallback;
    const parsed = JSON.parse(raw) as Partial<ExplorerPersistedState>;
    return {
      expandedFolders:
        parsed.expandedFolders && typeof parsed.expandedFolders === 'object' ? parsed.expandedFolders : {},
      collapsedSources:
        parsed.collapsedSources && typeof parsed.collapsedSources === 'object' ? parsed.collapsedSources : {},
      viewMode: parsed.viewMode === 'list' ? 'list' : 'tree',
    };
  } catch {
    return fallback;
  }
}

const QUICK_FILTER_OPTIONS: readonly { readonly id: QuickFilter; readonly label: string; readonly icon: string }[] = [
  { id: 'all', label: 'Todos', icon: 'fa-layer-group' },
  { id: 'docs', label: 'Docs', icon: 'fa-book-open' },
  { id: 'governance', label: 'Governança', icon: 'fa-shield-halved' },
  { id: 'skills', label: 'Skills', icon: 'fa-wand-magic-sparkles' },
  { id: 'code', label: 'Código', icon: 'fa-code' },
];

const DOC_EXTS = new Set(['.md', '.mdx', '.txt', '.rst', '.pdf', '.docx', '.odt', '.doc']);
const CODE_EXTS = new Set([
  '.py',
  '.ts',
  '.tsx',
  '.js',
  '.jsx',
  '.json',
  '.yaml',
  '.yml',
  '.toml',
  '.ps1',
  '.sh',
  '.rs',
  '.sql',
  '.css',
]);
const GOVERNANCE_NAMES = new Set([
  'claude.md',
  'gemini.md',
  'agents.md',
  'workspace_index.md',
  'modus_operandi.md',
  'soul.md',
  'hermes.md',
  'devin.md',
  'manutencao.md',
  'fundamentos_sota.md',
  'cosmovisao_malha_sota_v8_gold.md',
  'handoff_sessao_sota_v8_gold.md',
]);

function getExtension(name: string): string {
  const idx = name.lastIndexOf('.');
  return idx > 0 ? name.slice(idx).toLowerCase() : '';
}

function inferCategoryFromName(name: string): FileCategory {
  const ext = getExtension(name);
  if (['.zip', '.rar', '.7z'].includes(ext)) return 'archive';
  if (['.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'].includes(ext)) return 'image';
  if (['.mp4', '.avi', '.mkv', '.mov', '.webm', '.mp3', '.wav', '.ogg', '.flac', '.m4a'].includes(ext)) return 'media';
  if (['.csv', '.xlsx', '.ods', '.xls'].includes(ext)) return 'spreadsheet';
  if (ext === '.pdf') return 'pdf';
  return 'text';
}

function getFileIcon(file: FileItem): string {
  const ext = file.ext || getExtension(file.name);
  if (ext === '.md' || ext === '.mdx') return 'fa-book-open text-sky-400';
  if (ext === '.json' || ext === '.yaml' || ext === '.yml' || ext === '.toml') return 'fa-sliders text-amber-300';
  switch (file.category) {
    case 'pdf':
      return 'fa-file-pdf text-red-400';
    case 'spreadsheet':
      return 'fa-file-excel text-emerald-400';
    case 'image':
      return 'fa-file-image text-cyan-400';
    case 'media':
      return 'fa-file-video text-rose-400';
    case 'archive':
      return 'fa-file-zipper text-yellow-500';
    default:
      return 'fa-file-code text-indigo-300';
  }
}

function getSourceIcon(src: SourceTree): string {
  if (src.kind === 'ecosystem' || src.source.startsWith('Ecosystem')) return 'fa-sitemap text-emerald-400';
  if (src.kind === 'onedrive' || src.source === 'OneDrive') return 'fa-cloud text-sky-400';
  if (src.kind === 'cloud' || src.source === 'GoogleDrive') return 'fa-cloud text-amber-400';
  if (src.kind === 'knowledge' || src.source === 'Cerebro') return 'fa-brain text-purple-400';
  return 'fa-folder text-accent-indigo-light';
}

function getSourceShortLabel(source: string): string {
  if (source.startsWith('Ecosystem')) return '.gemini';
  if (source === 'Project') return 'Site';
  if (source === 'GoogleDrive') return 'Google Drive';
  if (source === 'OneDrive') return 'OneDrive';
  return source;
}

function matchesQuickFilter(file: FileItem, filter: QuickFilter): boolean {
  if (filter === 'all') return true;
  const ext = file.ext || getExtension(file.name);
  const relLower = file.relative_path.toLowerCase();
  const nameLower = file.name.toLowerCase();

  if (filter === 'docs') {
    return DOC_EXTS.has(ext);
  }
  if (filter === 'governance') {
    return (
      GOVERNANCE_NAMES.has(nameLower) ||
      relLower.startsWith('nucleo/') ||
      relLower.startsWith('memoria/') ||
      relLower.startsWith('governance/') ||
      relLower.startsWith('policies/') ||
      relLower.startsWith('.claude/') ||
      relLower.includes('/rules')
    );
  }
  if (filter === 'skills') {
    return (
      relLower.startsWith('.agents/') ||
      relLower.startsWith('skills/') ||
      relLower.startsWith('skills_library/') ||
      relLower.startsWith('agents/') ||
      relLower.includes('/skills/')
    );
  }
  return CODE_EXTS.has(ext);
}

interface MutableFolderNode {
  name: string;
  fullPath: string;
  foldersMap: Map<string, MutableFolderNode>;
  files: FileItem[];
}

function finalizeFolderNode(node: MutableFolderNode): FolderNode {
  const folders = Array.from(node.foldersMap.values())
    .map(finalizeFolderNode)
    .sort((a, b) => a.name.localeCompare(b.name));
  const files = [...node.files].sort((a, b) => a.name.localeCompare(b.name));
  const nestedCount = folders.reduce((acc, f) => acc + f.fileCount, 0);
  return {
    name: node.name,
    fullPath: node.fullPath,
    folders,
    files,
    fileCount: files.length + nestedCount,
  };
}

function buildFolderTree(files: readonly FileItem[]): FolderNode {
  const root: MutableFolderNode = {
    name: '',
    fullPath: '',
    foldersMap: new Map(),
    files: [],
  };

  for (const file of files) {
    const parts = file.relative_path.split('/').filter(Boolean);
    if (parts.length <= 1) {
      root.files.push(file);
      continue;
    }
    let current = root;
    for (let i = 0; i < parts.length - 1; i++) {
      const seg = parts[i];
      if (!seg) continue;
      const nextPath = current.fullPath ? `${current.fullPath}/${seg}` : seg;
      let nextNode = current.foldersMap.get(seg);
      if (!nextNode) {
        nextNode = {
          name: seg,
          fullPath: nextPath,
          foldersMap: new Map(),
          files: [],
        };
        current.foldersMap.set(seg, nextNode);
      }
      current = nextNode;
    }
    current.files.push(file);
  }

  return finalizeFolderNode(root);
}

function resolvePosixPath(baseFilePath: string, relativeHref: string): string | null {
  const cleanHref = relativeHref.split('#')[0]?.split('?')[0]?.trim();
  if (!cleanHref) return null;

  let decodedHref = cleanHref;
  try {
    decodedHref = decodeURIComponent(cleanHref);
  } catch {
    // Mantém string original se percent-encoding for inválido
  }

  const normalizedBase = baseFilePath.replaceAll('\\', '/');
  const lastSlash = normalizedBase.lastIndexOf('/');
  const baseDir = lastSlash >= 0 ? normalizedBase.slice(0, lastSlash) : '';
  const combined = decodedHref.startsWith('/') ? decodedHref : `${baseDir}/${decodedHref}`;

  const segments = combined.split('/');
  const resolved: string[] = [];
  const drivePrefix = /^[a-zA-Z]:$/.test(segments[0] || '') ? segments.shift() || '' : '';

  for (const seg of segments) {
    if (!seg || seg === '.') continue;
    if (seg === '..') {
      if (resolved.length > 0) resolved.pop();
      continue;
    }
    resolved.push(seg);
  }

  return drivePrefix ? `${drivePrefix}/${resolved.join('/')}` : `/${resolved.join('/')}`;
}

function resolveFileFromInitialPath(tree: readonly SourceTree[], initialPath: string): FileItem {
  const normalizedTarget = initialPath.replaceAll('\\', '/').toLowerCase();
  const matched = tree
    .flatMap((source) => source.files)
    .find((file) => {
      return file.path.replaceAll('\\', '/').toLowerCase() === normalizedTarget;
    });
  if (matched) return matched;

  const name = initialPath.split(/[/\\]/).pop() || initialPath;
  return {
    name,
    path: initialPath,
    relative_path: name,
    category: inferCategoryFromName(name),
    size: 0,
  };
}

function setFilesFromResponse(
  data: { status: string; tree: SourceTree[]; error?: string },
  setTree: (tree: SourceTree[]) => void,
  setSelectedFile: (file: FileItem) => void,
): string | null {
  if (data.status !== 'SUCCESS') return data.error || 'Falha ao obter lista de arquivos.';
  setTree(data.tree);
  if (typeof window === 'undefined') return null;
  const initialPath = new URLSearchParams(window.location.search).get('path')?.trim();
  if (initialPath) setSelectedFile(resolveFileFromInitialPath(data.tree, initialPath));
  return null;
}

const FILE_VIRTUALIZATION_THRESHOLD = 40;

interface FileActionResult {
  readonly ok: boolean;
  readonly error?: string;
}

async function postFilesApi(endpoint: string, body: Record<string, unknown>): Promise<FileActionResult> {
  try {
    const res = await fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = (await res.json().catch(() => null)) as { status?: string; error?: string } | null;
    if (!res.ok || data?.status === 'ERROR') {
      return { ok: false, error: data?.error || `Falha na operação (${res.status}).` };
    }
    return { ok: true };
  } catch {
    return { ok: false, error: 'Falha de conexão com a API de arquivos.' };
  }
}

function joinVirtualPath(dirPath: string, name: string): string {
  const cleanDir = trimTrailingSeparators(dirPath);
  const cleanName = trimLeadingSeparators(name.trim());
  return `${cleanDir}/${cleanName}`;
}

function trimTrailingSeparators(value: string): string {
  let end = value.length;
  while (end > 0 && (value[end - 1] === '/' || value[end - 1] === '\\')) end -= 1;
  return value.slice(0, end);
}

function trimLeadingSeparators(value: string): string {
  let start = 0;
  while (start < value.length && (value[start] === '/' || value[start] === '\\')) start += 1;
  return value.slice(start);
}

function stripTrailingPeriods(value: string): string {
  let end = value.length;
  while (end > 0 && value[end - 1] === '.') end -= 1;
  return value.slice(0, end);
}

const FILE_TEMPLATES: readonly { id: string; label: string; content: string }[] = [
  { id: 'empty', label: 'Vazio', content: '' },
  {
    id: 'markdown',
    label: 'Documento Markdown',
    content: '# Título\n\nEscreva aqui...\n',
  },
  {
    id: 'python',
    label: 'Script Python',
    content: '"""Módulo SOTA."""\n\n\ndef main() -> None:\n    pass\n\n\nif __name__ == "__main__":\n    main()\n',
  },
  { id: 'json', label: 'JSON', content: '{\n  \n}\n' },
  { id: 'text', label: 'Texto simples', content: '' },
];

function FileTreeItemButton({
  file,
  isSelected,
  showRelativePath,
  onSelectFile,
  onDeleteFile,
}: {
  readonly file: FileItem;
  readonly isSelected: boolean;
  readonly showRelativePath?: boolean;
  readonly onSelectFile: (file: FileItem) => void;
  readonly onDeleteFile?: ((file: FileItem) => void) | undefined;
}) {
  return (
    <div className="group relative [contain-intrinsic-size:auto_34px] [content-visibility:auto]">
      <button
        type="button"
        onClick={() => onSelectFile(file)}
        title={file.relative_path}
        className={`flex w-full items-center justify-between rounded px-2 py-1.5 text-left transition-all ${
          isSelected
            ? 'bg-accent-indigo/20 border-accent-indigo/40 border text-white'
            : 'text-text-muted border border-transparent hover:bg-white/5 hover:text-white'
        }`}
      >
        <div className="mr-2 flex min-w-0 items-center space-x-2 overflow-hidden">
          <i className={`fa-solid ${getFileIcon(file)} shrink-0 text-xs`}></i>
          <div className="min-w-0">
            <span className="block truncate text-xs">{file.name}</span>
            {showRelativePath && file.relative_path !== file.name && (
              <span className="text-text-muted/70 block truncate text-[9px]">{file.relative_path}</span>
            )}
          </div>
        </div>
        <span
          className={`text-text-muted shrink-0 text-[9px] transition-opacity duration-150 ${
            onDeleteFile ? 'group-hover:opacity-0' : ''
          }`}
        >
          {formatSize(file.size)}
        </span>
      </button>
      {onDeleteFile && (
        <button
          type="button"
          onClick={(e) => {
            e.stopPropagation();
            onDeleteFile(file);
          }}
          title={`Excluir ${file.name}`}
          aria-label={`Excluir ${file.name}`}
          className="text-text-muted absolute top-1/2 right-1 -translate-y-1/2 rounded p-1 opacity-0 transition-opacity group-hover:opacity-100 hover:bg-rose-500/20 hover:text-rose-300"
        >
          <i className="fa-solid fa-trash-can text-[10px]"></i>
        </button>
      )}
    </div>
  );
}

function VirtualizedFileList({
  files,
  selectedFile,
  onSelectFile,
}: {
  readonly files: readonly FileItem[];
  readonly selectedFile: FileItem | null;
  readonly onSelectFile: (file: FileItem) => void;
}) {
  const scrollRef = useRef<HTMLDivElement | null>(null);
  const virtualizer = useVirtualizer({
    count: files.length,
    getScrollElement: () => scrollRef.current,
    estimateSize: () => 38,
    overscan: 8,
  });

  return (
    <div ref={scrollRef} className="max-h-96 overflow-y-auto pr-1">
      <div className="relative w-full" style={{ height: `${virtualizer.getTotalSize()}px` }}>
        {virtualizer.getVirtualItems().map((virtualRow) => {
          const file = files[virtualRow.index];
          if (!file) return null;
          return (
            <div
              key={file.path}
              className="absolute top-0 left-0 w-full"
              style={{
                height: `${virtualRow.size}px`,
                transform: `translateY(${virtualRow.start}px)`,
              }}
            >
              <FileTreeItemButton
                file={file}
                isSelected={selectedFile?.path === file.path}
                showRelativePath={true}
                onSelectFile={onSelectFile}
              />
            </div>
          );
        })}
      </div>
    </div>
  );
}

interface FolderNodeActions {
  readonly onNewItem: (dirPath: string, kind: 'folder' | 'file') => void;
  readonly onDeleteNode: (target: { path: string; name: string; isDir: boolean }) => void;
}

function FolderBranch({
  source,
  node,
  sourcePath,
  selectedFile,
  expandedFolders,
  forceExpand,
  onToggleFolder,
  onSelectFile,
  nodeActions,
}: {
  readonly source: string;
  readonly node: FolderNode;
  readonly sourcePath: string;
  readonly selectedFile: FileItem | null;
  readonly expandedFolders: Record<string, boolean>;
  readonly forceExpand: boolean;
  readonly onToggleFolder: (key: string, expanded: boolean) => void;
  readonly onSelectFile: (file: FileItem) => void;
  readonly nodeActions?: FolderNodeActions | undefined;
}) {
  const folderKey = `${source}::${node.fullPath}`;
  const isExpanded = expandedFolders[folderKey] ?? forceExpand;
  const dirPath = joinVirtualPath(sourcePath, node.fullPath);

  return (
    <div className="space-y-0.5 [contain-intrinsic-size:auto_34px] [content-visibility:auto]">
      <div className="group/folder relative">
        <button
          type="button"
          onClick={() => onToggleFolder(folderKey, !isExpanded)}
          aria-expanded={isExpanded}
          className="flex w-full items-center justify-between rounded px-2 py-1 text-left transition-colors hover:bg-white/5"
        >
          <div className="flex min-w-0 items-center space-x-2">
            <i
              className={`fa-solid ${isExpanded ? 'fa-chevron-down' : 'fa-chevron-right'} text-text-muted text-[9px]`}
            ></i>
            <i className={`fa-solid ${isExpanded ? 'fa-folder-open' : 'fa-folder'} text-xs text-amber-400/80`}></i>
            <span className="truncate text-xs font-medium text-neutral-200 group-hover/folder:text-white">
              {node.name}
            </span>
          </div>
          <span className="text-text-muted shrink-0 rounded bg-white/5 px-1.5 py-0.5 text-[9px] transition-opacity duration-150 group-hover/folder:opacity-0">
            {node.fileCount}
          </span>
        </button>
        {nodeActions && (
          <div className="absolute top-1/2 right-1 flex -translate-y-1/2 items-center space-x-0.5 opacity-0 transition-opacity group-hover/folder:opacity-100">
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                nodeActions.onNewItem(dirPath, 'folder');
              }}
              title={`Nova pasta em ${node.name}`}
              aria-label={`Nova pasta em ${node.name}`}
              className="text-text-muted rounded p-1 hover:bg-white/10 hover:text-amber-300"
            >
              <i className="fa-solid fa-folder-plus text-[10px]"></i>
            </button>
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                nodeActions.onNewItem(dirPath, 'file');
              }}
              title={`Novo documento em ${node.name}`}
              aria-label={`Novo documento em ${node.name}`}
              className="text-text-muted rounded p-1 hover:bg-white/10 hover:text-sky-300"
            >
              <i className="fa-solid fa-file-circle-plus text-[10px]"></i>
            </button>
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                nodeActions.onDeleteNode({ path: dirPath, name: node.name, isDir: true });
              }}
              title={`Excluir pasta ${node.name}`}
              aria-label={`Excluir pasta ${node.name}`}
              className="text-text-muted rounded p-1 hover:bg-rose-500/20 hover:text-rose-300"
            >
              <i className="fa-solid fa-trash-can text-[10px]"></i>
            </button>
          </div>
        )}
      </div>

      {isExpanded && (
        <div className="ml-2.5 space-y-0.5 border-l border-white/10 pl-2.5">
          {node.folders.map((subFolder) => (
            <FolderBranch
              key={`${source}::${subFolder.fullPath}`}
              source={source}
              node={subFolder}
              sourcePath={sourcePath}
              selectedFile={selectedFile}
              expandedFolders={expandedFolders}
              forceExpand={forceExpand}
              onToggleFolder={onToggleFolder}
              onSelectFile={onSelectFile}
              nodeActions={nodeActions}
            />
          ))}
          {node.files.map((file) => (
            <FileTreeItemButton
              key={file.path}
              file={file}
              isSelected={selectedFile?.path === file.path}
              onSelectFile={onSelectFile}
              onDeleteFile={
                nodeActions ? (f) => nodeActions.onDeleteNode({ path: f.path, name: f.name, isDir: false }) : undefined
              }
            />
          ))}
        </div>
      )}
    </div>
  );
}

interface FileExplorerTreeProps {
  readonly tree: readonly SourceTree[];
  readonly loading: boolean;
  readonly error: string | null;
  readonly searchTerm: string;
  readonly quickFilter: QuickFilter;
  readonly sourceFilter: string;
  readonly viewMode: ExplorerViewMode;
  readonly selectedFile: FileItem | null;
  readonly collapsedSources: Record<string, boolean>;
  readonly expandedFolders: Record<string, boolean>;
  readonly onToggleSource: (source: string) => void;
  readonly onToggleFolder: (key: string, expanded: boolean) => void;
  readonly onSelectFile: (file: FileItem) => void;
  readonly onRetry: () => void;
  readonly nodeActions?: FolderNodeActions | undefined;
}

function FileExplorerTree({
  tree,
  loading,
  error,
  searchTerm,
  quickFilter,
  sourceFilter,
  viewMode,
  selectedFile,
  collapsedSources,
  expandedFolders,
  onToggleSource,
  onToggleFolder,
  onSelectFile,
  onRetry,
  nodeActions,
}: FileExplorerTreeProps) {
  const normalizedQuery = searchTerm.trim().toLowerCase();
  const forceExpandFolders = Boolean(normalizedQuery) || quickFilter !== 'all';

  const processedSources = useMemo(() => {
    const visible = sourceFilter === 'all' ? tree : tree.filter((src) => src.source === sourceFilter);
    return visible.map((src) => {
      const files = src.files.filter((f) => {
        if (!matchesQuickFilter(f, quickFilter)) return false;
        if (!normalizedQuery) return true;
        return (
          f.name.toLowerCase().includes(normalizedQuery) || f.relative_path.toLowerCase().includes(normalizedQuery)
        );
      });
      const hiddenByFilter = files.length === 0 && forceExpandFolders;
      const rootNode = !hiddenByFilter && viewMode === 'tree' ? buildFolderTree(files) : null;
      return { src, files, hiddenByFilter, rootNode };
    });
  }, [tree, sourceFilter, normalizedQuery, quickFilter, forceExpandFolders, viewMode]);

  if (loading) {
    return (
      <div className="flex h-48 flex-col items-center justify-center space-y-2">
        <i className="fa-solid fa-circle-notch fa-spin text-accent-indigo text-2xl"></i>
        <span className="text-text-muted text-xs">Mapeando ecossistema e documentos...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="py-8 text-center text-xs text-rose-400">
        <i className="fa-solid fa-circle-exclamation mb-2 text-lg"></i>
        <p className="mb-3">Falha ao carregar arquivos: {error}</p>
        <button
          type="button"
          onClick={onRetry}
          className="rounded-lg border border-rose-500/30 bg-rose-500/10 px-3 py-1.5 text-xs font-semibold text-rose-200 transition-colors hover:bg-rose-500/20"
        >
          <i aria-hidden="true" className="fa-solid fa-rotate-right mr-1.5"></i>
          <span>Tentar novamente</span>
        </button>
      </div>
    );
  }

  return (
    <>
      {processedSources.map(({ src, files, hiddenByFilter, rootNode }) => {
        const isCollapsed = collapsedSources[src.source];
        if (hiddenByFilter) return null;

        let fileListContent: React.ReactNode;
        if (files.length === 0) {
          fileListContent = (
            <span className="text-text-muted block py-1 pl-2 text-[10px]">Nenhum arquivo encontrado</span>
          );
        } else if (viewMode === 'list' || (files.length > FILE_VIRTUALIZATION_THRESHOLD && viewMode !== 'tree')) {
          fileListContent = (
            <VirtualizedFileList files={files} selectedFile={selectedFile} onSelectFile={onSelectFile} />
          );
        } else if (viewMode === 'tree' && rootNode) {
          fileListContent = (
            <div className="space-y-1">
              {rootNode.folders.map((folder) => (
                <FolderBranch
                  key={`${src.source}::${folder.fullPath}`}
                  source={src.source}
                  node={folder}
                  sourcePath={src.path}
                  selectedFile={selectedFile}
                  expandedFolders={expandedFolders}
                  forceExpand={forceExpandFolders}
                  onToggleFolder={onToggleFolder}
                  onSelectFile={onSelectFile}
                  nodeActions={nodeActions}
                />
              ))}
              {rootNode.files.map((file) => (
                <FileTreeItemButton
                  key={file.path}
                  file={file}
                  isSelected={selectedFile?.path === file.path}
                  onSelectFile={onSelectFile}
                  onDeleteFile={
                    nodeActions
                      ? (f) => nodeActions.onDeleteNode({ path: f.path, name: f.name, isDir: false })
                      : undefined
                  }
                />
              ))}
            </div>
          );
        } else {
          fileListContent = files.map((file) => (
            <FileTreeItemButton
              key={file.path}
              file={file}
              isSelected={selectedFile?.path === file.path}
              showRelativePath={true}
              onSelectFile={onSelectFile}
              onDeleteFile={
                nodeActions ? (f) => nodeActions.onDeleteNode({ path: f.path, name: f.name, isDir: false }) : undefined
              }
            />
          ));
        }

        return (
          <div key={src.source} className="group/source relative space-y-1">
            <button
              type="button"
              onClick={() => onToggleSource(src.source)}
              title={src.description || src.path}
              className="group flex w-full items-center justify-between rounded px-2 py-1.5 text-left transition-colors hover:bg-white/5"
            >
              <div className="flex min-w-0 items-center space-x-2">
                <i
                  className={`fa-solid ${isCollapsed ? 'fa-chevron-right' : 'fa-chevron-down'} text-text-muted text-[10px]`}
                ></i>
                <i className={`fa-solid ${getSourceIcon(src)} text-sm`}></i>
                <span className="truncate text-xs font-bold tracking-wider text-white uppercase">{src.source}</span>
              </div>
              <div className="flex shrink-0 items-center space-x-1">
                {src.truncated && (
                  <span
                    className="rounded bg-amber-500/20 px-1 py-0.5 text-[9px] text-amber-300"
                    title={`Exibindo ${src.files.length} de ${src.total_count ?? src.files.length} arquivos`}
                  >
                    +
                  </span>
                )}
                <span className="text-text-muted rounded-full bg-white/10 px-1.5 py-0.5 text-[10px] transition-opacity duration-150 group-hover/source:opacity-0">
                  {files.length}
                </span>
              </div>
            </button>

            {nodeActions && (
              <div className="absolute top-1/2 right-2 flex -translate-y-1/2 items-center space-x-0.5 rounded-md border border-white/10 bg-black/80 px-1 py-0.5 opacity-0 backdrop-blur-sm transition-opacity group-hover/source:opacity-100">
                <button
                  type="button"
                  onClick={() => nodeActions.onNewItem(src.path, 'folder')}
                  title={`Nova pasta em ${getSourceShortLabel(src.source)}`}
                  aria-label={`Nova pasta em ${getSourceShortLabel(src.source)}`}
                  className="text-text-muted rounded p-1 hover:bg-white/10 hover:text-amber-300"
                >
                  <i className="fa-solid fa-folder-plus text-[10px]"></i>
                </button>
                <button
                  type="button"
                  onClick={() => nodeActions.onNewItem(src.path, 'file')}
                  title={`Novo documento em ${getSourceShortLabel(src.source)}`}
                  aria-label={`Novo documento em ${getSourceShortLabel(src.source)}`}
                  className="text-text-muted rounded p-1 hover:bg-white/10 hover:text-sky-300"
                >
                  <i className="fa-solid fa-file-circle-plus text-[10px]"></i>
                </button>
              </div>
            )}

            {!isCollapsed && (
              <div className="mt-1 ml-2.5 space-y-1 border-l border-white/10 pl-3">{fileListContent}</div>
            )}
          </div>
        );
      })}
    </>
  );
}

interface QuickShortcutItem {
  readonly label: string;
  readonly sourceLabel: string;
  readonly file: FileItem;
}

interface SelectedFilePanelProps {
  readonly file: FileItem | null;
  readonly fileContent: FileContent | null;
  readonly loadingContent: boolean;
  readonly isReaderExpanded: boolean;
  readonly copiedPath: boolean;
  readonly quickShortcuts: readonly QuickShortcutItem[];
  readonly onSelectFile: (file: FileItem) => void;
  readonly onCopyPath: (path: string) => void;
  readonly onToggleReader: () => void;
  readonly onNavigateRelativeLink: (href: string) => void;
  readonly onSelectSheet: (sheet: string) => void;
  readonly onSaveContent?: ((content: string) => Promise<{ ok: boolean; error?: string }>) | undefined;
}

function SelectedFilePanel({
  file,
  fileContent,
  loadingContent,
  isReaderExpanded,
  copiedPath,
  quickShortcuts,
  onSelectFile,
  onCopyPath,
  onToggleReader,
  onNavigateRelativeLink,
  onSelectSheet,
  onSaveContent,
}: Readonly<SelectedFilePanelProps>) {
  if (!file) {
    return (
      <GlassPanel className="border-accent-indigo/20 flex h-[calc(100vh-11.5rem)] min-h-152 flex-col items-center justify-center p-8 text-center">
        <div className="text-accent-indigo mb-4 flex h-14 w-14 items-center justify-center rounded-2xl border border-indigo-400/20 bg-indigo-500/10 shadow-inner">
          <i className="fa-solid fa-file-invoice text-2xl"></i>
        </div>
        <h3 className="mb-1.5 text-lg font-bold tracking-tight text-white">Selecione um Arquivo</h3>
        <p className="text-text-muted max-w-lg text-xs leading-relaxed">
          Explore a documentação do ecossistema (<code className="text-indigo-300">.gemini</code>), repositório{' '}
          <code className="text-indigo-300">Site/</code>, Cérebro, <span className="text-amber-300">Google Drive</span>{' '}
          e <span className="text-sky-300">OneDrive</span> com leitura universal, gráficos e navegação por links
          relativos.
        </p>

        {quickShortcuts.length > 0 && (
          <div className="mt-7 w-full max-w-xl">
            <p className="text-text-muted mb-2.5 text-[10px] font-bold tracking-widest uppercase">
              Acesso Rápido Canônico
            </p>
            <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2">
              {quickShortcuts.map((item) => (
                <button
                  key={item.file.path}
                  type="button"
                  onClick={() => onSelectFile(item.file)}
                  className="group flex items-center justify-between rounded-xl border border-white/10 bg-white/3 px-3.5 py-2.5 text-left transition-all hover:border-indigo-400/40 hover:bg-indigo-500/10"
                >
                  <div className="min-w-0 pr-2">
                    <div className="truncate text-xs font-semibold text-white group-hover:text-indigo-200">
                      {item.label}
                    </div>
                    <div className="text-text-muted truncate text-[10px]">{item.sourceLabel}</div>
                  </div>
                  <i className="fa-solid fa-chevron-right text-text-muted shrink-0 text-[10px] transition-transform group-hover:translate-x-0.5 group-hover:text-white"></i>
                </button>
              ))}
            </div>
          </div>
        )}
      </GlassPanel>
    );
  }

  return (
    <GlassPanel className="border-accent-indigo/20 flex h-[calc(100vh-11.5rem)] min-h-152 flex-col p-5">
      <div className="mb-3 flex shrink-0 flex-col justify-between gap-3 border-b border-white/10 pb-3 sm:flex-row sm:items-center">
        <div className="min-w-0 overflow-hidden">
          <div className="text-text-muted mb-1 flex items-center space-x-2 text-[10px] tracking-widest uppercase">
            <span className="shrink-0">{file.category}</span>
            <span className="shrink-0">•</span>
            <span className="shrink-0 whitespace-nowrap">{formatSize(file.size)}</span>
            {file.relative_path && file.relative_path !== file.name && (
              <>
                <span className="shrink-0">•</span>
                <span className="truncate text-indigo-300/80 normal-case">{file.relative_path}</span>
              </>
            )}
          </div>
          <h2 className="flex items-center gap-2 text-base font-black text-white">
            <i className={`fa-solid ${getFileIcon(file)} shrink-0 text-sm`} aria-hidden="true"></i>
            <span className="truncate">{file.name}</span>
          </h2>
          <p className="text-text-muted mt-0.5 truncate font-mono text-[10px]" title={file.path}>
            {file.path}
          </p>
        </div>
        <div className="flex shrink-0 items-center space-x-2">
          <button
            type="button"
            onClick={() => onCopyPath(file.path)}
            title="Copiar caminho completo"
            className={`flex items-center space-x-1.5 rounded-lg border px-2.5 py-1.5 text-xs transition-colors ${
              copiedPath
                ? 'border-emerald-500/40 bg-emerald-500/20 text-emerald-300'
                : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
            }`}
          >
            <i className={`fa-solid ${copiedPath ? 'fa-check' : 'fa-link'} text-[11px]`}></i>
            <span className="hidden sm:inline">{copiedPath ? 'Caminho copiado' : 'Caminho'}</span>
          </button>
          <button
            type="button"
            onClick={onToggleReader}
            title={isReaderExpanded ? 'Mostrar explorador lateral (Esc)' : 'Expandir área de leitura'}
            className={`flex items-center space-x-1.5 rounded-lg border px-2.5 py-1.5 text-xs transition-colors ${
              isReaderExpanded
                ? 'border-accent-indigo/50 bg-accent-indigo/20 text-white'
                : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
            }`}
          >
            <i className={`fa-solid ${isReaderExpanded ? 'fa-chevron-right' : 'fa-chevron-left'} text-[11px]`}></i>
            <span className="hidden sm:inline">{isReaderExpanded ? 'Mostrar árvore' : 'Expandir'}</span>
          </button>
        </div>
      </div>
      <div className="flex min-h-0 flex-1 flex-col overflow-hidden">
        <UniversalDocumentViewer
          key={file.path}
          selectedFile={file}
          fileContent={fileContent}
          loadingContent={loadingContent}
          onNavigateRelativeLink={onNavigateRelativeLink}
          onSelectSheet={onSelectSheet}
          {...(onSaveContent ? { onSaveContent } : {})}
        />
      </div>
    </GlassPanel>
  );
}

function DialogBackdrop({ children, onClose }: { readonly children: React.ReactNode; readonly onClose: () => void }) {
  const dialogRef = useRef<HTMLDialogElement | null>(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    dialog?.showModal();
    return () => {
      if (dialog?.open) dialog.close();
    };
  }, []);

  return (
    <dialog
      ref={dialogRef}
      className="fixed inset-0 z-50 m-0 flex h-full w-full max-w-none items-center justify-center border-0 bg-transparent p-4 text-inherit"
      onCancel={(event) => {
        event.preventDefault();
        onClose();
      }}
    >
      <button
        type="button"
        aria-label="Fechar diálogo"
        tabIndex={-1}
        onClick={onClose}
        className="fixed inset-0 cursor-default border-0 bg-transparent p-0"
      />
      <div className="relative z-10 w-full max-w-md rounded-2xl border border-white/10 bg-[#0d1117]/95 p-5 shadow-2xl">
        {children}
      </div>
    </dialog>
  );
}

interface CreateItemDialogProps {
  readonly dialog: { kind: 'folder' | 'file'; dirPath: string; dirLabel: string };
  readonly busy: boolean;
  readonly onClose: () => void;
  readonly onSubmit: (name: string, templateContent?: string) => void;
}

function CreateItemDialog({ dialog, busy, onClose, onSubmit }: Readonly<CreateItemDialogProps>) {
  const [name, setName] = useState('');
  const [templateId, setTemplateId] = useState('empty');
  const isDir = dialog.kind === 'folder';
  const inputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  const submit = () => {
    const trimmed = name.trim();
    if (!trimmed || busy) return;
    const template = FILE_TEMPLATES.find((t) => t.id === templateId);
    onSubmit(trimmed, isDir ? undefined : template?.content);
  };

  return (
    <DialogBackdrop onClose={onClose}>
      <h3 className="mb-1 text-sm font-bold tracking-wide text-white uppercase">
        {isDir ? 'Nova pasta' : 'Novo documento'}
      </h3>
      <p className="text-text-muted mb-4 truncate text-[11px]">
        Em <span className="text-indigo-300">{dialog.dirLabel}</span>
        <span className="text-text-muted/60"> — {dialog.dirPath}</span>
      </p>
      <label
        htmlFor="new-file-item-name"
        className="text-text-muted mb-1 block text-[10px] font-bold tracking-widest uppercase"
      >
        Nome{isDir ? ' da pasta' : ' do arquivo'}
      </label>
      <input
        id="new-file-item-name"
        ref={inputRef}
        type="text"
        value={name}
        onChange={(e) => setName(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === 'Enter') submit();
          if (e.key === 'Escape') onClose();
        }}
        placeholder={isDir ? 'minha-pasta' : 'documento.md'}
        className="placeholder:text-text-muted/50 mb-3 w-full rounded-lg border border-white/10 bg-black/40 px-3 py-2 text-sm text-white outline-none focus:border-indigo-400/60"
      />
      {!isDir && (
        <>
          <p className="text-text-muted mb-1 block text-[10px] font-bold tracking-widest uppercase">Modelo inicial</p>
          <div className="mb-4 flex flex-wrap gap-1.5">
            {FILE_TEMPLATES.map((t) => (
              <button
                key={t.id}
                type="button"
                onClick={() => setTemplateId(t.id)}
                className={`rounded-md border px-2.5 py-1 text-[11px] font-medium transition-colors ${
                  templateId === t.id
                    ? 'border-sky-400/50 bg-sky-500/15 text-sky-200'
                    : 'text-text-muted border-white/10 bg-black/30 hover:text-white'
                }`}
              >
                {t.label}
              </button>
            ))}
          </div>
        </>
      )}
      <div className="flex justify-end gap-2">
        <button
          type="button"
          onClick={onClose}
          className="text-text-muted rounded-lg border border-white/10 bg-white/5 px-3.5 py-1.5 text-xs font-semibold transition-colors hover:text-white"
        >
          Cancelar
        </button>
        <button
          type="button"
          onClick={submit}
          disabled={busy || !name.trim()}
          className="rounded-lg border border-emerald-400/40 bg-emerald-500/15 px-3.5 py-1.5 text-xs font-semibold text-emerald-200 transition-colors hover:bg-emerald-500/25 disabled:cursor-not-allowed disabled:opacity-40"
        >
          {busy ? 'Criando...' : 'Criar'}
        </button>
      </div>
    </DialogBackdrop>
  );
}

interface DeleteConfirmDialogProps {
  readonly target: { path: string; name: string; isDir: boolean };
  readonly confirmText: string;
  readonly busy: boolean;
  readonly onConfirmTextChange: (value: string) => void;
  readonly onClose: () => void;
  readonly onConfirm: () => void;
}

function DeleteConfirmDialog({
  target,
  confirmText,
  busy,
  onConfirmTextChange,
  onClose,
  onConfirm,
}: Readonly<DeleteConfirmDialogProps>) {
  const matches = confirmText.trim() === target.name;
  const inputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  return (
    <DialogBackdrop onClose={onClose}>
      <div className="mb-3 flex items-center space-x-3">
        <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-rose-500/30 bg-rose-500/10">
          <i className="fa-solid fa-triangle-exclamation text-rose-300"></i>
        </div>
        <div className="min-w-0">
          <h3 className="text-sm font-bold text-white">
            {target.isDir ? 'Excluir pasta' : 'Excluir arquivo'} — permanente
          </h3>
          <p className="text-text-muted truncate text-[11px]">{target.path}</p>
        </div>
      </div>
      <p className="text-text-muted mb-3 text-xs leading-relaxed">
        Esta ação <span className="text-rose-300">não pode ser desfeita</span>. Digite o nome exato para confirmar:
      </p>
      <p className="mb-2 rounded-lg border border-white/10 bg-black/40 px-3 py-2 font-mono text-sm font-bold text-rose-200">
        {target.name}
      </p>
      <input
        ref={inputRef}
        type="text"
        value={confirmText}
        onChange={(e) => onConfirmTextChange(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === 'Enter' && matches) onConfirm();
          if (e.key === 'Escape') onClose();
        }}
        placeholder={target.name}
        className="placeholder:text-text-muted/50 mb-4 w-full rounded-lg border border-white/10 bg-black/40 px-3 py-2 text-sm text-white outline-none focus:border-rose-400/60"
      />
      <div className="flex justify-end gap-2">
        <button
          type="button"
          onClick={onClose}
          className="text-text-muted rounded-lg border border-white/10 bg-white/5 px-3.5 py-1.5 text-xs font-semibold transition-colors hover:text-white"
        >
          Cancelar
        </button>
        <button
          type="button"
          onClick={onConfirm}
          disabled={busy || !matches}
          className="rounded-lg border border-rose-400/50 bg-rose-500/20 px-3.5 py-1.5 text-xs font-semibold text-rose-200 transition-colors hover:bg-rose-500/30 disabled:cursor-not-allowed disabled:opacity-40"
        >
          {busy ? 'Excluindo...' : 'Excluir permanentemente'}
        </button>
      </div>
    </DialogBackdrop>
  );
}

export default function FilesDashboardPage() {
  const [tree, setTree] = useState<SourceTree[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedFile, setSelectedFile] = useState<FileItem | null>(null);
  const [selectedSheet, setSelectedSheet] = useState<string | null>(null);
  const [fileContent, setFileContent] = useState<FileContent | null>(null);
  const [contentNonce, setContentNonce] = useState(0);
  const [loadingContent, setLoadingContent] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [quickFilter, setQuickFilter] = useState<QuickFilter>('all');
  const [sourceFilter, setSourceFilter] = useState<string>('all');
  const [viewMode, setViewMode] = useState<ExplorerViewMode>(() => loadExplorerState().viewMode);
  const [collapsedSources, setCollapsedSources] = useState<Record<string, boolean>>(
    () => loadExplorerState().collapsedSources,
  );
  const [expandedFolders, setExpandedFolders] = useState<Record<string, boolean>>(
    () => loadExplorerState().expandedFolders,
  );
  const [isReaderExpanded, setIsReaderExpanded] = useState(false);
  const [copiedPath, setCopiedPath] = useState(false);
  const [reloadNonce, setReloadNonce] = useState(0);
  const [createDialog, setCreateDialog] = useState<{
    kind: 'folder' | 'file';
    dirPath: string;
    dirLabel: string;
  } | null>(null);
  const [deleteTarget, setDeleteTarget] = useState<{ path: string; name: string; isDir: boolean } | null>(null);
  const [deleteConfirm, setDeleteConfirm] = useState('');
  const [actionBusy, setActionBusy] = useState(false);
  const [actionNotice, setActionNotice] = useState<{ kind: 'error' | 'success'; msg: string } | null>(null);

  const searchInputRef = useRef<HTMLInputElement | null>(null);
  const copyPathTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const noticeTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  const selectFileAndSyncUrl = useCallback((file: FileItem) => {
    setSelectedFile(file);
    setSelectedSheet(null);
    if (typeof window !== 'undefined') {
      const url = new URL(window.location.href);
      url.searchParams.set('path', file.path);
      window.history.replaceState(null, '', url.toString());
    }
  }, []);

  useEffect(() => {
    return () => {
      if (copyPathTimerRef.current) clearTimeout(copyPathTimerRef.current);
      if (noticeTimerRef.current) clearTimeout(noticeTimerRef.current);
    };
  }, []);

  const showNotice = useCallback((kind: 'error' | 'success', msg: string) => {
    setActionNotice({ kind, msg });
    if (noticeTimerRef.current) clearTimeout(noticeTimerRef.current);
    noticeTimerRef.current = setTimeout(() => setActionNotice(null), 6000);
  }, []);

  // Persistência do estado do explorador (pastas expandidas, fontes recolhidas, modo de vista)
  useEffect(() => {
    if (typeof window === 'undefined') return;
    try {
      window.localStorage.setItem(
        EXPLORER_STATE_KEY,
        JSON.stringify({ expandedFolders, collapsedSources, viewMode } satisfies ExplorerPersistedState),
      );
    } catch {
      // Storage indisponível (modo privado/quota): estado vive só em memória
    }
  }, [expandedFolders, collapsedSources, viewMode]);

  // Atalhos globais: '/' ou 'Ctrl+K' foca busca; 'Escape' sai do modo expandido ou limpa busca
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement | null;
      const isTyping =
        target instanceof HTMLInputElement ||
        target instanceof HTMLTextAreaElement ||
        target?.isContentEditable === true;

      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        searchInputRef.current?.focus();
        return;
      }
      if (!isTyping && e.key === '/') {
        e.preventDefault();
        searchInputRef.current?.focus();
        return;
      }
      if (e.key === 'Escape') {
        if (document.activeElement === searchInputRef.current && searchTerm) {
          setSearchTerm('');
        } else if (isReaderExpanded) {
          setIsReaderExpanded(false);
        }
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [searchTerm, isReaderExpanded]);

  // Carregar lista de arquivos do ecossistema, projeto, cérebro e drive
  useEffect(() => {
    const controller = new AbortController();
    async function fetchFiles() {
      setLoading(true);
      setError(null);
      try {
        const data = await fetchJson<{ status: string; tree: SourceTree[]; error?: string }>('/api/vitoi/files/list', {
          signal: controller.signal,
          timeoutMs: 15_000,
          fallbackError: 'Serviço temporariamente indisponível.',
        });
        if (controller.signal.aborted) return;
        const responseError = setFilesFromResponse(data, setTree, setSelectedFile);
        if (responseError) setError(responseError);
      } catch (err: unknown) {
        if (controller.signal.aborted || isAbortError(err)) return;
        setError(err instanceof Error ? err.message : 'Falha na conexão com a API de arquivos.');
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }
    void fetchFiles();
    return () => {
      controller.abort();
    };
  }, [reloadNonce]);

  // Carregar conteúdo individual do arquivo selecionado
  useEffect(() => {
    if (!selectedFile) return;
    const file = selectedFile;
    const controller = new AbortController();

    async function fetchFileContent() {
      setLoadingContent(true);
      setFileContent(null);
      try {
        const encPath = encodeURIComponent(file.path);
        const sheetQuery = selectedSheet ? `&sheet=${encodeURIComponent(selectedSheet)}` : '';
        const data = await fetchJson<FileContent>(`/api/vitoi/files/view?path=${encPath}${sheetQuery}`, {
          signal: controller.signal,
          timeoutMs: 15_000,
          fallbackError: 'Erro ao ler arquivo.',
        });
        if (!controller.signal.aborted && data) {
          setFileContent(data);
        }
      } catch (err: unknown) {
        if (controller.signal.aborted || isAbortError(err)) return;
        setFileContent({
          type: 'text',
          error: err instanceof Error ? err.message : 'Falha ao ler arquivo.',
        });
      } finally {
        if (!controller.signal.aborted) {
          setLoadingContent(false);
        }
      }
    }
    void fetchFileContent();
    return () => {
      controller.abort();
    };
  }, [selectedFile, selectedSheet, contentNonce]);

  const toggleSource = (source: string) => {
    setCollapsedSources((prev) => ({ ...prev, [source]: !prev[source] }));
  };

  const toggleFolder = (folderKey: string, expanded: boolean) => {
    setExpandedFolders((prev) => ({ ...prev, [folderKey]: expanded }));
  };

  const handleNavigateRelativeLink = useCallback(
    (href: string) => {
      if (!selectedFile) return;
      const targetPath = resolvePosixPath(selectedFile.path, href);
      if (!targetPath) return;

      const normalizedTarget = targetPath.toLowerCase();
      const matched = tree
        .flatMap((src) => src.files)
        .find((f) => f.path.replaceAll('\\', '/').toLowerCase() === normalizedTarget);

      if (matched) {
        selectFileAndSyncUrl(matched);
        return;
      }

      const name = targetPath.split('/').pop() || targetPath;
      selectFileAndSyncUrl({
        name,
        path: targetPath,
        relative_path: name,
        category: inferCategoryFromName(name),
        size: 0,
      });
    },
    [selectedFile, tree, selectFileAndSyncUrl],
  );

  const refreshTree = useCallback(() => {
    setReloadNonce((n) => n + 1);
  }, []);

  const nodeActions = useMemo<FolderNodeActions>(
    () => ({
      onNewItem: (dirPath, kind) => {
        const dirLabel = dirPath.split(/[\\/]/).findLast((segment) => segment.length > 0) ?? dirPath;
        setCreateDialog({ kind, dirPath, dirLabel });
      },
      onDeleteNode: (target) => {
        setDeleteTarget(target);
        setDeleteConfirm('');
      },
    }),
    [],
  );

  const handleCreateSubmit = useCallback(
    async (name: string, templateContent?: string) => {
      if (!createDialog || actionBusy) return;
      setActionBusy(true);
      try {
        const isDir = createDialog.kind === 'folder';
        const safeName = stripTrailingPeriods(name.trim().replace(/[\\/:*?"<>|]/g, ''));
        if (!safeName) throw new Error('Nome inválido.');
        const target = joinVirtualPath(createDialog.dirPath, safeName);
        const endpoint = isDir ? '/api/vitoi/files/mkdir' : '/api/vitoi/files/create';
        const result = await postFilesApi(endpoint, {
          path: target,
          ...(isDir ? {} : { content: templateContent ?? '' }),
        });
        if (!result.ok) {
          throw new Error(result.error ?? 'Falha ao criar item.');
        }
        showNotice('success', `${isDir ? 'Pasta' : 'Documento'} "${safeName}" criado.`);
        setCreateDialog(null);
        refreshTree();
      } catch (err: unknown) {
        showNotice('error', err instanceof Error ? err.message : 'Falha ao criar item.');
      } finally {
        setActionBusy(false);
      }
    },
    [createDialog, actionBusy, showNotice, refreshTree],
  );

  const handleDeleteConfirm = useCallback(async () => {
    if (!deleteTarget || actionBusy) return;
    if (deleteConfirm.trim() !== deleteTarget.name) return;
    setActionBusy(true);
    try {
      const result = await postFilesApi('/api/vitoi/files/delete', {
        path: deleteTarget.path,
        confirm: deleteTarget.name,
      });
      if (!result.ok) {
        throw new Error(result.error ?? 'Falha ao excluir item.');
      }
      showNotice('success', `"${deleteTarget.name}" excluído permanentemente.`);
      if (selectedFile?.path === deleteTarget.path) {
        setSelectedFile(null);
      }
      setDeleteTarget(null);
      setDeleteConfirm('');
      refreshTree();
    } catch (err: unknown) {
      showNotice('error', err instanceof Error ? err.message : 'Falha ao excluir item.');
    } finally {
      setActionBusy(false);
    }
  }, [deleteTarget, deleteConfirm, actionBusy, showNotice, refreshTree, selectedFile]);

  const handleSaveContent = useCallback(
    async (content: string): Promise<{ ok: boolean; error?: string }> => {
      if (!selectedFile) return { ok: false, error: 'Nenhum arquivo selecionado.' };
      const result = await postFilesApi('/api/vitoi/files/save', { path: selectedFile.path, content });
      if (result.ok) {
        showNotice('success', 'Arquivo salvo.');
        setContentNonce((n) => n + 1);
      }
      return result;
    },
    [selectedFile, showNotice],
  );

  const handleCopyPath = async (pathText: string) => {
    try {
      await navigator.clipboard.writeText(pathText);
      setCopiedPath(true);
      if (copyPathTimerRef.current) clearTimeout(copyPathTimerRef.current);
      copyPathTimerRef.current = setTimeout(() => setCopiedPath(false), 2000);
    } catch {
      // Ignora falha de clipboard
    }
  };

  const totalIndexedFiles = useMemo(() => tree.reduce((acc, src) => acc + src.files.length, 0), [tree]);

  const quickShortcuts = useMemo<QuickShortcutItem[]>(() => {
    const targets: readonly { sourcePrefix: string; relPath: string; label: string }[] = [
      { sourcePrefix: 'Ecosystem', relPath: 'WORKSPACE_INDEX.md', label: 'WORKSPACE_INDEX.md' },
      { sourcePrefix: 'Ecosystem', relPath: 'COSMOVISAO_MALHA_SOTA_v8_GOLD.md', label: 'Cosmovisão SOTA v8' },
      { sourcePrefix: 'Ecosystem', relPath: 'CLAUDE.md', label: 'Governança Raiz (CLAUDE.md)' },
      { sourcePrefix: 'Project', relPath: 'README.md', label: 'Site/README.md' },
    ];
    const resolved: QuickShortcutItem[] = [];
    for (const target of targets) {
      const src = tree.find((s) => s.source.startsWith(target.sourcePrefix));
      const matched = src?.files.find((f) => f.relative_path.toLowerCase() === target.relPath.toLowerCase());
      if (src && matched) {
        resolved.push({
          label: target.label,
          sourceLabel: getSourceShortLabel(src.source),
          file: matched,
        });
      }
    }
    return resolved;
  }, [tree]);

  return (
    <div className="files-hub bg-bg-base text-text-bright font-body min-h-screen pb-20">
      <ContentPageHeader
        title="Central de Documentos"
        subtitle="Mapeamento simétrico do ecossistema (.gemini), repositório Site, Cérebro vetorial, Google Drive e OneDrive com leitor universal."
        category="Orquestrador"
        icon="fa-folder-open"
      />

      <TemploHubNavbar />

      <div className="sota-container relative z-10 -mt-12 grid grid-cols-1 items-stretch gap-6 lg:grid-cols-12">
        {/* Left Sidebar: File Explorer */}
        {!isReaderExpanded && (
          <GlassPanel className="border-accent-indigo/20 flex h-[calc(100vh-11.5rem)] min-h-152 flex-col p-5 lg:col-span-4">
            <div className="mb-3 flex items-center justify-between gap-2">
              <div className="flex items-center space-x-2 text-xs font-bold tracking-wider text-white uppercase">
                <i className="fa-solid fa-compass text-accent-indigo-light"></i>
                <span>Explorador</span>
                {!loading && (
                  <span className="text-text-muted rounded-full bg-white/10 px-2 py-0.5 text-[10px] font-normal">
                    {totalIndexedFiles.toLocaleString()}
                  </span>
                )}
              </div>
              <div className="flex items-center space-x-1">
                <div className="flex items-center rounded-md border border-white/10 bg-black/30 p-0.5">
                  <button
                    type="button"
                    onClick={() => setViewMode('tree')}
                    title="Visualização em árvore de pastas"
                    className={`rounded px-2 py-0.5 text-[10px] font-semibold transition-colors ${
                      viewMode === 'tree' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
                    }`}
                  >
                    <i className="fa-solid fa-folder mr-1"></i>
                    <span>Árvore</span>
                  </button>
                  <button
                    type="button"
                    onClick={() => setViewMode('list')}
                    title="Visualização em lista plana"
                    className={`rounded px-2 py-0.5 text-[10px] font-semibold transition-colors ${
                      viewMode === 'list' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
                    }`}
                  >
                    <i className="fa-solid fa-bars mr-1"></i>
                    <span>Lista</span>
                  </button>
                </div>
                <button
                  type="button"
                  onClick={() => setReloadNonce((n) => n + 1)}
                  title="Recarregar árvore de arquivos"
                  className="text-text-muted flex h-6 w-6 items-center justify-center rounded-md border border-white/10 bg-black/30 text-[11px] transition-colors hover:bg-white/10 hover:text-white"
                >
                  <i className={`fa-solid fa-rotate-right ${loading ? 'fa-spin' : ''}`}></i>
                </button>
              </div>
            </div>

            <div className="mb-3">
              <label htmlFor="file-search" className="sr-only">
                Buscar arquivos
              </label>
              <div className="relative">
                <i className="fa-solid fa-magnifying-glass text-text-muted absolute top-1/2 left-3 -translate-y-1/2 text-xs"></i>
                <input
                  ref={searchInputRef}
                  id="file-search"
                  type="text"
                  placeholder="Buscar por nome ou caminho... (/)"
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="focus:border-accent-indigo w-full rounded-lg border border-white/10 bg-black/40 py-2 pr-8 pl-9 text-xs text-white transition-colors focus:outline-none"
                />
                {searchTerm && (
                  <button
                    type="button"
                    onClick={() => setSearchTerm('')}
                    aria-label="Limpar busca"
                    className="text-text-muted absolute top-1/2 right-2.5 -translate-y-1/2 text-xs hover:text-white"
                  >
                    <i className="fa-solid fa-xmark"></i>
                  </button>
                )}
              </div>
            </div>

            {/* Quick Ecosystem Filters */}
            <p className="text-text-muted/70 mb-1.5 text-[9px] font-bold tracking-[0.18em] uppercase">Filtros</p>
            <div className="mb-3 flex flex-wrap gap-1.5">
              {QUICK_FILTER_OPTIONS.map((opt) => (
                <button
                  key={opt.id}
                  type="button"
                  onClick={() => setQuickFilter(opt.id)}
                  className={`flex items-center space-x-1 rounded-md border px-2 py-1 text-[10px] font-semibold transition-colors ${
                    quickFilter === opt.id
                      ? 'border-accent-indigo/50 bg-accent-indigo/20 text-white'
                      : 'text-text-muted border-white/10 bg-black/30 hover:bg-white/5 hover:text-white'
                  }`}
                >
                  <i className={`fa-solid ${opt.icon} text-[9px]`}></i>
                  <span>{opt.label}</span>
                </button>
              ))}
            </div>

            {/* Source Root Filter Pills */}
            {tree.length > 1 && (
              <div className="mb-2.5 border-b border-white/5 pb-2.5">
                <p className="text-text-muted/70 mb-1.5 text-[9px] font-bold tracking-[0.18em] uppercase">Fontes</p>
                <div className="flex flex-wrap gap-1">
                  <button
                    type="button"
                    onClick={() => setSourceFilter('all')}
                    className={`flex items-center space-x-1 rounded-md border px-2 py-0.5 text-[10px] font-medium transition-colors ${
                      sourceFilter === 'all'
                        ? 'border-emerald-400/40 bg-emerald-500/15 text-emerald-200'
                        : 'text-text-muted border-white/10 bg-black/30 hover:text-white'
                    }`}
                  >
                    <i className="fa-solid fa-layer-group text-[9px]"></i>
                    <span>Todas ({tree.length})</span>
                  </button>
                  {tree.map((src) => (
                    <button
                      key={src.source}
                      type="button"
                      onClick={() => setSourceFilter(src.source)}
                      className={`flex items-center space-x-1 rounded-md border px-2 py-0.5 text-[10px] font-medium transition-colors ${
                        sourceFilter === src.source
                          ? 'border-indigo-400/50 bg-indigo-500/20 text-white'
                          : 'text-text-muted border-white/10 bg-black/30 hover:text-white'
                      }`}
                    >
                      <i className={`fa-solid ${getSourceIcon(src)} text-[9px]`}></i>
                      <span>{getSourceShortLabel(src.source)}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            <div className="min-h-0 grow space-y-3 overflow-y-auto pr-1">
              <FileExplorerTree
                tree={tree}
                loading={loading}
                error={error}
                searchTerm={searchTerm}
                quickFilter={quickFilter}
                sourceFilter={sourceFilter}
                viewMode={viewMode}
                selectedFile={selectedFile}
                collapsedSources={collapsedSources}
                expandedFolders={expandedFolders}
                onToggleSource={toggleSource}
                onToggleFolder={toggleFolder}
                onSelectFile={selectFileAndSyncUrl}
                onRetry={() => setReloadNonce((n) => n + 1)}
                nodeActions={nodeActions}
              />
            </div>
          </GlassPanel>
        )}

        {/* Right Panel: Universal Document Viewport */}
        <div className={`${isReaderExpanded ? 'lg:col-span-12' : 'lg:col-span-8'}`}>
          <SelectedFilePanel
            file={selectedFile}
            fileContent={fileContent}
            loadingContent={loadingContent}
            isReaderExpanded={isReaderExpanded}
            copiedPath={copiedPath}
            quickShortcuts={quickShortcuts}
            onSelectFile={selectFileAndSyncUrl}
            onCopyPath={handleCopyPath}
            onToggleReader={() => setIsReaderExpanded((previous) => !previous)}
            onNavigateRelativeLink={handleNavigateRelativeLink}
            onSelectSheet={setSelectedSheet}
            onSaveContent={handleSaveContent}
          />
        </div>
      </div>

      {actionNotice && (
        <output
          aria-live="polite"
          className={`fixed bottom-5 left-1/2 z-50 -translate-x-1/2 rounded-lg border px-4 py-2.5 text-xs font-medium shadow-2xl backdrop-blur-md ${
            actionNotice.kind === 'error'
              ? 'border-rose-500/40 bg-rose-950/90 text-rose-200'
              : 'border-emerald-500/40 bg-emerald-950/90 text-emerald-200'
          }`}
        >
          <i
            className={`fa-solid ${actionNotice.kind === 'error' ? 'fa-circle-exclamation' : 'fa-circle-check'} mr-2`}
          ></i>
          {actionNotice.msg}
        </output>
      )}

      {createDialog && (
        <CreateItemDialog
          dialog={createDialog}
          busy={actionBusy}
          onClose={() => setCreateDialog(null)}
          onSubmit={(name, templateContent) => void handleCreateSubmit(name, templateContent)}
        />
      )}

      {deleteTarget && (
        <DeleteConfirmDialog
          target={deleteTarget}
          confirmText={deleteConfirm}
          busy={actionBusy}
          onConfirmTextChange={setDeleteConfirm}
          onClose={() => {
            setDeleteTarget(null);
            setDeleteConfirm('');
          }}
          onConfirm={() => void handleDeleteConfirm()}
        />
      )}
    </div>
  );
}
