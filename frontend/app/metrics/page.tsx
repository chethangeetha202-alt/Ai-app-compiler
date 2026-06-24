'use client';

import { useEffect, useState } from 'react';
import Sidebar from '../components/Sidebar';

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

export default function MetricsPage() {
  const [metrics, setMetrics] = useState<any>(null);
  const [status, setStatus] = useState('loading');
  const [error, setError] = useState('');

  useEffect(() => {
    async function fetchMetrics() {
      try {
        const res = await fetch(`${apiUrl}/metrics`);
        const data = await res.json();
        if (!res.ok) throw new Error(data.detail ?? JSON.stringify(data));
        setMetrics(data);
        setStatus('success');
      } catch (err) {
        setError((err as Error).message);
        setStatus('error');
      }
    }
    fetchMetrics();
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-white px-6 py-8">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[300px_1fr]">
        <Sidebar />
        <section className="space-y-8">
          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-8 shadow-xl shadow-slate-900/25">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Metrics Dashboard</p>
            <h1 className="mt-4 text-3xl font-semibold">Track success rate, retries, and latency</h1>
            <p className="mt-3 text-slate-400">View evaluation and runtime metrics from the backend pipeline.</p>
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
            <div className="flex items-center justify-between">
              <h2 className="text-xl font-semibold">Current Metrics</h2>
              <span className="text-sm text-slate-400">Status: {status}</span>
            </div>
            {metrics ? (
              <div className="mt-6 space-y-6">
                <div className="rounded-3xl border border-slate-800 bg-slate-950 p-6">
                  <p className="text-slate-400">Success Rate</p>
                  <p className="mt-2 text-4xl font-semibold text-white">{metrics.success_rate ?? 0}</p>
                </div>
                <div className="grid gap-4 md:grid-cols-3">
                  <div className="rounded-3xl border border-slate-800 bg-slate-950 p-6">
                    <p className="text-slate-400">Validation Failures</p>
                    <p className="mt-2 text-3xl font-semibold text-white">{metrics.validation_failures ?? 0}</p>
                  </div>
                  <div className="rounded-3xl border border-slate-800 bg-slate-950 p-6">
                    <p className="text-slate-400">Repair Count</p>
                    <p className="mt-2 text-3xl font-semibold text-white">{metrics.repair_count ?? 0}</p>
                  </div>
                  <div className="rounded-3xl border border-slate-800 bg-slate-950 p-6">
                    <p className="text-slate-400">Total Prompts</p>
                    <p className="mt-2 text-3xl font-semibold text-white">{metrics.total_prompts ?? 0}</p>
                  </div>
                </div>

                <div className="space-y-4">
                  <h3 className="text-lg font-semibold">Latency by Stage</h3>
                  {metrics.latency ? (
                    Object.entries(metrics.latency).map(([stage, value]) => {
                      const numericValue = typeof value === 'number' ? value : Number(value ?? 0);
                      return (
                        <div key={stage} className="space-y-2 rounded-3xl border border-slate-800 bg-slate-950 p-4">
                          <div className="flex items-center justify-between text-sm text-slate-400">
                            <span>{stage}</span>
                            <span>{numericValue} ms</span>
                          </div>
                          <div className="h-2 overflow-hidden rounded-full bg-slate-700">
                            <div className="h-full rounded-full bg-sky-500" style={{ width: `${Math.min(numericValue / 10, 100)}%` }} />
                          </div>
                        </div>
                      );
                    })
                  ) : (
                    <p className="text-slate-400">No latency data available.</p>
                  )}
                </div>
              </div>
            ) : (
              <p className="mt-6 text-slate-400">Unable to load metrics. {error}</p>
            )}
          </div>
        </section>
      </div>
    </main>
  );
}
