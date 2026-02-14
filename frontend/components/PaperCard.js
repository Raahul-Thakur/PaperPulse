import Link from "next/link";

export default function PaperCard({ paper }) {
  return (
    <article className="rounded-xl border border-slate-200 bg-white/80 p-5 shadow-sm backdrop-blur">
      <div className="mb-2 flex items-center justify-between gap-4">
        <p className="text-xs font-semibold uppercase tracking-wide text-sea">{paper.source}</p>
        <p className="text-xs text-slate-500">{new Date(paper.publication_date).toLocaleDateString()}</p>
      </div>
      <h2 className="mb-2 text-lg font-semibold leading-tight text-ink">
        <Link href={`/papers/${paper.id}`} className="hover:text-sea">
          {paper.title}
        </Link>
      </h2>
      <p className="line-clamp-3 text-sm text-slate-600">{paper.abstract || "No abstract available."}</p>
      <div className="mt-3 flex flex-wrap gap-2">
        {(paper.tags || []).map((tag) => (
          <span key={`${paper.id}-${tag}`} className="rounded-full bg-orange-100 px-2 py-1 text-xs font-medium text-orange-700">
            {tag}
          </span>
        ))}
      </div>
    </article>
  );
}
