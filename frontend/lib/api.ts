const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:5000";

export async function fetchMatches(date: string) {
  const res = await fetch(`${API_BASE}/matches?date=${encodeURIComponent(date)}`, {
    next: { revalidate: 30 }
  });
  if (!res.ok) throw new Error(`Failed to fetch matches: ${res.status}`);
  return res.json();
}

export async function predictMatch(homeTeam: string, awayTeam: string) {
  const res = await fetch(`${API_BASE}/predict`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ homeTeam, awayTeam })
  });
  if (!res.ok) throw new Error(`Prediction failed: ${res.status}`);
  return res.json();
}

export async function sendNotification(phone: string, message: string) {
  const res = await fetch(`${API_BASE}/notify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ phone, message })
  });
  if (!res.ok) {
    const t = await res.text();
    throw new Error(`Notify failed: ${res.status} ${t}`);
  }
  return res.json();
}


