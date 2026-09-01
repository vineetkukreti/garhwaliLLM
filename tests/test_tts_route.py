from fastapi.testclient import TestClient

import app.main as main


def test_tts_route_uses_hindi_proxy_for_garhwali(monkeypatch):
    seen = {}

    async def fake_tts(text, *, language_code, speaker):
        seen["text"] = text
        seen["language_code"] = language_code
        seen["speaker"] = speaker
        return {
            "audio_base64": "d2F2",
            "mime_type": "audio/wav",
            "language_code": language_code,
            "speaker": speaker,
            "model": "bulbul:v3",
            "request_id": "test",
        }

    monkeypatch.setattr(main.speech, "text_to_speech", fake_tts)
    client = TestClient(main.app)

    response = client.post(
        "/v1/tts",
        json={"text": "मैं ठीक छौं।", "language": "gbm", "speaker": "shubh"},
    )

    assert response.status_code == 200
    assert seen == {
        "text": "मैं ठीक छौं।",
        "language_code": "hi-IN",
        "speaker": "shubh",
    }
    assert response.json()["mime_type"] == "audio/wav"
