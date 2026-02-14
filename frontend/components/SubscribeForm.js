import { useState } from "react";
import { subscribe } from "../lib/api";

export default function SubscribeForm() {
  const [email, setEmail] = useState("");
  const [topics, setTopics] = useState("LLM,Alignment");
  const [companies, setCompanies] = useState("openai_blog,anthropic_blog");
  const [frequency, setFrequency] = useState("daily");
  const [message, setMessage] = useState("");

  async function onSubmit(e) {
    e.preventDefault();
    try {
      await subscribe({
        email,
        topics: topics.split(",").map((t) => t.trim()).filter(Boolean),
        companies: companies.split(",").map((c) => c.trim()).filter(Boolean),
        frequency,
      });
      setMessage("Subscribed successfully.");
    } catch {
      setMessage("Subscription failed.");
    }
  }

  return (
    <form onSubmit={onSubmit} className="rounded-xl border border-slate-200 bg-white/80 p-5 shadow-sm">
      <h3 className="mb-3 text-lg font-semibold">Subscribe for alerts</h3>
      <input
        className="mb-2 w-full rounded-md border border-slate-300 p-2 text-sm"
        type="email"
        placeholder="you@example.com"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        required
      />
      <input
        className="mb-2 w-full rounded-md border border-slate-300 p-2 text-sm"
        type="text"
        placeholder="Topics: LLM, Vision"
        value={topics}
        onChange={(e) => setTopics(e.target.value)}
      />
      <input
        className="mb-2 w-full rounded-md border border-slate-300 p-2 text-sm"
        type="text"
        placeholder="Companies: openai_blog, deepmind_blog"
        value={companies}
        onChange={(e) => setCompanies(e.target.value)}
      />
      <select className="mb-3 w-full rounded-md border border-slate-300 p-2 text-sm" value={frequency} onChange={(e) => setFrequency(e.target.value)}>
        <option value="daily">Daily</option>
        <option value="instant">Instant</option>
      </select>
      <button className="w-full rounded-md bg-sea px-3 py-2 text-sm font-semibold text-white hover:bg-sky-600" type="submit">
        Subscribe
      </button>
      {message ? <p className="mt-2 text-xs text-slate-600">{message}</p> : null}
    </form>
  );
}
