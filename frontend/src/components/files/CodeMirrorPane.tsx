'use client';

import { forwardRef, useEffect, useImperativeHandle, useRef } from 'react';
import { Compartment, EditorState } from '@codemirror/state';
import { EditorView, basicSetup } from 'codemirror';
import { languages } from '@codemirror/language-data';

export interface CodeMirrorPaneHandle {
  getSelection: () => { from: number; to: number; text: string };
  getLineBounds: () => { start: number; end: number };
  getRange: (from: number, to: number) => string;
  replaceRange: (from: number, to: number, text: string) => void;
}

interface CodeMirrorPaneProps {
  readonly filename: string;
  readonly value: string;
  readonly readOnly?: boolean;
  readonly lineWrap?: boolean;
  readonly onChange?: (value: string) => void;
  readonly className?: string;
}

const EDITOR_THEME = EditorView.theme(
  {
    '&': { height: '100%', fontSize: '12px' },
    '.cm-scroller': { fontFamily: 'var(--font-mono, ui-monospace, monospace)', lineHeight: '1.55' },
    '.cm-content': { padding: '10px 0' },
    '.cm-gutters': { backgroundColor: 'transparent', color: '#64748b', border: 'none' },
    '.cm-activeLine': { backgroundColor: 'rgba(255,255,255,0.04)' },
    '.cm-activeLineGutter': { backgroundColor: 'transparent' },
    '&.cm-focused': { outline: 'none' },
  },
  { dark: true },
);

const CodeMirrorPane = forwardRef<CodeMirrorPaneHandle, Readonly<CodeMirrorPaneProps>>(function CodeMirrorPane(
  { filename, value, readOnly = false, lineWrap = false, onChange, className },
  ref,
) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const viewRef = useRef<EditorView | null>(null);
  const langCompartment = useRef(new Compartment());
  const modeCompartment = useRef(new Compartment());
  const wrapCompartment = useRef(new Compartment());
  const onChangeRef = useRef(onChange);
  onChangeRef.current = onChange;

  useImperativeHandle(ref, () => ({
    getSelection: () => {
      const view = viewRef.current;
      if (!view) return { from: 0, to: 0, text: '' };
      const sel = view.state.selection.main;
      return { from: sel.from, to: sel.to, text: view.state.sliceDoc(sel.from, sel.to) };
    },
    getLineBounds: () => {
      const view = viewRef.current;
      if (!view) return { start: 0, end: 0 };
      const pos = view.state.selection.main.head;
      const line = view.state.doc.lineAt(pos);
      return { start: line.from, end: line.to };
    },
    getRange: (from: number, to: number) => {
      const view = viewRef.current;
      return view ? view.state.sliceDoc(from, to) : '';
    },
    replaceRange: (from: number, to: number, text: string) => {
      const view = viewRef.current;
      if (!view) return;
      view.dispatch({
        changes: { from, to, insert: text },
        selection: { anchor: from + text.length },
      });
      view.focus();
    },
  }));

  useEffect(() => {
    if (!containerRef.current) return;
    const view = new EditorView({
      doc: value,
      extensions: [
        basicSetup,
        EDITOR_THEME,
        langCompartment.current.of([]),
        modeCompartment.current.of(readOnly ? [EditorState.readOnly.of(true), EditorView.editable.of(false)] : []),
        wrapCompartment.current.of(lineWrap ? [EditorView.lineWrapping] : []),
        EditorView.updateListener.of((update) => {
          if (update.docChanged) onChangeRef.current?.(update.state.doc.toString());
        }),
      ],
      parent: containerRef.current,
    });
    viewRef.current = view;
    return () => {
      view.destroy();
      viewRef.current = null;
    };
    // Montagem única: valor/modo/idioma são sincronizados por efeitos abaixo.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Detecção de linguagem por extensão/nome de arquivo
  useEffect(() => {
    const view = viewRef.current;
    if (!view) return;
    let cancelled = false;
    const ext = filename.includes('.') ? filename.split('.').pop()?.toLowerCase() : undefined;
    const base = filename.split(/[\\/]/).pop() ?? filename;
    const description = languages.find(
      (d) =>
        (ext !== undefined && d.extensions?.includes(ext)) || (d.filename instanceof RegExp && d.filename.test(base)),
    );
    void (async () => {
      const support = description ? await description.load() : null;
      if (cancelled || !viewRef.current) return;
      viewRef.current.dispatch({
        effects: langCompartment.current.reconfigure(support ? [support] : []),
      });
    })();
    return () => {
      cancelled = true;
    };
  }, [filename]);

  // Sincroniza modo somente-leitura
  useEffect(() => {
    const view = viewRef.current;
    if (!view) return;
    view.dispatch({
      effects: modeCompartment.current.reconfigure(
        readOnly ? [EditorState.readOnly.of(true), EditorView.editable.of(false)] : [],
      ),
    });
  }, [readOnly]);

  // Sincroniza quebra de linha
  useEffect(() => {
    const view = viewRef.current;
    if (!view) return;
    view.dispatch({
      effects: wrapCompartment.current.reconfigure(lineWrap ? [EditorView.lineWrapping] : []),
    });
  }, [lineWrap]);

  // Sincroniza valor externo (ex.: após salvar/refetch) sem perder cursor
  useEffect(() => {
    const view = viewRef.current;
    if (!view || view.state.doc.toString() === value) return;
    const cursor = view.state.selection.main.head;
    view.dispatch({
      changes: { from: 0, to: view.state.doc.length, insert: value },
      selection: { anchor: Math.min(cursor, value.length) },
    });
  }, [value]);

  return <div ref={containerRef} className={className ?? 'h-full min-h-64 w-full overflow-hidden'} />;
});

export default CodeMirrorPane;
