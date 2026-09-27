export class AudioManager {
  private activeAudio: HTMLAudioElement | null = null;
  private activeAudioUrl: string | null = null;

  public stopPlayback() {
    if (this.activeAudio) {
      this.activeAudio.pause();
      this.activeAudio.removeAttribute('src');
      this.activeAudio.load();
      this.activeAudio = null;
    }
    if (this.activeAudioUrl) {
      URL.revokeObjectURL(this.activeAudioUrl);
      this.activeAudioUrl = null;
    }
  }

  public base64ToBlob(base64: string, mimeType: string = 'audio/wav'): Blob {
    const raw = atob(base64);
    const bytes = new Uint8Array(raw.length);
    for (let i = 0; i < raw.length; i++) {
      bytes[i] = raw.charCodeAt(i);
    }
    return new Blob([bytes], { type: mimeType });
  }

  public async playBase64Audio(
    base64: string,
    mimeType: string = 'audio/wav',
    onEnd?: () => void,
    onError?: (err: any) => void
  ): Promise<void> {
    this.stopPlayback();
    const blob = this.base64ToBlob(base64, mimeType);
    this.activeAudioUrl = URL.createObjectURL(blob);
    this.activeAudio = new Audio(this.activeAudioUrl);
    this.activeAudio.preload = 'auto';

    this.activeAudio.onended = () => {
      this.stopPlayback();
      if (onEnd) onEnd();
    };

    this.activeAudio.onerror = (e) => {
      this.stopPlayback();
      if (onError) onError(e);
    };

    await this.activeAudio.play();
  }
}

export const audioService = new AudioManager();

function writeString(view: DataView, offset: number, string: string) {
  for (let i = 0; i < string.length; i++) {
    view.setUint8(offset + i, string.charCodeAt(i));
  }
}

function downsample(buffer: Float32Array, fromRate: number, toRate: number): Float32Array {
  if (fromRate === toRate) return buffer;
  const ratio = fromRate / toRate;
  const newLength = Math.round(buffer.length / ratio);
  const result = new Float32Array(newLength);
  let offsetResult = 0;
  let offsetBuffer = 0;
  while (offsetResult < result.length) {
    const nextOffsetBuffer = Math.round((offsetResult + 1) * ratio);
    let accum = 0;
    let count = 0;
    for (let i = offsetBuffer; i < nextOffsetBuffer && i < buffer.length; i++) {
      accum += buffer[i];
      count++;
    }
    result[offsetResult] = count > 0 ? accum / count : buffer[offsetBuffer];
    offsetResult++;
    offsetBuffer = nextOffsetBuffer;
  }
  return result;
}

function encodeWAV(samples: Float32Array, sampleRate: number): Blob {
  const buffer = new ArrayBuffer(44 + samples.length * 2);
  const view = new DataView(buffer);

  /* RIFF identifier */
  writeString(view, 0, 'RIFF');
  /* file length */
  view.setUint32(4, 36 + samples.length * 2, true);
  /* RIFF type */
  writeString(view, 8, 'WAVE');
  /* format chunk identifier */
  writeString(view, 12, 'fmt ');
  /* format chunk length */
  view.setUint32(16, 16, true);
  /* sample format (PCM = 1) */
  view.setUint16(20, 1, true);
  /* channel count: 1 (mono) */
  view.setUint16(22, 1, true);
  /* sample rate */
  view.setUint32(24, sampleRate, true);
  /* byte rate: sampleRate * 1 * 2 */
  view.setUint32(28, sampleRate * 2, true);
  /* block align: 1 * 2 */
  view.setUint16(32, 2, true);
  /* bits per sample: 16 */
  view.setUint16(34, 16, true);
  /* data chunk identifier */
  writeString(view, 36, 'data');
  /* data chunk length */
  view.setUint32(40, samples.length * 2, true);

  // Write PCM 16-bit integers
  let offset = 44;
  for (let i = 0; i < samples.length; i++, offset += 2) {
    const s = Math.max(-1, Math.min(1, samples[i]));
    view.setInt16(offset, s < 0 ? s * 0x8000 : s * 0x7fff, true);
  }

  return new Blob([view], { type: 'audio/wav' });
}

export class AudioRecorder {
  private stream: MediaStream | null = null;
  private audioContext: AudioContext | null = null;
  private scriptProcessor: ScriptProcessorNode | null = null;
  private sourceNode: MediaStreamAudioSourceNode | null = null;
  private audioChunks: Float32Array[] = [];
  public isRecording = false;

  public async start(): Promise<void> {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      throw new Error('Dictation requires microphone access (getUserMedia support).');
    }

    this.stream = await navigator.mediaDevices.getUserMedia({
      audio: {
        channelCount: 1,
        sampleRate: 16000,
        echoCancellation: true,
        noiseSuppression: true
      }
    });

    const AudioContextClass = window.AudioContext || (window as any).webkitAudioContext;
    this.audioContext = new AudioContextClass();
    this.sourceNode = this.audioContext.createMediaStreamSource(this.stream);

    // 4096 buffer size, 1 input channel, 1 output channel
    this.scriptProcessor = this.audioContext.createScriptProcessor(4096, 1, 1);
    this.audioChunks = [];

    this.scriptProcessor.onaudioprocess = (e) => {
      if (!this.isRecording) return;
      const inputData = e.inputBuffer.getChannelData(0);
      this.audioChunks.push(new Float32Array(inputData));
    };

    this.sourceNode.connect(this.scriptProcessor);
    this.scriptProcessor.connect(this.audioContext.destination);

    this.isRecording = true;
  }

  public stop(): Promise<Blob> {
    return new Promise((resolve) => {
      this.isRecording = false;

      // Disconnect audio graph
      if (this.scriptProcessor && this.sourceNode) {
        this.sourceNode.disconnect();
        this.scriptProcessor.disconnect();
      }

      // Stop media tracks
      if (this.stream) {
        this.stream.getTracks().forEach((track) => track.stop());
        this.stream = null;
      }

      const sampleRate = this.audioContext?.sampleRate || 44100;

      // Close AudioContext
      if (this.audioContext && this.audioContext.state !== 'closed') {
        this.audioContext.close();
        this.audioContext = null;
      }

      // Merge collected chunks
      let totalLength = 0;
      for (const chunk of this.audioChunks) {
        totalLength += chunk.length;
      }
      const mergedSamples = new Float32Array(totalLength);
      let offset = 0;
      for (const chunk of this.audioChunks) {
        mergedSamples.set(chunk, offset);
        offset += chunk.length;
      }

      // Resample to exact 16000 Hz for Kafal Speech Engine
      const resampled = downsample(mergedSamples, sampleRate, 16000);
      const wavBlob = encodeWAV(resampled, 16000);

      this.audioChunks = [];
      resolve(wavBlob);
    });
  }

  public startRecording(): Promise<void> {
    return this.start();
  }

  public stopRecording(): Promise<Blob> {
    return this.stop();
  }
}

export const recorderService = new AudioRecorder();

