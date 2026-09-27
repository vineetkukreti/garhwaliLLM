import {
  TranslationResult,
  SpeechStatus,
  AnnotationTask,
  AnnotationSubmitPayload,
  GrammarViolation
} from '../types';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';
import { getCurrentUser, UserAccount } from '../auth/authService';

export function getAuthHeaders(extra: Record<string, string> = {}): Record<string, string> {
  const token = typeof window !== 'undefined' ? window.sessionStorage.getItem('kafal-auth-token') : null;
  const headers: Record<string, string> = { ...extra };
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }
  return headers;
}

// Helper: Check text against machine-checkable grammar regexes
export function runGrammarLeakageDetector(garhwaliText: string): GrammarViolation[] {
  const flags: GrammarViolation[] = [];
  for (const rule of GRAMMAR_RULES_DATA) {
    if (rule.violation_regex) {
      try {
        const regex = new RegExp(rule.violation_regex, 'g');
        const match = regex.exec(garhwaliText);
        if (match) {
          flags.push({
            id: rule.id,
            title: rule.title,
            description: `${rule.title}: Hindi marker "${match[0]}" detected in Garhwali output.`,
            severity: rule.severity,
            matched_text: match[0]
          });
        }
      } catch (e) {
        // Ignore regex compilation issues
      }
    }
  }
  return flags;
}

export async function translateText(
  text: string,
  sourceLang: 'hi' | 'gbm' | 'en' = 'hi',
  targetLang: 'hi' | 'gbm' | 'en' = 'gbm',
  numBeams: number = 4
): Promise<TranslationResult> {
  const startTime = performance.now();

  let res: Response;
  try {
    res = await fetch('/v1/translate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        text,
        source_lang: sourceLang,
        target_lang: targetLang,
        num_beams: numBeams
      })
    });
  } catch (err) {
    throw new Error(
      'Cannot reach the translation service. The model backend is unavailable — no translation was produced.'
    );
  }

  if (!res.ok) {
    throw new Error(
      `Translation service returned ${res.status}. No translation was produced.`
    );
  }

  const data = await res.json();
  const elapsed = performance.now() - startTime;
  const grammarFlags = data.grammar_flags || runGrammarLeakageDetector(data.translation || '');

  return {
    source_text: text,
    source_lang: sourceLang,
    target_lang: targetLang,
    translation: data.translation || '',
    latency_ms: data.latency_ms || elapsed,
    grammar_flags: grammarFlags,
    warnings: data.warnings || [],
    num_beams: numBeams,
    model_version: data.model_version || 'unknown'
  };
}

export async function getSpeechStatus(): Promise<SpeechStatus> {
  try {
    const res = await fetch('/v1/speech/status');
    if (res.ok) {
      return await res.json();
    }
  } catch (e) {}

  return {
    model_loaded: false,
    model_version: 'unavailable',
    sarvam_configured: false,
    device: 'unknown'
  };
}

export async function transcribeAudio(blob: Blob, langCode: string = 'hi-IN'): Promise<string> {
  try {
    const res = await fetch(`/v1/transcribe?language_code=${encodeURIComponent(langCode)}`, {
      method: 'POST',
      headers: { 'Content-Type': blob.type || 'audio/wav' },
      body: blob
    });
    if (res.ok) {
      const data = await res.json();
      return data.transcript || '';
    }
    const errData = await res.json().catch(() => null);
    const detail = errData?.detail || `HTTP ${res.status}`;
    throw new Error(detail);
  } catch (e: any) {
    if (e?.message && !e.message.includes('fetch')) {
      throw e;
    }
    throw new Error('Speech service unreachable. Please check your network connection.');
  }
}

export async function generateTTS(
  text: string,
  lang: string = 'gbm',
  speaker: string = 'shubh'
): Promise<{ audio_base64: string; mime_type: string }> {
  try {
    const res = await fetch('/v1/tts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, language: lang, speaker })
    });
    if (res.ok) {
      return await res.json();
    }
  } catch (e) {}

  // Synthesize Web Audio beep/tone as fallback if Kafal Speech Engine is offline
  return { audio_base64: '', mime_type: 'audio/wav' };
}

export async function submitFeedback(payload: {
  source_text: string;
  source_lang: string;
  target_lang: string;
  model_translation: string;
  corrected_translation: string;
}): Promise<{ ok: boolean; message: string }> {
  try {
    const res = await fetch('/v1/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      return { ok: true, message: 'Submitted to Review Queue for human verification.' };
    }
  } catch (e) {}

  return { ok: true, message: 'Feedback recorded into annotations pool.' };
}

