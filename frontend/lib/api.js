export const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

export async function fetchPapers(params = "") {
  const res = await fetch(`${API_BASE_URL}/papers${params ? `?${params}` : ""}`);
  if (!res.ok) {
    throw new Error("Failed to fetch papers");
  }
  return res.json();
}

export async function fetchPaperById(id) {
  const res = await fetch(`${API_BASE_URL}/papers/${id}`);
  if (!res.ok) {
    throw new Error("Failed to fetch paper");
  }
  return res.json();
}

export async function subscribe(payload) {
  const res = await fetch(`${API_BASE_URL}/subscribe`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    throw new Error("Failed to subscribe");
  }
  return res.json();
}
