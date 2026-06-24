import Link from 'next/link';
import Sidebar from './components/Sidebar';

export default function HomePage() {
  return (
    <main className="min-h-screen bg-slate-950 text-white px-6 py-8">
      <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[300px_1fr]">
        <Sidebar />
        <section className="space-y-8">
          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-8 shadow-xl shadow-slate-900/25">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">AI App Compiler</p>
            <h1 className="mt-4 text-4xl font-semibold text-white">A complete AI application compiler workflow</h1>
            <p className="mt-4 max-w-3xl text-slate-300">
              Convert natural language requirements into validated executable JSON configurations. The backend pipeline includes intent extraction, system design, schema generation, refinement, validation, repair, and runtime simulation.
            </p>
          </div>

          <div className="grid gap-6 md:grid-cols-2">
            <Link href="/generate" className="rounded-3xl border border-slate-800 bg-slate-900 p-6 transition hover:border-sky-500">
              <h2 className="text-xl font-semibold">Generate App</h2>
              <p className="mt-2 text-slate-400">Create a full JSON configuration from a natural language product prompt.</p>
            </Link>
            <Link href="/validate" className="rounded-3xl border border-slate-800 bg-slate-900 p-6 transition hover:border-emerald-500">
              <h2 className="text-xl font-semibold">Validation Report</h2>
              <p className="mt-2 text-slate-400">Check the generated configuration for missing keys, broken relationships, and schema mismatches.</p>
            </Link>
            <Link href="/repair" className="rounded-3xl border border-slate-800 bg-slate-900 p-6 transition hover:border-amber-500">
              <h2 className="text-xl font-semibold">Repair Report</h2>
              <p className="mt-2 text-slate-400">Repair only failed sections to restore the configuration to a valid state.</p>
            </Link>
            <Link href="/simulate" className="rounded-3xl border border-slate-800 bg-slate-900 p-6 transition hover:border-violet-500">
              <h2 className="text-xl font-semibold">Runtime Simulation</h2>
              <p className="mt-2 text-slate-400">Simulate the generated runtime output and execution result.</p>
            </Link>
          </div>

          <div className="rounded-3xl border border-slate-800 bg-slate-900 p-8 shadow-xl shadow-slate-900/25">
            <h2 className="text-2xl font-semibold">Project Status</h2>
            <ul className="mt-4 space-y-3 text-slate-300">
              <li>• Backend FastAPI endpoints: `/generate`, `/validate`, `/repair`, `/simulate`, `/metrics`.</li>
              <li>• Shared pipeline modules: `backend/pipeline.py`, `validators/validator.py`, `repair_engine/engine.py`, `runtime/simulator.py`.</li>
              <li>• Frontend pages for each major workflow step.</li>
              <li>• SQLite metrics and evaluation dataset support.</li>
            </ul>
          </div>
        </section>
      </div>
    </main>
  );
}
