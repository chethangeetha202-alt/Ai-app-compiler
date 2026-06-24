'use client';

import { useEffect, useMemo, useState } from 'react';
import JsonViewer from '../components/JsonViewer';
import Sidebar from '../components/Sidebar';

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

export default function RepairPage() {
  const [configText, setConfigText] = useState('');
  const [report, setReport] = useState<any>(null);
  const [status, setStatus] = useState('idle');
  const [error, setError] = useState('');

  useEffect(() => {
    const saved = typeof window !== 'undefined' ? localStorage.getItem('aiappcompiler-config') : null;
    if (saved) {
      setConfigText(saved);
    }
  }, []);

  const handleRepair = async () => {
    setStatus('loading');
    setError('');
    try {
      const config = JSON.parse(configText || '{}');
      const res = await fetch(`${apiUrl}/repair`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ config }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail ?? JSON.stringify(data));
      setReport(data);
      if (data.repaired_config) {
        localStorage.setItem('aiappcompiler-config', JSON.stringify(data.repaired_config, null, 2));
        setConfigText(JSON.stringify(data.repaired_config, null, 2));
      }
      setStatus('success');
    } catch (err) {
      setError((err as Error).message);
      setStatus('error');
    }
  };

  const displayJson = useMemo(() => report ?? {}, [report]);

  return (
    <main className="min-h-screen bg-slate-950 text-white px-6 py-8">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[300px_1fr]">
        <Sidebar />
        <section className="space-y-8">
          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-8 shadow-xl shadow-slate-900/25">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Repair Report</p>
            <h1 className="mt-4 text-3xl font-semibold">Repair invalid configuration sections</h1>
            <p className="mt-3 text-slate-400">Repair only the failed parts of your configuration without regenerating the entire plan.</p>
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
            <label className="mb-2 block text-sm text-slate-400">Application Configuration JSON</label>
            <textarea
              value={configText}
              onChange={(event) => setConfigText(event.target.value)}
              rows={10}
              className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none transition focus:border-sky-500"
            />
            <div className="mt-4 flex flex-wrap gap-3">
              <button onClick={handleRepair} className="rounded-2xl bg-amber-500 px-5 py-3 font-semibold text-slate-950 transition hover:bg-amber-400">
                Repair
              </button>
              <button
                onClick={() => setConfigText(localStorage.getItem('aiappcompiler-config') ?? '')}
                className="rounded-2xl border border-slate-700 px-5 py-3 font-semibold text-slate-100 transition hover:border-sky-500"
              >
                Load saved config
              </button>
            </div>
            <div className="mt-4 text-sm text-slate-400">
              Status: <span className="font-semibold text-white">{status}</span>
              {error && <span className="ml-4 text-rose-400">Error: {error}</span>}
            </div>
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
            <h2 className="text-xl font-semibold">Repair Output</h2>
            <div className="mt-4 h-[520px]">
              <JsonViewer data={displayJson} />
            </div>
          </div>
        </section>
      </div>
    </main>
  );
}
