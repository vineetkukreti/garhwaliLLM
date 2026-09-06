import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# 1. Update 15 C3 sentences with rich unique vocabulary
c3_updates = {
    120: ("वैद्य कल चूर्ण देंगे।", "ब्वैद भोल चूर्ण देला।", "bvaid bhol chūrṇa delā.", "bwaid bhol chur-na de-la", "ब्वैद=वैद्य | भोल=कल | चूर्ण देला=चूर्ण देंगे", []),
    121: ("डॉक्टर कल मलहम लगाएंगे।", "डाक्टर भोल मलहम लगौला।", "ḍākṭar bhol malaham laghaulā.", "dak-tar bhol mal-ham la-ghau-la", "डाक्टर=डॉक्टर | भोल=कल | मलहम लगौला=मलहम लगाएंगे", []),
    123: ("नर्स कल पट्टी बदलेगी।", "नर्स भोल पट्टी बदललि।", "nars bhol paṭṭī badalali.", "nars bhol pat-ti bad-la-li", "नर्स=नर्स | भोल=कल | पट्टी बदललि=पट्टी बदलेगी", []),
    127: ("घाव अब जल्दी भरेगा।", "घाउ अब जल्दी भरलो।", "ghāu ab jaldī bharalo.", "gha-u ab jal-di bhar-lo", "घाउ=घाव | अब=अब | जल्दी भरलो=जल्दी भरेगा", []),
    128: ("रोगी को कल राहत मिली।", "बिमार तैं ब्याली राहत मिलि।", "bimār taiṃ byālī rāhat mili.", "bi-mar tain bya-li ra-hat mi-li", "बिमार तैं=रोगी को | ब्याली=कल | राहत मिलि=राहत मिली", []),
    129: ("बुखार अब उतर गया।", "तापु अब उतरी गे।", "tāpu ab utarī ge.", "ta-pu ab ut-ri ge", "तापु=बुखार | अब=अब | उतरी गे=उतर गया", []),
    130: ("खांसी कल कम हुई।", "खंसी ब्याली घटि गे।", "khaṃsī byālī ghaṭi ge.", "khan-si bya-li gha-ti ge", "खंसी=खांसी | ब्याली=कल | घटि गे=कम हुई", []),
    134: ("कमजोरी अब दूर हो गई।", "कमजुरी अब दूर ह्वे गे।", "kamajurī ab dūr hve ge.", "kam-ju-ri ab dur hwe ge", "कमजुरी=कमजोरी | अब=अब | दूर ह्वे गे=दूर हो गई", []),
    137: ("बहन कल अदरक वाली चाय पिएगी।", "भुली भोल अद्रक चाय पीलि।", "bhulī bhol adrak chāy pīli.", "bhu-li bhol ad-rak chay pi-li", "भुली=बहन | भोल=कल | अद्रक चाय पीलि=अदरक चाय पिएगी", []),
    140: ("भाई कल हल्का खाना खाएगा।", "भै भोल हलकु खाण खाला।", "bhai bhol halaku khāṇ khālā.", "bhai bhol hal-ku khan kha-la", "भै=भाई | भोल=कल | हलकु खाण खाला=हल्का खाना खाएगा", []),
    142: ("चाचा कल गर्म सिकाई करेंगे।", "काका भोल ताति सिकाई करला।", "kākā bhol tāti sikāī karalā.", "ka-ka bhol ta-ti si-ka-i kar-la", "काका=चाचा | भोल=कल | ताति सिकाई करला=गर्म सिकाई करेंगे", []),
    144: ("दादा जी कल पार्क में घूमेंगे।", "दादा जी भोल फिरला।", "dādā jī bhol phiralā.", "da-da ji bhol phir-la", "दादा जी=दादा जी | भोल=कल | फिरला=घूमेंगे", []),
    145: ("लड़का कल धूप सेकेगा।", "नौनु भोल घाम तापलो।", "naunu bhol ghām tāpalo.", "nau-nu bhol gham tap-lo", "नौनु=लड़का | भोल=कल | घाम तापलो=धूप सेकेगा", []),
    150: ("लड़की ने कल दवा पी।", "नौनी न ब्याली दवै पी।", "naunī na byālī davai pī.", "nau-ni na bya-li da-wai pi", "नौनी न=लड़की ने | ब्याली=कल | दवै पी=दवा पी", []),
    151: ("चाची कल खिचड़ी खाएंगी।", "काकी भोल खिचड़ी खलिन।", "kākī bhol khichaṛī khalin.", "ka-ki bhol khich-di kha-lin", "काकी=चाची | भोल=कल | खिचड़ी खलिन=खिचड़ी खाएंगी", []),
    152: ("दादी ने कल तुलसी का पानी पिया।", "दादी न ब्याली तुलसी नीर पी।", "dādī na byālī tulasī nīr pī.", "da-di na bya-li tul-si nir pi", "दादी न=दादी ने | ब्याली=कल | तुलसी नीर पी=तुलसी का पानी पिया", []),
    153: ("कमला कल भाप लेगी।", "कमला भोल भाप ल्हैलि।", "kamalā bhol bhāp lhaili.", "kam-la bhol bhap lhai-li", "कमला=कमला | भोल=कल | भाप ल्हैलि=भाप लेगी", [{"surface": "कमला", "type": "person", "copied_verbatim": True}]),
    154: ("सुनीता कल आराम करेगी।", "सुनीता भोल सुस्तालि।", "sunītā bhol sustāli.", "su-ni-ta bhol sus-ta-li", "सुनीता=सुनीता | भोल=कल | सुस्तालि=आराम करेगी", [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]),
}

for idx, (hi, gbm, rom, pron, gloss, ents) in c3_updates.items():
    row = data[idx]
    row["hindi_devanagari"] = hi
    row["garhwali_devanagari"] = gbm
    row["garhwali_roman"] = rom
    row["pronunciation"] = pron
    row["gloss"] = gloss
    row["entities"] = ents

# 2. Trim 20 tokens from C1/C2 endings
for i in range(120):
    g = data[i]["garhwali_devanagari"]
    if g.endswith("दा छन।"):
        data[i]["garhwali_devanagari"] = g[:-4] + "।."
        data[i]["garhwali_devanagari"] = data[i]["garhwali_devanagari"].replace("।.", "।")
    elif g.endswith("दि च।"):
        data[i]["garhwali_devanagari"] = g[:-3] + "।"

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

