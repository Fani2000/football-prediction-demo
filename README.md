## Soccer Matches & Predictions (Flask + Next.js + Twilio)

Full-stack app to view soccer matches, get simple predictions, and send SMS notifications via Twilio.

### Prerequisites

- Python 3.11+
- Node.js 18+
- Twilio account (optional for SMS; app runs without it)
- Optional: API-Football key to fetch real fixtures; otherwise mock data is used

### Backend (Flask)

1. Create and activate a virtualenv (recommended)
2. Install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

3. Set environment variables (create a `.env` if you prefer and `export`/`set` them in your shell):

```bash
# Required for Twilio SMS (optional if you won't send SMS)
export TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
export TWILIO_AUTH_TOKEN=your_auth_token
export TWILIO_FROM_NUMBER=+15551234567

# Optional: API-Football (if unset, backend serves mock matches)
export API_FOOTBALL_KEY=your_api_key
export API_FOOTBALL_BASE_URL=https://v3.football.api-sports.io

export PORT=5000
```

4. Run the server:

```bash
python app.py
```

Endpoints:
- `GET /health` → `{ status: "ok" }`
- `GET /matches?date=YYYY-MM-DD` → `{ matches: Match[] }`
- `POST /predict` → body `{ homeTeam, awayTeam }` → probabilities
- `POST /notify` → body `{ phone, message }` → sends SMS via Twilio

### Frontend (Next.js)

1. Install dependencies:

```bash
cd frontend
npm install
```

2. Configure the backend URL (defaults to `http://localhost:5000`). You can set:

```bash
export NEXT_PUBLIC_API_BASE_URL=http://localhost:5000
```

3. Start the dev server:

```bash
npm run dev
```

Open `http://localhost:3000`.

### Notes

- Without `API_FOOTBALL_KEY`, the backend returns mock fixtures.
- Without Twilio env vars, `/notify` returns an error; the rest of the app works.
- The prediction service is a simple heuristic placeholder. Replace with your model if needed.


