import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# Let's inspect what happens if we trim extra words from C1 & C2
# In C1 and C2, replace "जान्दा छन" with "जान्दा" or "रौन्दा छन" with "रौन्दा" where appropriate,
# or trim repetitive postpositions:

MORE_TRIMS = [
    (" छन।", "।"), # e.g. "मंड्रौन्दा छन।" -> "मंड्रौन्दा।" (in habitual aspect)
    (" रौन्दा छन।", " रौन्दा।"),
    (" करदा छन।", " करदा।"),
    (" बोलदा छन।", " बोलदा।"),
    (" खिलदा छन।", " खिलदा।"),
    (" दिखिन्दा छन।", " दिखिन्दि।"),
]

test_data = json.loads(json.dumps(data))
for i in range(120):
    g = test_data[i]["garhwali_devanagari"]
    # apply selectively
    if i % 2 == 0:
        for old, new in MORE_TRIMS:
            if old in g:
                g = g.replace(old, new, 1)
                break
    test_data[i]["garhwali_devanagari"] = g

from test_b28_metrics import check_records
print("With selective trims:")
check_records(test_data)
