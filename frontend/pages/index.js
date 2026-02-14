import { useEffect, useState } from "react";
import PaperCard from "../components/PaperCard";
import SubscribeForm from "../components/SubscribeForm";
import { fetchPapers } from "../lib/api";

const defaultFilters = { source: "", tag: "", dateFrom: "", dateTo: "", page: 1 };

export default function HomePage() {
  const [data, setData] = useState({ items: [], total: 0, page: 1, page_size: 20 });
  const [filters, setFilters] = useState(defaultFilters);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const params = new URLSearchParams();
    if (filters.source) params.set("source", filters.source);
    if (filters.tag) params.set("tag", filters.tag);
    if (filters.dateFrom) params.set("date_from", filters.dateFrom);
    if (filters.dateTo) params.set("date_to", filters.dateTo);
    params.set("page", String(filters.page));

    setLoading(true);
    fetchPapers(params.toString())
      .then(setData)
      .finally(() => setLoading(false));
  }, [filters]);

  return (
    <main className="mx-auto max-w-6xl px-4 py-8">
      <section className="mb-8">
        <h1 className="mb-2 text-3xl font-bold">AI Research Aggregator</h1>
        <p className="text-sm text-slate-600">Unified timeline for papers, labs, and releases.</p>
      </section>

      <section className="mb-6 grid gap-3 rounded-xl border border-slate-200 bg-white/70 p-4 md:grid-cols-5">
        <input
          className="rounded-md border border-slate-300 p-2 text-sm"
          placeholder="Filter source"
          value={filters.source}
          onChange={(e) => setFilters((f) => ({ ...f, source: e.target.value, page: 1 }))}
        />
        <input
          className="rounded-md border border-slate-300 p-2 text-sm"
          placeholder="Filter tag"
          value={filters.tag}
          onChange={(e) => setFilters((f) => ({ ...f, tag: e.target.value, page: 1 }))}
        />
        <input
          className="rounded-md border border-slate-300 p-2 text-sm"
          type="date"
          value={filters.dateFrom}
          onChange={(e) => setFilters((f) => ({ ...f, dateFrom: e.target.value, page: 1 }))}
        />
        <input
          className="rounded-md border border-slate-300 p-2 text-sm"
          type="date"
          value={filters.dateTo}
          onChange={(e) => setFilters((f) => ({ ...f, dateTo: e.target.value, page: 1 }))}
        />
        <button className="rounded-md bg-ink px-3 py-2 text-sm font-semibold text-white" onClick={() => setFilters(defaultFilters)}>
          Reset
        </button>
      </section>

      <section className="mb-4 text-sm text-slate-600">Total: {data.total}</section>

      <section className="grid gap-6 md:grid-cols-[2fr_1fr]">
        <div className="space-y-4">
          {loading ? <p>Loading...</p> : data.items.map((paper) => <PaperCard key={paper.id} paper={paper} />)}
          <div className="flex gap-3">
            <button
              className="rounded-md border border-slate-300 px-3 py-2 text-sm disabled:opacity-50"
              disabled={filters.page <= 1}
              onClick={() => setFilters((f) => ({ ...f, page: f.page - 1 }))}
            >
              Previous
            </button>
            <button
              className="rounded-md border border-slate-300 px-3 py-2 text-sm"
              onClick={() => setFilters((f) => ({ ...f, page: f.page + 1 }))}
            >
              Next
            </button>
          </div>
        </div>
        <SubscribeForm />
      </section>
    </main>
  );
}
