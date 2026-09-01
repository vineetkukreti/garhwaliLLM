import asyncio
import base64

import app.speech as speech


def test_webm_with_codec_is_not_sent_directly_to_sarvam():
    assert not speech.sarvam_accepts("audio/webm;codecs=opus")
    assert speech.extension_for("audio/webm;codecs=opus") == "wav"


def test_supported_wav_is_sent_without_conversion():
    assert speech.sarvam_accepts("audio/wav")
    assert speech.extension_for("audio/wav") == "wav"


def test_transcribe_converts_browser_webm_before_upload(monkeypatch):
    posted = {}

    monkeypatch.setattr(speech, "api_key", lambda: "test-key")
    monkeypatch.setattr(
        speech,
        "convert_to_wav",
        lambda audio, content_type: b"converted-wav" if audio == b"webm" else b"",
    )

    class Response:
        status_code = 200

        def json(self):
            return {
                "transcript": "नमस्कार",
                "language_code": "hi-IN",
                "request_id": "req-test",
            }

    class Client:
        def __init__(self, timeout):
            self.timeout = timeout

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return None

        async def post(self, url, headers, files, data):
            posted["url"] = url
            posted["headers"] = headers
            posted["files"] = files
            posted["data"] = data
            return Response()

    monkeypatch.setattr(speech.httpx, "AsyncClient", Client)

    result = asyncio.run(
        speech.transcribe(b"webm", content_type="audio/webm;codecs=opus")
    )

    filename, payload, upload_type = posted["files"]["file"]
    assert result["transcript"] == "नमस्कार"
    assert filename == "speech.wav"
    assert payload == b"converted-wav"
    assert upload_type == "audio/wav"


def test_text_to_speech_posts_sarvam_payload(monkeypatch):
    posted = {}

    monkeypatch.setattr(speech, "api_key", lambda: "test-key")

    class Response:
        status_code = 200

        def json(self):
            return {
                "audios": [base64.b64encode(b"wav-bytes").decode("ascii")],
                "request_id": "tts-test",
            }

    class Client:
        def __init__(self, timeout):
            self.timeout = timeout

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            return None

        async def post(self, url, headers, json):
            posted["url"] = url
            posted["headers"] = headers
            posted["json"] = json
            return Response()

    monkeypatch.setattr(speech.httpx, "AsyncClient", Client)

    result = asyncio.run(speech.text_to_speech("मैं ठीक छौं।", language_code="hi-IN"))

    assert posted["url"] == speech.SARVAM_TTS_URL
    assert posted["headers"]["api-subscription-key"] == "test-key"
    assert posted["json"]["text"] == "मैं ठीक छौं।"
    assert posted["json"]["language_code"] == "hi-IN"
    assert posted["json"]["model"] == "bulbul:v3"
    assert posted["json"]["output_audio_codec"] == "wav"
    assert result["audio_base64"] == base64.b64encode(b"wav-bytes").decode("ascii")
    assert result["mime_type"] == "audio/wav"
