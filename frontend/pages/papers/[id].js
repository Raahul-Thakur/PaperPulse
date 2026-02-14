import Link from "next/link";
import { fetchPaperById } from "../../lib/api";

export default function PaperDetail({ paper }) {
  if (!paper) {
    return <main className="mx-auto max-w-4xl px-4 py-8">Paper not found.</main>;
  }

  const summary = paper.summary || {};

  return (
    <main className="mx-auto max-w-4xl px-4 py-8">
      <Link href="/" className="mb-4 inline-block text-sm font-semibold text-sea">Back to feed</Link>
      <h1 className="mb-3 text-3xl font-bold">{paper.title}</h1>
      <p className="mb-2 text-sm text-slate-600">Source: {paper.source}</p>
      <p className="mb-6 text-sm text-slate-600">Published: {new Date(paper.publication_date).toLocaleString()}</p>
      <section className="mb-6 rounded-xl border border-slate-200 bg-white/80 p-5">
        <h2 className="mb-2 text-xl font-semibold">Abstract</h2>
        <p className="text-sm leading-relaxed text-slate-700">{paper.abstract || "No abstract available."}</p>
      </section>
      <section className="rounded-xl border border-slate-200 bg-white/80 p-5">
        <h2 className="mb-3 text-xl font-semibold">Structured Summary</h2>
        <ul className="space-y-2 text-sm text-slate-700">
          <li><strong>TLDR:</strong> {summary.tldr || "N/A"}</li>
          <li><strong>Core Contribution:</strong> {summary.core_contribution || "N/A"}</li>
          <li><strong>Why It Matters:</strong> {summary.why_it_matters || "N/A"}</li>
          <li><strong>Limitations:</strong> {summary.limitations || "N/A"}</li>
          <li><strong>Future Direction:</strong> {summary.future_direction || "N/A"}</li>
        </ul>
      </section>
    </main>
  );
}

export async function getServerSideProps(context) {
  const { id } = context.params;
  try {
    const paper = await fetchPaperById(id);
    return { props: { paper } };
  } catch {
    return { props: { paper: null } };
  }
}
