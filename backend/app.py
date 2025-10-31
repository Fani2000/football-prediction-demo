from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime

from services.football_provider import FootballProvider
from services.prediction_service import PredictionService
from services.twilio_service import TwilioService, TwilioConfigError

from dotenv import load_dotenv
load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)

    provider = FootballProvider()
    predictor = PredictionService()
    twilio_service = TwilioService()

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/matches")
    def get_matches():
        date_param = request.args.get("date")
        match_date: datetime | None = None
        if date_param:
            try:
                match_date = datetime.strptime(date_param, "%Y-%m-%d")
            except ValueError:
                return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

        try:
            matches = provider.get_matches(match_date)
            return jsonify({"matches": [m.to_json() for m in matches]})
        except Exception as exc:  # noqa: BLE001
            return jsonify({"error": str(exc)}), 500

    @app.post("/predict")
    def predict():
        data = request.get_json(silent=True) or {}
        home = data.get("homeTeam")
        away = data.get("awayTeam")
        if not home or not away:
            return jsonify({"error": "homeTeam and awayTeam are required"}), 400
        prediction = predictor.predict(home, away)
        return jsonify(prediction)

    @app.post("/notify")
    def notify():
        data = request.get_json(silent=True) or {}
        phone = data.get("phone")
        message = data.get("message")
        if not phone or not message:
            return jsonify({"error": "phone and message are required"}), 400
        try:
            sid = twilio_service.send_sms(phone, message)
            return jsonify({"status": "sent", "sid": sid})
        except TwilioConfigError as cfg_err:
            return jsonify({"error": str(cfg_err)}), 400
        except Exception as exc:  # noqa: BLE001
            return jsonify({"error": str(exc)}), 500

    return app


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    create_app().run(host="0.0.0.0", port=port, debug=True)


