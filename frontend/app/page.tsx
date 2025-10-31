"use client";

import { useEffect, useMemo, useState } from "react";
import { fetchMatches, predictMatch, sendNotification } from "../lib/api";

type Match = {
  id: string;
  utcDate: string;
  homeTeam: string;
  awayTeam: string;
  competition: string;
  venue: string;
  status: string;
};

export default function Page() {
  const [matches, setMatches] = useState<Match[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selected, setSelected] = useState<Match | null>(null);
  const [prediction, setPrediction] = useState<any>(null);
  const [phone, setPhone] = useState("");
  const today = useMemo(() => new Date().toISOString().slice(0, 10), []);

  useEffect(() => {
    (async () => {
      try {
        setLoading(true);
        const result = await fetchMatches(today);
        setMatches(result.matches || []);
      } catch (e: any) {
        setError(e?.message ?? "Failed to load matches");
      } finally {
        setLoading(false);
      }
    })();
  }, [today]);

  const onPredict = async (m: Match) => {
    setSelected(m);
    setPrediction(null);
    try {
      const p = await predictMatch(m.homeTeam, m.awayTeam);
      setPrediction(p);
    } catch (e: any) {
      setError(e?.message ?? "Prediction failed");
    }
  };

  const onNotify = async () => {
    if (!phone) return;
    const text = selected
      ? `Prediction for ${selected.homeTeam} vs ${selected.awayTeam}: ` +
        `${prediction?.probabilities?.homeWin ?? "?"} home, ` +
        `${prediction?.probabilities?.draw ?? "?"} draw, ` +
        `${prediction?.probabilities?.awayWin ?? "?"} away.`
      : "Subscribe to soccer updates!";
    try {
      await sendNotification(phone, text);
      alert("SMS sent!");
    } catch (e: any) {
      alert(e?.message ?? "Failed to send SMS");
    }
  };

  return (
    <div>
      <section style={{ marginBottom: 24 }}>
        <h2>Today: {today}</h2>
        {loading && <p>Loading matches…</p>}
        {error && <p style={{ color: 'crimson' }}>{error}</p>}
        {!loading && matches.length === 0 && <p>No matches found.</p>}
        <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
          {matches.map(m => (
            <li key={m.id} style={{ border: '1px solid #ddd', padding: 12, borderRadius: 8, marginBottom: 8 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', gap: 12, alignItems: 'center' }}>
                <div>
                  <div style={{ fontWeight: 600 }}>{m.homeTeam} vs {m.awayTeam}</div>
                  <div style={{ fontSize: 13, color: '#555' }}>{m.competition} • {m.venue} • {m.status}</div>
                  <div style={{ fontSize: 12, color: '#777' }}>{m.utcDate}</div>
                </div>
                <button onClick={() => onPredict(m)}>Predict</button>
              </div>
            </li>
          ))}
        </ul>
      </section>

      <section style={{ marginBottom: 24 }}>
        <h2>Prediction</h2>
        {!selected && <p>Select a match to see prediction.</p>}
        {selected && (
          <div style={{ border: '1px dashed #aaa', padding: 12, borderRadius: 8 }}>
            <div style={{ marginBottom: 8 }}>
              <strong>{selected.homeTeam}</strong> vs <strong>{selected.awayTeam}</strong>
            </div>
            {prediction ? (
              <div>
                <div>Home win: {prediction.probabilities.homeWin}</div>
                <div>Draw: {prediction.probabilities.draw}</div>
                <div>Away win: {prediction.probabilities.awayWin}</div>
                <div style={{ fontSize: 12, color: '#777' }}>Model: {prediction.model}</div>
              </div>
            ) : (
              <div>Click Predict to calculate.</div>
            )}
          </div>
        )}
      </section>

      <section>
        <h2>SMS Notification</h2>
        <div style={{ display: 'flex', gap: 8 }}>
          <input
            placeholder="E.164 phone e.g. +15551234567"
            value={phone}
            onChange={e => setPhone(e.target.value)}
            style={{ flex: 1, padding: 8 }}
          />
          <button onClick={onNotify} disabled={!phone}>Send SMS</button>
        </div>
      </section>
    </div>
  );
}


