import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'AI App Compiler',
  description: 'Generate, validate, repair, and simulate AI application configurations.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
