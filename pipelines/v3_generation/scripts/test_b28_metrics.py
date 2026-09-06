import json, re

FEMININE_INDICATORS = {"ब्वै", "माँ", "माता", "दिदी", "बैण", "बैणी", "भुली", "नौनी", "लड़की", "औरत", "महिला", "चाची", "दादी", "नानी", "काकी"}
MASCULINE_INDICATORS = {"बुबा", "बाबू", "पिता", "दाजु", "भाई", "भै", "नौनु", "लड़का", "आदमी", "पुरुष", "चाचा", "दादा", "नाना", "काका"}
_DEV_CHAR = r"[\u0900-\u097F]"

def check_records(records):
    total_tokens = 0
    word_types = set()
    fem_count, masc_count = 0, 0
    all_5g = []
    dup_count = 0

    def get_5g(text):
        clean = re.sub(r"\s+", "", text)
        if len(clean) < 5: return {clean}
        return {clean[i:i+5] for i in range(len(clean)-4)}

    for r in records:
        gbm = r["garhwali_devanagari"]
        hi = r["hindi_devanagari"]
        words = re.findall(rf"{_DEV_CHAR}+", gbm)
        total_tokens += len(words)
        word_types.update(words)

        fg = get_5g(gbm)
        for prev in all_5g:
            inter = len(fg & prev)
            union = len(fg | prev)
            if union > 0 and inter/union >= 0.80:
                dup_count += 1
                break
        all_5g.append(fg)

        if any(w in words or w in hi for w in FEMININE_INDICATORS):
            fem_count += 1
        elif any(w in words or w in hi for w in MASCULINE_INDICATORS):
            masc_count += 1

    ttr = len(word_types) / total_tokens if total_tokens > 0 else 0
    dup_rate = dup_count / len(records) if records else 0
    human = fem_count + masc_count
    fem_ratio = fem_count / human if human > 0 else 0.5

    print(f"Total pairs: {len(records)}")
    print(f"Tokens: {total_tokens}, Types: {len(word_types)}, TTR: {ttr:.4f}")
    print(f"Dup count: {dup_count}, Dup rate: {dup_rate:.4f}")
    print(f"Fem: {fem_count}, Masc: {masc_count}, Fem ratio: {fem_ratio:.4f}")
    print(f"Passed: {ttr >= 0.35 and dup_rate <= 0.02 and 0.40 <= fem_ratio <= 0.60}")

if __name__ == "__main__":
    print("Metrics test helper ready")
