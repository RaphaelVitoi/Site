'use client';

import { useEffect, useMemo, useRef, useState } from 'react';
import { FileEditorPanel } from './viewer/FileEditorPanel';
import { CodeTextViewer, HtmlDocumentViewer, JsonTreeViewer } from './viewer/JsonAndHtmlViewers';
import { EditorialReaderViewer, MarkdownViewer } from './viewer/MarkdownAndReaderViewers';
import { PdfVisualViewer } from './viewer/PdfVisualViewer';
import {
  MediaOrArchiveViewer,
  SpreadsheetViewer,
  StructuredDocumentViewer,
} from './viewer/StructuredAndDataViewers';
import {
  computeCsvChartData,
  computeViewerFileFlags,
  formatFileSize,
  type ChartDataPoint,
  type DocxBlock,
  type FileCategory,
  type FileContent,
  type FileItem,
  type MarkdownTabMode,
  type PdfTabMode,
  type PptxSlide,
  type ReaderFontSize,
  type StructuredDocument,
  type UniversalDocumentViewerProps,
} from './viewer/types';
import {
  useViewerEditing,
  useViewerFind,
  ViewerErrorState,
  ViewerFindBar,
  ViewerHeaderToolbar,
  ViewerLoadingState,
} from './viewer/ViewerChromeAndHooks';

export { formatFileSize };
export type {
  ChartDataPoint,
  DocxBlock,
  FileCategory,
  FileContent,
  FileItem,
  MarkdownTabMode,
  PdfTabMode,
  PptxSlide,
  ReaderFontSize,
  StructuredDocument,
  UniversalDocumentViewerProps,
};

interface ViewerContentPanelProps {
  readonly isEditing: boolean;
  readonly selectedFile: FileItem;
  readonly fileContent: FileContent | null;
  readonly rawUrl: string;
  readonly isPdfVisual: boolean;
  readonly isReader: boolean;
  readonly isMarkdown: boolean;
  readonly isJsonFile: boolean;
  readonly isHtmlFile: boolean;
  readonly isCodeOrText: boolean;
  readonly setPdfTab: (tab: PdfTabMode) => void;
  readonly docViewTab: 'structured' | 'text';
  readonly setDocViewTab: (tab: 'structured' | 'text') => void;
  readonly docSearch: string;
  readonly setDocSearch: (search: string) => void;
  readonly fontSize: ReaderFontSize;
  readonly setFontSize: (size: ReaderFontSize) => void;
  readonly mdTab: MarkdownTabMode;
  readonly wrapLines: boolean;
  readonly setWrapLines: (wrap: boolean) => void;
  readonly onNavigateRelativeLink: ((href: string) => void) | undefined;
  readonly onSelectSheet: ((sheet: string) => void) | undefined;
  readonly gridSearch: string;
  readonly setGridSearch: (search: string) => void;
  readonly chartData: ChartDataPoint[] | null;
  readonly editValue: string;
  readonly isDirty: boolean;
  readonly editEngine: 'simple' | 'advanced';
  readonly saving: boolean;
  readonly saveFeedback: { ok: boolean; msg: string } | null;
  readonly onEngineChange: (engine: 'simple' | 'advanced') => void;
  readonly onEditChange: (value: string) => void;
  readonly onSave: () => void;
  readonly onCancel: () => void;
}

