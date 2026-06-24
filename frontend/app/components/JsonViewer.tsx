'use client';

import dynamic from 'next/dynamic';
import { useMemo } from 'react';

const MonacoEditor = dynamic(() => import('@monaco-editor/react'), {
  ssr: false,
  loading: () => <div className="p-4 text-sm text-slate-300">Loading JSON viewer...</div>,
});

interface JsonViewerProps {
  data: unknown;
}

export default function JsonViewer({ data }: JsonViewerProps) {
  const json = useMemo(() => JSON.stringify(data ?? {}, null, 2), [data]);

  return (
    <div className="h-full rounded-3xl overflow-hidden border border-slate-800 bg-slate-950">
      <MonacoEditor
        height="100%"
        defaultLanguage="json"
        value={json}
        options={{ readOnly: true, minimap: { enabled: false }, wordWrap: 'on' }}
        theme="vs-dark"
      />
    </div>
  );
}
