import Link from 'next/link';

const navLinks = [
  { href: '/', label: 'Home' },
  { href: '/generate', label: 'Generate App' },
  { href: '/validate', label: 'Validation Report' },
  { href: '/repair', label: 'Repair Report' },
  { href: '/simulate', label: 'Runtime Simulation' },
  { href: '/metrics', label: 'Metrics Dashboard' },
];

export default function Sidebar() {
  return (
    <aside className="w-full max-w-xs rounded-3xl border border-slate-800 bg-slate-900 p-6 shadow-xl shadow-slate-900/25">
      <p className="mb-4 text-sm uppercase tracking-[0.3em] text-slate-400">Navigation</p>
      <nav className="space-y-3">
        {navLinks.map((link) => (
          <Link
            key={link.href}
            href={link.href}
            className="block rounded-2xl border border-slate-700 px-4 py-3 text-slate-100 transition hover:border-sky-500 hover:text-white"
          >
            {link.label}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
