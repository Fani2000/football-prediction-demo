from __future__ import annotations

import os
from typing import Optional

try:
    from twilio.rest import Client  # type: ignore
except Exception:  # noqa: BLE001
    Client = None  # type: ignore


class TwilioConfigError(Exception):
    pass


class TwilioService:
    def __init__(self) -> None:
        self.account_sid: Optional[str] = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token: Optional[str] = os.getenv("TWILIO_AUTH_TOKEN")
        self.from_number: Optional[str] = os.getenv("TWILIO_FROM_NUMBER")

        # Lazy client creation to allow app to run without Twilio configured
        self._client: Optional[Client] = None

    def _ensure_configured(self) -> None:
        if not (self.account_sid and self.auth_token and self.from_number):
            raise TwilioConfigError(
                "Twilio is not configured. Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_FROM_NUMBER."
            )
        if Client is None:
            raise TwilioConfigError("twilio package not installed. Add it to requirements and install.")

    def _get_client(self) -> Client:
        if self._client is None:
            self._ensure_configured()
            self._client = Client(self.account_sid, self.auth_token)
        return self._client

    def send_sms(self, to_number: str, message: str) -> str:
        client = self._get_client()
        msg = client.messages.create(to=to_number, from_=self.from_number, body=message)
        return msg.sid