function ReaderContent({
  selectedFile,
  fileContent,
  docViewTab,
  setDocViewTab,
  docSearch,
  setDocSearch,
  fontSize,
  setFontSize,
}: Pick<
  ViewerContentPanelProps,
  'selectedFile' | 'fileContent' | 'docViewTab' | 'setDocViewTab' | 'docSearch' | 'setDocSearch' | 'fontSize' | 'setFontSize'
>) {
  const structured = fileContent?.structured;
  if (!structured) {
    return (
      <EditorialReaderViewer
        category={selectedFile.category}
        words={fileContent?.words}
        content={fileContent?.content}
        docSearch={docSearch}
        setDocSearch={setDocSearch}
        fontSize={fontSize}
        setFontSize={setFontSize}
      />
    );
  }

  return (
    <div className="flex min-h-0 grow flex-col space-y-2">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
          <button
            type="button"
            onClick={() => setDocViewTab('structured')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              docViewTab === 'structured' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-file-lines text-[10px]"></i>
            <span>{structured.kind === 'pptx' ? 'Apresentação' : 'Documento'}</span>
          </button>
          <button
            type="button"
            onClick={() => setDocViewTab('text')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              docViewTab === 'text' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-book-open text-[10px]"></i>
            <span>Texto</span>
          </button>
        </div>
        <span className="text-text-muted/60 text-[10px] uppercase">{fileContent.format ?? structured.kind}</span>
      </div>
      {docViewTab === 'structured' ? (
        <StructuredDocumentViewer structured={structured} />
      ) : (
        <EditorialReaderViewer
          category={selectedFile.category}
          words={fileContent.words}
          content={fileContent.content}
          docSearch={docSearch}
          setDocSearch={setDocSearch}
          fontSize={fontSize}
          setFontSize={setFontSize}
        />
      )}
    </div>
  );
}

function ViewerContentPanel(props: ViewerContentPanelProps) {
  if (props.isEditing) {
    return (
      <FileEditorPanel
        filename={props.selectedFile.name}
        value={props.editValue}
        dirty={props.isDirty}
        engine={props.editEngine}
        saving={props.saving}
        feedback={props.saveFeedback}
        onEngineChange={props.onEngineChange}
        onChange={props.onEditChange}
        onSave={props.onSave}
        onCancel={props.onCancel}
      />
    );
  }
  const {
    selectedFile,
    fileContent,
    rawUrl,
    isPdfVisual,
    isReader,
    isMarkdown,
    isJsonFile,
    isHtmlFile,
    isCodeOrText,
    setPdfTab,
    docViewTab,
    setDocViewTab,
    docSearch,
    setDocSearch,
    fontSize,
    setFontSize,
    mdTab,
    wrapLines,
    setWrapLines,
    onNavigateRelativeLink,
    onSelectSheet,
    gridSearch,
    setGridSearch,
    chartData,
  } = props;
  return (
    <>
      {isPdfVisual && <PdfVisualViewer rawUrl={rawUrl} fileName={selectedFile.name} setPdfTab={setPdfTab} />}
      {isReader && (
        <ReaderContent
          selectedFile={selectedFile}
          fileContent={fileContent}
          docViewTab={docViewTab}
          setDocViewTab={setDocViewTab}
          docSearch={docSearch}
          setDocSearch={setDocSearch}
          fontSize={fontSize}
          setFontSize={setFontSize}
        />
      )}
      {isMarkdown && (
        <MarkdownViewer
          content={fileContent?.content}
          mdTab={mdTab}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
          {...(onNavigateRelativeLink ? { onNavigateRelativeLink } : {})}
        />
      )}
      {isJsonFile && <JsonTreeViewer content={fileContent?.content} />}
      {isHtmlFile && (
        <HtmlDocumentViewer
          content={fileContent?.content}
          filename={selectedFile.name}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
        />
      )}
      {isCodeOrText && !isJsonFile && !isHtmlFile && (
        <CodeTextViewer
          content={fileContent?.content}
          filename={selectedFile.name}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
        />
      )}
      {fileContent?.type === 'spreadsheet' && fileContent.data && (
        <SpreadsheetViewer
          headers={fileContent.data.headers}
          rows={fileContent.data.rows}
          {...(fileContent.data.sheets !== undefined ? { sheets: fileContent.data.sheets } : {})}
          {...(fileContent.data.active_sheet !== undefined ? { activeSheet: fileContent.data.active_sheet } : {})}
          {...(onSelectSheet ? { onSelectSheet } : {})}
          gridSearch={gridSearch}
          setGridSearch={setGridSearch}
          chartData={chartData}
        />
      )}
      <MediaOrArchiveViewer selectedFile={selectedFile} fileContent={fileContent} rawUrl={rawUrl} />
    </>
  );
}

export function UniversalDocumentViewer({
  selectedFile,
  fileContent,
  loadingContent,
  rawUrl: customRawUrl,
  onClose,
  onNavigateRelativeLink,
  onSelectSheet,
  onSaveContent,
}: Readonly<UniversalDocumentViewerProps>) {
  const [pdfTab, setPdfTab] = useState<PdfTabMode>('visual');
  const [mdTab, setMdTab] = useState<MarkdownTabMode>('formatted');
  const [gridSearch, setGridSearch] = useState('');
  const [copied, setCopied] = useState(false);
  const [wrapLines, setWrapLines] = useState(true);
  const [fontSize, setFontSize] = useState<ReaderFontSize>('sm');
  const [docSearch, setDocSearch] = useState('');
  const [docViewTab, setDocViewTab] = useState<'structured' | 'text'>('structured');
  const copyTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const viewerRootRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    return () => {
      if (copyTimerRef.current) clearTimeout(copyTimerRef.current);
    };
  }, []);

  useEffect(() => {
    setDocViewTab('structured');
  }, [selectedFile.path]);

  const flags = computeViewerFileFlags(selectedFile, fileContent, pdfTab, customRawUrl, onSaveContent);
  const editor = useViewerEditing(
    selectedFile.path,
    flags.isDelimitedEditable,
    flags.rawUrl,
    fileContent,
    onSaveContent
  );
  const find = useViewerFind(viewerRootRef, editor.isEditing, selectedFile.path);

  const fileExt = useMemo(() => {
    const parts = selectedFile.name.split('.');
    return parts.length > 1 ? parts.pop()?.toUpperCase() || 'ARQUIVO' : 'ARQUIVO';
  }, [selectedFile.name]);

  const copyToClipboard = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      if (copyTimerRef.current) clearTimeout(copyTimerRef.current);
      copyTimerRef.current = setTimeout(() => setCopied(false), 2000);
    } catch {
      // Ignora falha de clipboard silenciosamente
    }
  };

  const chartData = useMemo<ChartDataPoint[] | null>(() => computeCsvChartData(fileContent), [fileContent]);

  if (loadingContent && !flags.isPdfVisual) {
    return <ViewerLoadingState fileName={selectedFile.name} />;
  }

  if (fileContent?.error) {
    return (
      <ViewerErrorState
        error={fileContent.error}
        rawUrl={flags.rawUrl}
        downloadUrl={flags.downloadUrl}
        fileName={selectedFile.name}
      />
    );
  }

  return (
    <div ref={viewerRootRef} className="relative flex min-h-0 grow flex-col space-y-3">
      <ViewerHeaderToolbar
        fileExt={fileExt}
        selectedFile={selectedFile}
        pdfTab={pdfTab}
        setPdfTab={setPdfTab}
        isMarkdown={flags.isMarkdown}
        mdTab={mdTab}
        setMdTab={setMdTab}
        fileContent={fileContent}
        copied={copied}
        copyToClipboard={copyToClipboard}
        rawUrl={flags.rawUrl}
        downloadUrl={flags.downloadUrl}
        onClose={onClose}
        {...(flags.isEditable && !editor.isEditing ? { onStartEdit: editor.startEditing } : {})}
      />

      {find.findOpen && !editor.isEditing && (
        <ViewerFindBar
          findInputRef={find.findInputRef}
          findQuery={find.findQuery}
          setFindQuery={find.setFindQuery}
          findIdx={find.findIdx}
          findTotal={find.findTotal}
          onStep={find.gotoFindMatch}
          onClose={find.closeFind}
        />
      )}

      <ViewerContentPanel
        isEditing={editor.isEditing}
        selectedFile={selectedFile}
        fileContent={fileContent}
        rawUrl={flags.rawUrl}
        isPdfVisual={flags.isPdfVisual}
        isReader={flags.isReader}
        isMarkdown={flags.isMarkdown}
        isJsonFile={flags.isJsonFile}
        isHtmlFile={flags.isHtmlFile}
        isCodeOrText={flags.isCodeOrText}
        setPdfTab={setPdfTab}
        docViewTab={docViewTab}
        setDocViewTab={setDocViewTab}
        docSearch={docSearch}
        setDocSearch={setDocSearch}
        fontSize={fontSize}
        setFontSize={setFontSize}
        mdTab={mdTab}
        wrapLines={wrapLines}
        setWrapLines={setWrapLines}
        onNavigateRelativeLink={onNavigateRelativeLink}
        onSelectSheet={onSelectSheet}
        gridSearch={gridSearch}
        setGridSearch={setGridSearch}
        chartData={chartData}
        editValue={editor.editValue}
        isDirty={editor.isDirty}
        editEngine={editor.editEngine}
        saving={editor.saving}
        saveFeedback={editor.saveFeedback}
        onEngineChange={editor.setEditEngine}
        onEditChange={editor.setEditValue}
        onSave={() => void editor.handleSaveEdit()}
        onCancel={editor.cancelEditing}
      />
    </div>
  );
}