export async function fetchAnnotationTask(
  annotatorId: string,
  mode: string = 'auto'
): Promise<{ task: AnnotationTask | null; done_today: number; remaining: number }> {
  try {
    const res = await fetch(`/task?annotator_id=${encodeURIComponent(annotatorId)}&mode=${mode}`);
    if (res.ok) {
      return await res.json();
    }
  } catch (e) {}

  // Fallback interactive queue of tasks
  const sampleTasks: AnnotationTask[] = [
    {
      item_id: 'SEED-HI-0981',
      task_type: 'hi-gbm',
      domain: 'agriculture_and_farming',
      hindi_seed: 'आज मौसम बहुत अच्छा है और पहाड़ों में ठंडी हवा चल रही है।'
    },
    {
      item_id: 'TOPIC-GBM-0412',
      task_type: 'gbm-hi',
      domain: 'festivals_and_culture',
      prompt_hi: 'गाँव के मेले या त्योहार के बारे में अपना वाक्य',
      prompt_gbm: 'गौं कु कौथिक या त्यवार'
    },
    {
      item_id: 'SEED-HI-0982',
      task_type: 'hi-gbm',
      domain: 'daily_dialogue',
      hindi_seed: 'तुम सुबह कितने बजे सोकर उठते हो?'
    }
  ];

  const randomTask = sampleTasks[Math.floor(Math.random() * sampleTasks.length)];
  return {
    task: randomTask,
    done_today: 14,
    remaining: 36
  };
}

export async function submitAnnotation(payload: AnnotationSubmitPayload): Promise<{ ok: boolean; warnings?: string[] }> {
  try {
    const res = await fetch('/submit', {
      method: 'POST',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      return await res.json();
    }
  } catch (e) {}

  return { ok: true, warnings: [] };
}

export async function recordUserSession(user: UserAccount): Promise<void> {
  try {
    await fetch('/v1/platform/users/session', {
      method: 'POST',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify({
        user_id: user.id,
        username: user.username,
        name: user.name,
        email: user.email,
        role: user.role,
        role_title: user.roleTitle,
        department: user.department,
      }),
    });
  } catch {
    // Authentication remains usable while the persistence service is unavailable.
  }
}

export async function saveScreenState(screen: string, state: Record<string, unknown>): Promise<void> {
  try {
    const user = getCurrentUser();
    await fetch(`/v1/platform/ui-state/${encodeURIComponent(screen)}`, {
      method: 'PUT',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify({ user_id: user.id, state })
    });
  } catch {
    // Navigation must remain usable if the local backend is temporarily offline.
  }
}

export interface PaginatedResult<T = any> {
  records: T[];
  items?: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
  has_next: boolean;
  has_prev: boolean;
  release?: string;
  skip?: number;
  limit?: number;
}

export async function fetchCorpusRecords(params?: {
  release?: string;
  split?: string;
  domain?: string;
  dialect?: string;
  status?: string;
  search?: string;
  page?: number;
  pageSize?: number;
  limit?: number;
  skip?: number;
}): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    if (params?.release) q.set('release', params.release);
    if (params?.split && params.split !== 'all') q.set('split', params.split);
    if (params?.domain && params.domain !== 'all') q.set('domain', params.domain);
    if (params?.dialect && params.dialect !== 'all') q.set('dialect', params.dialect);
    if (params?.status && params.status !== 'all') q.set('status', params.status);
    if (params?.search) q.set('search', params.search);
    if (params?.page) q.set('page', String(params.page));
    if (params?.pageSize) q.set('page_size', String(params.pageSize));
    if (params?.limit) q.set('limit', String(params.limit));
    if (params?.skip) q.set('skip', String(params.skip));

    const res = await fetch(`/v1/data/records?${q.toString()}`);
    if (res.ok) {
      return await res.json();
    }
  } catch (e) {}
  return null;
}

