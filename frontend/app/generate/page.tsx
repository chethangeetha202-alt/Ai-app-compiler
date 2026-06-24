'use client';

import { useEffect, useMemo, useState } from 'react';
import JsonViewer from '../components/JsonViewer';
import Sidebar from '../components/Sidebar';

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

export default function GeneratePage() {
  const [prompt, setPrompt] = useState('Build a CRM with login, contacts, dashboard, role-based access, and premium plan with payments.');
  const [response, setResponse] = useState<any>(null);
  const [config, setConfig] = useState<any>(null);
  const [status, setStatus] = useState('idle');
  const [error, setError] = useState('');

  useEffect(() => {
    const saved = typeof window !== 'undefined' ? localStorage.getItem('aiappcompiler-config') : null;
    if (saved) {
      try {
        setConfig(JSON.parse(saved));
      } catch {
        // ignore invalid stored config
      }
    }
  }, []);

  useEffect(() => {
    if (config && typeof window !== 'undefined') {
      localStorage.setItem('aiappcompiler-config', JSON.stringify(config, null, 2));
    }
  }, [config]);

  const handleGenerate = async () => {
    setStatus('loading');
    setError('');
    try {
      const res = await fetch(`${apiUrl}/generate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail ?? JSON.stringify(data));
      setResponse(data);
      setConfig(data.plan);
      setStatus('success');
    } catch (err) {
      setError((err as Error).message);
      setStatus('error');
    }
  };

  const displayJson = useMemo(() => response ?? {}, [response]);

  return (
    <main className="min-h-screen bg-slate-950 text-white px-6 py-8">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[300px_1fr]">
        <Sidebar />
        <section className="space-y-8">
          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-8 shadow-xl shadow-slate-900/25">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Generate App</p>
            <h1 className="mt-4 text-3xl font-semibold">Convert requirements into executable JSON configuration</h1>
            <p className="mt-3 text-slate-400">Enter a natural language prompt and generate the full AI application configuration.</p>
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
            <label className="mb-2 block text-sm text-slate-400">Prompt</label>
            <textarea
              value={prompt}
              onChange={(event) => setPrompt(event.target.value)}
              rows={4}
              className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none transition focus:border-sky-500"
            />
            <button onClick={handleGenerate} className="mt-4 rounded-2xl bg-sky-500 px-5 py-3 font-semibold text-slate-950 transition hover:bg-sky-400">
              Generate
            </button>
            <div className="mt-4 text-sm text-slate-400">
              Status: <span className="font-semibold text-white">{status}</span>
              {error && <span className="ml-4 text-rose-400">Error: {error}</span>}
            </div>
            {config && (
              <div className="mt-4 rounded-2xl border border-slate-700 bg-slate-950 p-4 text-slate-200">
                <p className="font-semibold">Stored application config saved locally.</p>
              </div>
            )}
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
            <h2 className="text-xl font-semibold">Output JSON</h2>
            <div className="mt-4 h-[520px]">
              <JsonViewer data={displayJson} />
            </div>
          </div>
        </section>
      </div>
    </main>
  );
}
