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

export class AudioRecorder {
  private recorder: MediaRecorder | null = null;
  private chunks: Blob[] = [];
  public isRecording = false;

  public async start(): Promise<void> {
    if (!navigator.mediaDevices || !window.MediaRecorder) {
      throw new Error('Dictation requires MediaRecorder support.');
    }
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const mime = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4'].find((t) =>
      MediaRecorder.isTypeSupported(t)
    ) || '';

    this.recorder = new MediaRecorder(stream, mime ? { mimeType: mime } : undefined);
    this.chunks = [];

    this.recorder.ondataavailable = (e) => {
      if (e.data.size > 0) this.chunks.push(e.data);
    };

    this.recorder.start();
    this.isRecording = true;
  }

  public stop(): Promise<Blob> {
    return new Promise((resolve, reject) => {
      if (!this.recorder) {
        reject(new Error('Recorder not initialized'));
        return;
      }

      this.recorder.onstop = () => {
        const stream = this.recorder?.stream;
        if (stream) {
          stream.getTracks().forEach((track) => track.stop());
        }
        const blob = new Blob(this.chunks, {
          type: this.recorder?.mimeType || 'audio/webm'
        });
        this.isRecording = false;
        resolve(blob);
      };

      if (this.recorder.state !== 'inactive') {
        this.recorder.stop();
      }
    });
  }
}

export const recorderService = new AudioRecorder();