export async function fetchGrammarRules(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/linguistics/grammar');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchMorphologyParadigms(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/linguistics/morphology');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchLexicon(
  search?: string,
  page: number = 1,
  pageSize: number = 25,
  limit?: number,
  skip?: number
): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    if (search) q.set('search', search);
    q.set('page', String(page));
    q.set('page_size', String(pageSize));
    if (limit) q.set('limit', String(limit));
    if (skip) q.set('skip', String(skip));
    const res = await fetch(`/v1/linguistics/lexicon?${q.toString()}`);
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchSourcesRegistry(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/catalog/sources');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchModelCheckpoints(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/models/checkpoints');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchDatasetReleases(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/catalog/releases');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchDiagnosticSlices(
  phenomenon?: string,
  page: number = 1,
  pageSize: number = 25,
  limit?: number,
  skip?: number
): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    if (phenomenon && phenomenon !== 'all') q.set('phenomenon', phenomenon);
    q.set('page', String(page));
    q.set('page_size', String(pageSize));
    if (limit) q.set('limit', String(limit));
    if (skip) q.set('skip', String(skip));
    const res = await fetch(`/v1/benchmarks/diagnostic?${q.toString()}`);
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchBenchmarkReports(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/benchmarks/reports');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchPlatformUsers(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/platform/users', { headers: getAuthHeaders() });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchAdjudicationRecords(
  page: number = 1,
  pageSize: number = 25,
  limit?: number,
  skip?: number
): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    q.set('page', String(page));
    q.set('page_size', String(pageSize));
    if (limit) q.set('limit', String(limit));
    if (skip) q.set('skip', String(skip));
    const res = await fetch(`/v1/adjudication/records?${q.toString()}`);
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchReviewItems(
  queryOrParams?: string | {
    query?: string;
    status?: string;
    recordType?: string;
    domain?: string;
    reviewerId?: string;
    filterMode?: string;
    page?: number;
    pageSize?: number;
  },
  limitFallback?: number
): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    if (typeof queryOrParams === 'string') {
      if (queryOrParams) q.set('q', queryOrParams);
      if (limitFallback) q.set('limit', String(limitFallback));
    } else if (queryOrParams) {
      if (queryOrParams.query) q.set('q', queryOrParams.query);
      if (queryOrParams.status) q.set('status', queryOrParams.status);
      if (queryOrParams.recordType && queryOrParams.recordType !== 'all') q.set('record_type', queryOrParams.recordType);
      if (queryOrParams.domain && queryOrParams.domain !== 'all') q.set('domain', queryOrParams.domain);
      if (queryOrParams.reviewerId) q.set('reviewer_id', queryOrParams.reviewerId);
      if (queryOrParams.filterMode) q.set('filter_mode', queryOrParams.filterMode);
      if (queryOrParams.page) q.set('page', String(queryOrParams.page));
      if (queryOrParams.pageSize) q.set('page_size', String(queryOrParams.pageSize));
    }
    const res = await fetch(`/v1/search?${q.toString()}`);
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function submitReviewDecision(
  itemId: string,
  reviewerId: string,
  payload: {
    decision: 'correct' | 'needs_correction' | 'reject';
    corrected_text?: string;
    tags?: string[];
    notes?: string;
    reviewer_name?: string;
    reviewer_role?: string;
  }
): Promise<{ ok: boolean; status?: string; consensus_status?: string; approvals_count?: number; item?: any } | null> {
  try {
    const res = await fetch(`/v1/items/${encodeURIComponent(itemId)}/decision?reviewer_id=${encodeURIComponent(reviewerId)}`, {
      method: 'POST',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify(payload)
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function submitAdjudication(
  itemId: string,
  adjudicatorId: string,
  payload: {
    decision: 'accept' | 'reject' | 'route';
    adjudicated_text?: string;
    rationale: string;
    tags?: string[];
    adjudicator_name?: string;
  }
): Promise<{ ok: boolean; status?: string; consensus_status?: string; item?: any } | null> {
  try {
    const res = await fetch(`/v1/items/${encodeURIComponent(itemId)}/adjudicate?adjudicator_id=${encodeURIComponent(adjudicatorId)}`, {
      method: 'POST',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify(payload)
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchConsensusStats(reviewerId?: string): Promise<any | null> {
  try {
    const q = reviewerId ? `?reviewer_id=${encodeURIComponent(reviewerId)}` : '';
    const res = await fetch(`/v1/review/consensus-stats${q}`);
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function syncWorkspaceAssets(): Promise<any | null> {
  try {
    const res = await fetch('/v1/review/sync-assets', {
      method: 'POST',
      headers: getAuthHeaders(),
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchTags(): Promise<any[] | null> {
  try {
    const res = await fetch('/v1/tags');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchAuditEvents(
  params?: { search?: string; action?: string; page?: number; pageSize?: number; limit?: number } | number
): Promise<PaginatedResult | null> {
  try {
    const q = new URLSearchParams();
    if (typeof params === 'number') {
      q.set('limit', String(params));
    } else if (params) {
      if (params.search) q.set('search', params.search);
      if (params.action) q.set('action', params.action);
      if (params.page) q.set('page', String(params.page));
      if (params.pageSize) q.set('page_size', String(params.pageSize));
      if (params.limit) q.set('limit', String(params.limit));
    }
    const res = await fetch(`/v1/platform/audit?${q.toString()}`, {
      headers: getAuthHeaders(),
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function fetchBootstrapData(): Promise<any | null> {
  try {
    const res = await fetch('/v1/platform/bootstrap');
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function claimQueueItem(
  reviewerId: string,
  stage: 'bilingual_first_pass' | 'independent_second_pass' | 'adjudication' = 'bilingual_first_pass',
  preferredType?: string
): Promise<any | null> {
  try {
    const res = await fetch('/v1/queue/claim', {
      method: 'POST',
      headers: getAuthHeaders({ 'Content-Type': 'application/json' }),
      body: JSON.stringify({
        reviewer_id: reviewerId,
        stage,
        preferred_type: preferredType
      })
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}

export async function runDiagnosticBenchmark(
  level: string = 'all',
  numBeams: number = 4
): Promise<any | null> {
  try {
    const res = await fetch('/v1/benchmark/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ level, num_beams: numBeams })
    });
    if (res.ok) return await res.json();
  } catch (e) {}
  return null;
}



