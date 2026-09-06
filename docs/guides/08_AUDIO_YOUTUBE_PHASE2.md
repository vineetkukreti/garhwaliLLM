# Phase 2: Audio, YouTube, Songs, and Video

## Current speech demo

The repository currently includes a convenience speech demo in the local translator UI:

- microphone dictation through Sarvam speech-to-text
- output playback through Sarvam text-to-speech
- backend conversion of browser WebM/Opus audio to WAV before Sarvam upload

This is not native Garhwali ASR/TTS. Sarvam is called with Hindi (`hi-IN`) as a proxy for Garhwali because a Garhwali language code is not available in the current integration. Use this for demos and usability testing only; evaluate serious audio work separately as described below.

## 1. How audio helps the text model

Audio is useful only after it becomes reliable text. The reusable unit is:

```text
audio segment + Garhwali transcript + Hindi translation + speaker/dialect metadata
```

The Garhwali transcript can support ASR and monolingual adaptation. The transcript-Hindi pair supports the text translator. Keeping timecodes allows later subtitle and speech-translation products.

## 2. Rights gate before downloading

YouTube availability is not permission. The YouTube Terms restrict downloading or using content except where the service authorizes it or prior permission is obtained from YouTube and relevant rights holders.

Accept only:

- Your own recordings with documented speaker/performer consent.
- Videos under a valid CC BY setting whose uploader owns the relevant content.
- Videos for which the channel/rights holder gives written permission for extraction, transcription, translation, model training, derivative datasets, and the intended research/commercial use.

Attribution alone does not repair missing permission. “Educational” or “non-profit” use is not automatically lawful.

## 3. Source priority

Highest value:

1. Natural conversations with consent.
2. Interviews and oral histories.
3. Explanations, lectures, public-service information.
4. Storytelling and folk narratives with rights cleared.
5. News-like spoken content with permission.
6. Drama/dialogue.
7. Songs and music last.

Songs have background music, repetition, poetic syntax, altered pronunciation, and complex performer/composer/lyric rights. Keep them as a separately tagged domain.

## 4. Acquisition manifest

For every recording:

```json
{
  "asset_id": "audio-000001",
  "platform": "youtube",
  "url": "...",
  "video_id": "...",
  "channel_id": "...",
  "title": "...",
  "license": "written_permission",
  "permission_file": "permissions/channel-x.pdf",
  "downloaded_at": "...",
  "sha256": "...",
  "content_type": "interview",
  "commercial_allowed": false,
  "redistribution_allowed": false,
  "speaker_consent": "covered_by_rightsholder",
  "notes": ""
}
```

## 5. Processing pipeline

1. Extract approved audio in a lossless or high-quality format.
2. Convert a working copy to mono 16 kHz PCM WAV for ASR.
3. Apply voice activity detection.
4. Segment primarily at 5-20 seconds; retain start/end timecodes.
5. Detect music, overlap, noise, and multiple speakers.
6. Run candidate ASR using a multilingual system.
7. Have native speakers transcribe from audio, not merely correct blindly.
8. Add punctuation minimally and consistently.
9. Translate accepted transcript segments to Hindi.
10. Independently review transcript and translation.

Do not train text translation on low-confidence automatic transcripts before correction.

## 6. Segment schema

```json
{
  "segment_id": "audio-000001-00017",
  "asset_id": "audio-000001",
  "start_ms": 43120,
  "end_ms": 50780,
  "speaker_id": "spk-003",
  "dialect": "tehriyali",
  "transcript_raw": "...",
  "transcript_norm": "...",
  "hindi_translation": "...",
  "asr_model": "...",
  "asr_confidence": null,
  "transcript_status": "human_verified",
  "translation_status": "reviewed",
  "music": false,
  "overlap": false,
  "snr_bucket": "medium",
  "split_group": "audio-000001"
}
```

All segments from one video/conversation belong to one dataset split.

## 7. ASR bootstrap

Generic multilingual ASR may produce Hindi-biased transcripts. Use it only to accelerate annotation.

Suggested stages:

- 5-10 hours fully human-transcribed for evaluation and first adaptation.
- 25-50 hours verified for a useful initial ASR experiment.
- 100+ diverse hours for broader dialect/noise coverage.

Record speaker diversity, gender where voluntarily provided, age band, district/dialect, device, environment, and noise without exposing identity.

## 8. VAANI and institutional speech

VAANI reports large-scale district-level spontaneous speech across many languages and makes a subset of transcribed audio available. Before use, verify that the specific Uttarakhand district/language rows are Garhwali, inspect exact licensing, and keep any image-prompt metadata.

BHASHINI and Uttarakhand initiatives are actively collecting Garhwali/Kumaoni language data. Contact the institutions rather than assuming all collected material is immediately downloadable or redistributable.

## 9. Audio evaluation

Evaluate the stages separately:

- ASR: WER and CER, plus human review by dialect/noise.
- Text MT on gold transcripts: chrF++/BLEU/human adequacy.
- Pipeline MT on ASR transcripts: end-to-end human adequacy.
- Named entity/number preservation.
- Timecode/subtitle segmentation quality.

This separation tells you whether an error came from speech recognition or translation.

## 10. Practical phase-2 product

The first audio product should be:

```text
upload/record <= 30 seconds
-> Garhwali transcript shown for correction
-> Hindi translation
-> user can edit both with consent
```

Human-correctable intermediate text will improve trust and create better future data.
