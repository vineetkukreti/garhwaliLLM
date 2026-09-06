#!/usr/bin/env python3
"""
build_benjwal_lexicon.py
Compiles the complete 24-page linguistic treasure trove from Dr. Ramakant Benjwal &
Dr. Beena Benjwal's 'गढ़वाली भाषा की शब्द-संपदा' (Srinagariya Garhwali Lexicon) into:
1. v4_preparation/linguistic_source_books/benjwal_srinagariya_lexicon.jsonl
2. v4_preparation/linguistic_source_books/benjwal_synthetic_parallel.jsonl
"""

import json
import os

OUTPUT_LEXICON = "/home/vineet/Desktop/Garhwali MT model/v4_preparation/linguistic_source_books/benjwal_srinagariya_lexicon.jsonl"
OUTPUT_PARALLEL = "/home/vineet/Desktop/Garhwali MT model/v4_preparation/linguistic_source_books/benjwal_synthetic_parallel.jsonl"

lexicon_entries = []
entry_counter = 1

def add_entry(category, sub_domain, garhwali, hindi, english="", notes=""):
    global entry_counter
    entry = {
        "id": f"benjwal_{entry_counter:04d}",
        "category": category,
        "sub_domain": sub_domain,
        "garhwali": garhwali.strip(),
        "hindi": hindi.strip(),
        "english": english.strip(),
        "notes": notes.strip(),
        "source": "Dr. Ramakant Benjwal & Dr. Beena Benjwal (गढ़वाली व्याकरण एवं शब्द संपदा)",
        "dialect": "Srinagariya Garhwali"
    }
    lexicon_entries.append(entry)
    entry_counter += 1

# ==========================================
# 1. समानता सूचक शब्द (SIMILES & COMPARATIVES - Page 430)
# ==========================================
similes = [
    ("प्यूंली-सी", "पीली जैसी", "yellowish like pyunli flower", "उपमान: प्यूंली फूल"),
    ("काठ-जसो", "लकड़ी जैसा कठोर", "hard as wood", "उपमान: काठ"),
    ("पाणी-जसो", "पानी जैसा पतला", "thin/watery as water", "उपमान: पाणी"),
    ("ह्युं-जसी", "बर्फ जैसी उजली/सफेद", "white as snow", "उपमान: ह्युं (बर्फ)"),
    ("लोळ-जसो", "खून जैसा लाल", "red as blood", "उपमान: लोळ (रक्त)"),
    ("कोयळा-जसो", "कोयले जैसा काला", "black as coal", "उपमान: कोयळा"),
    ("मर्च-जनी", "मिर्च जैसी तीखी/चरपरी", "spicy/sharp as chilli", "उपमान: मर्च"),
    ("मिरगा-जनो", "मृग/हिरण जैसा चंचल/तेज दौड़ने वाला", "swift/agile like a deer", "उपमान: मिरग"),
    ("स्याळ-जन", "सियार जैसा चालाक", "cunning as a jackal", "उपमान: स्याळ"),
    ("कुकुर-जसो", "कुत्ते जैसा लोभी/पीछे पड़ने वाला", "greedy like a dog", "उपमान: कुकुर"),
    ("बांदर-जसो", "बंदर जैसा चंचल/उछलकूद करने वाला", "restless as a monkey", "उपमान: बांदर"),
    ("मोत्यूं-सारिक्या", "मोती जैसे (सुंदर दाँत)", "pearly like pearls (teeth)", "उपमान: मोती"),
    ("तोते-चार", "तोते जैसी (सुंदर नुकीली नाक)", "pointed like a parrot's beak", "उपमान: तोता"),
    ("गदगदी-सी", "गुदगुदी/नरम-मुलायम", "soft and cushioned", "उपमान: गदगदी"),
    ("कंड्या-जसो", "काँटेदार", "thorny/prickly", "उपमान: कांडा"),
    ("चिफळपट्ट", "अत्यंत फिसलन भरा", "extremely slippery", "अतिशयोक्ति सूचक"),
    ("दगड़-जसो", "पत्थर जैसा कठोर/अडिग", "heavy/firm as a rock", "उपमान: दगड़ (पत्थर)"),
    ("चकोर-जसी", "चकोर पक्षी जैसी (आँखें)", "eyes like a chakor bird", "उपमान: चकोर"),
    ("गौं-जसी", "गाय जैसी भोली-भाली", "gentle/innocent as a cow", "उपमान: गौं"),
    ("भ्यंड-जनो", "भेड़ जैसा सीधा/भोला", "meek as a sheep", "उपमान: भ्यंड"),
    ("बाखरि-जनी", "बकरी जैसी डरपोक", "timid as a goat", "उपमान: बाखरि"),
    ("बाघ-जसो", "बाघ जैसा बलवान/भयानक", "fierce/powerful as a tiger", "उपमान: बाघ"),
    ("साट्यूं कुनको-जसो", "धान के ढेर जैसा पुष्ट/मजबूत", "robust as a paddy pile", "उपमान: साट्यू कुनको"),
    ("लाट-जसो", "खंभे जैसा सीधा/लंबा", "tall and upright like a pillar", "उपमान: लाट"),
    ("थुमक्यो-जसो", "घड़े जैसा भरा-पूरा/गोल-मटोल", "plump and full like a pitcher", "उपमान: थुमक्यो"),
    ("कटकटो-जसो", "बहुत सख्त/कठोर", "very hard/stiff", "स्पर्श उपमा"),
    ("गलगलो-जसो", "पिलपिला/गुदगुदा", "squishy/pulpy", "स्पर्श उपमा"),
    ("निवातो-जसो", "हल्का गुनगुना", "lukewarm", "तापमान उपमा"),
    ("मनततो-जसो", "हल्का गर्म पानी जैसा", "mildly warm", "तापमान उपमा"),
    ("चस्सो-जसो", "बर्फ जैसा अत्यधिक ठंडा", "ice-cold", "तापमान उपमा"),
    ("खळखळो-जसो", "चिकने पत्थर जैसा", "smooth as river stone", "स्पर्श उपमा"),
    ("तातो-जसो", "खौलता हुआ गर्म", "piping hot", "तापमान उपमा"),
    ("लुतलुतो-जसो", "नरम/मुलायम", "flabby/tender", "स्पर्श उपमा"),
    ("टंगटंगो-जसो", "सख्त जिसमें लचीलापन न हो", "stiff and inelastic", "स्पर्श उपमा"),
    ("फुरपट्ट-जसो", "दूध जैसा चिट्टा गोरा", "fair-skinned as snow", "वर्ण उपमा")
]
for g, h, e, n in similes:
    add_entry("simile_comparative", "similes", g, h, e, n)

# ==========================================
# 2. ध्वन्यर्थक शब्द (ONOMATOPOEIA & SOUNDS - Pages 431, 432, 433)
# ==========================================
sounds = [
    ("भड़ाट", "भयभीत पशुओं की चिल्लाहट", "crying of frightened animals", "ध्वनि: पशु"),
    ("ककड़ाट", "लगातार की जाने वाली व्यर्थ की बड़बड़ाहट", "incessant pointless grumbling", "ध्वनि: वाक्"),
    ("कणाट", "कराहने की आवाज", "groaning/moaning sound", "ध्वनि: शारीरिक वेदना"),
    ("कवारोळी", "बहुत सारे कौओं की एकसाथ कांव-कांव करने की आवाज़", "clamor/cawing of flock of crows", "ध्वनि: पक्षी"),
    ("किकलाट", "ज़ोर-ज़ोर से बोलने पर होने वाला शोर", "shouting/clamorous noise", "ध्वनि: वाक्"),
    ("किड़कताळ", "आकाश में बिजली कड़कने की आवाज़", "thunderclap sound in the sky", "ध्वनि: प्राकृतिक"),
    ("किबलाट", "शोर, कोलाहल, हल्ला", "uproar/hubbub", "ध्वनि: सामाजिक"),
    ("किराट", "शिशु के ज़ोर-ज़ोर से रोने की आवाज़", "shrill crying of an infant", "ध्वनि: शिशु रोदन"),
    ("किल्कताळ", "ज़ोर की चीख", "loud shriek/scream", "ध्वनि: वाक्"),
    ("खकड़ाट", "किसी वस्तु को घसीटने का शब्द", "dragging sound of an object", "ध्वनि: घर्षण"),
    ("खबड़ाट", "दरवाजे या बर्तनों के बजने की ध्वनि", "rattling of doors or utensils", "ध्वनि: धातु/काष्ठ"),
    ("खमणांट", "बर्तनों के टकराने की ध्वनि", "clattering sound of pots", "ध्वनि: बर्तन"),
    ("खलाट", "तेज़ी से चलने वाली साँस की आवाज", "rapid panting/gasping breath", "ध्वनि: श्वास"),
    ("खबताट", "आधा भरे बर्तन में द्रव के हिलने की ध्वनि", "sloshing of liquid in half-filled vessel", "ध्वनि: द्रव"),
    ("खिकचाट", "व्यर्थ की हँसी", "giggling/silly laughing", "ध्वनि: हास्य"),
    ("खिकतात", "उन्मुक्त हँसी", "hearty roaring laughter", "ध्वनि: हास्य"),
    ("खिबबच्याट", "पक्षियों का कलरव", "chirping/chattering of birds", "ध्वनि: पक्षी"),
    ("खिबबळाट", "पानी के खौलने की ध्वनि", "bubbling sound of boiling water", "ध्वनि: जल"),
    ("खुबसाट", "फुसफुसाहट", "whispering sound", "ध्वनि: वाक्"),
    ("गगड़ाट", "बादलों के गरजने की ध्वनि", "rumbling of clouds/thunder", "ध्वनि: प्राकृतिक"),
    ("गगदाट", "पेट में वायु के कारण उत्पन्न ध्वनि", "stomach rumbling sound", "ध्वनि: शारीरिक"),
    ("गगराट", "गले से निकलने वाली हल्की घर्र-घर्र की ध्वनि", "slight rattling/wheezing in throat", "ध्वनि: श्वास"),
    ("गबदाट", "बहुत से लोगों की एक-साथ बोलने की ध्वनि", "murmur/cacophony of many voices", "ध्वनि: जनसमूह"),
    ("गबळाट", "अस्पष्ट ध्वनि", "indistinct muffled sound", "ध्वनि: वाक्"),
    ("गमग्याट", "पानी के बहने की ध्वनि", "gurgling sound of rushing water", "ध्वनि: जल प्रवाह"),
    ("गिड़कताळ", "आकाश में बिजली चमकने के बाद होने वाली गड़गड़ाहट", "peal of thunder following lightning", "ध्वनि: प्राकृतिक"),
    ("गुंगनाट", "नाक से बोलने की आवाज़", "nasal twang/humming sound", "ध्वनि: वाक्"),
    ("गुगड़ाट", "हुक्के की गुड़गुड़ाहट", "gurgling sound of hookah", "ध्वनि: हुक्का"),
    ("गुमणाट", "भौंरों एवं मधुमक्खियों की आवाज़, धीमी और अस्पष्ट आवाज़", "humming/buzzing of bees", "ध्वनि: कीट"),
    ("घगसाट", "श्वास अवरोध के कारण गले में होने वाला अस्पष्ट शब्द", "muffled wheezing from choked throat", "ध्वनि: श्वास अवरोध"),
    ("घगराट", "गले से निकलने वाली स्पष्ट घर्र-घर्र की आवाज़", "distinct rattling/stridor sound in throat", "ध्वनि: श्वास"),
    ("घमणाट", "बैलों के गले में बँधी घंटियों का स्वर", "tinkling of bells around bullocks' necks", "ध्वनि: घंटी"),
    ("घुंग्याट", "मोटर या वायुयान की ध्वनि", "droning sound of engine/plane", "ध्वनि: यांत्रिक"),
    ("घुघराट", "गुर्राहट", "snarl/growl of carnivore", "ध्वनि: हिंसक पशु"),
    ("घुस्याट", "नाराजगी में की गई बड़बड़ाहट", "grumbling in anger", "ध्वनि: रोष"),
    ("चचड़ाट", "पेड़ या पेड़ की शाखा के टूटने से उत्पन्न ध्वनि", "cracking sound of a breaking tree branch", "ध्वनि: काष्ठ भंजन"),
    ("चचराट", "तेज़ी से तीखा बोलने की आवाज़", "sharp piercing voice", "ध्वनि: वाक्"),
    ("चटकताळ", "थप्पड़ अथवा बेंत के प्रहार से उत्पन्न ध्वनि", "sharp slap/cane lash sound", "ध्वनि: प्रहार"),
    ("चटाक", "कम समय में होने वाला थप्पड़ का शब्द", "quick crisp slap sound", "ध्वनि: प्रहार"),
    ("चिबड़ाट", "गर्म तेल में पानी की बूँदें पड़ने पर उत्पन्न ध्वनि", "sizzling of water drops in hot oil", "ध्वनि: पाक क्रिया"),
    ("चुंच्याट", "पक्षियों अथवा चूहों की ध्वनि", "squeaking of mice or small birds", "ध्वनि: मूषक/पक्षी"),
    ("च्वींच्चाट", "दरवाजे या चारपाई के हिलने पर उत्पन्न होने वाली ध्वनि", "creaking sound of door or cot", "ध्वनि: काष्ठ घर्षण"),
    ("छछड़ाट", "झरने का स्वर", "splattering roar of waterfall", "ध्वनि: जल"),
    ("छणमण", "गहनों के बजने की ध्वनि", "jingling of ornaments", "ध्वनि: आभूषण"),
    ("छबटाट", "पानी भरे बर्तन में पानी के छलकने के लिए प्रयुक्त शब्द", "splashing/sloshing of water", "ध्वनि: जल"),
    ("छमणाट", "चूड़ियों, सिक्कों या गहनों के बजने की ध्वनि", "clinking of bangles or coins", "ध्वनि: धातु/कांच"),
    ("छिंछ्याट", "ऊँचाई से पानी गिरने का स्वर", "swishing of falling water from height", "ध्वनि: जल प्रपात"),
    ("छिबड़ाट", "झाड़ी या सूखे पत्तों में चलने से उत्पन्न ध्वनि", "rustling sound in dry bushes/leaves", "ध्वनि: वन संचलन"),
    ("झमणाट", "पहने हुए गहनों की मिली-जुली ध्वनि", "harmonic rustle of worn jewelry", "ध्वनि: आभूषण"),
    ("ठकट्याट", "बर्तन खाली करने या पत्थर तोड़ने/कील ठोकने की ठक-ठक ध्वनि", "tapping/hammering sound on stone/metal", "ध्वनि: आघात"),
    ("ठकठकि", "खाँसी की आवाज़", "hacking cough sound", "ध्वनि: शारीरिक"),
    ("डिमड्याट", "कच्चे फर्श में की गई उछल-कूद से उत्पन्न ध्वनि", "thumping/trampling on mud floor", "ध्वनि: पदचाप"),
    ("डुकरताळ", "गुर्राहट, गर्जना", "deep roar/growling", "ध्वनि: गर्जना"),
    ("ततड़ाट", "कम ऊँचाई से थोड़ा पानी गिरने की आवाज़", "pattering of dripping water", "ध्वनि: जल बूँद"),
    ("तबड़ाट", "अनाज भूनते हुए तड़-तड़ की आवाज़", "popping/crackling sound of roasting grain", "ध्वनि: भुनना"),
    ("थचाक", "किसी भारी वस्तु के ज़मीन पर गिरने की ध्वनि", "heavy dull thud of falling object", "ध्वनि: पतन"),
    ("दमड़ाट", "ओलों, बारिश की बूँदों तथा पेड़ से फलों के गिरने की ध्वनि", "pelting sound of hail, rain, or falling fruit", "ध्वनि: वर्षा/ओले"),
    ("धड़ाक", "कपड़ा फटने की आवाज़", "tearing sound of cloth", "ध्वनि: वस्त्र विदारण"),
    ("धड़ाम", "वस्तु के गिरने की ध्वनि", "loud thud of collapse", "ध्वनि: पतन"),
    ("धाद/धै", "किसी को बुलाने के लिए ज़ोर से दी गई आवाज", "loud halloo/call across valleys", "ध्वनि: आह्वान"),
    ("धिधराट", "पशुओं द्वारा उछल-कूद से उत्पन्न ध्वनि", "scampering rumble of animals", "ध्वनि: पशु संचलन"),
    ("धौंतर्याट", "मनुष्यों द्वारा उछल-कूद से उत्पन्न ध्वनि", "stomping rumpus of jumping humans", "ध्वनि: मानव संचलन"),
    ("निकन्याट", "अनावश्यक रूप से हँसना", "unsolicited silly snickering", "ध्वनि: हास्य"),
    ("पटासुल्कि", "उंगलियों को मुँह में रखकर ज़ोर से सीटी बजाने की आवाज़", "whistling through fingers in mouth", "ध्वनि: सीटी"),
    ("पपड़ाट", "सूखी पत्तियों में चलने या कागज़ के हिलने से उत्पन्न ध्वनि", "crisp rustle of dry leaves or paper", "ध्वनि: पर्ण संचलन"),
    ("पिपड़ाट", "सूखी फलियों से दाना निकालते समय उत्पन्न होने वाली ध्वनि", "snapping sound of shelling dry pods", "ध्वनि: कृषि कार्य"),
    ("प्वांऽ", "बस के हॉर्न की आवाज़", "honking blare of bus horn", "ध्वनि: वाहन"),
    ("प्वींप्याट", "छोटे बच्चों के रोने की आवाज़", "whimpering/wailing of infants", "ध्वनि: शिशु रोदन"),
    ("फचाक", "आटे के थैले या पानी भरे गुब्बारे के ज़मीन पर गिरकर फटने की आवाज़", "squelch/splat of burst bag/balloon", "ध्वनि: विस्फोतन"),
    ("फफड़ाट", "पक्षी के पंख फड़फड़ाने की ध्वनि", "fluttering flapping of wings", "ध्वनि: पक्षी"),
    ("फफराट", "तेज़ हवा चलने पर कपड़ों से उत्पन्न ध्वनि", "flapping of clothes in high wind", "ध्वनि: वायु संचलन"),
    ("फुंकराफुंकरि", "गहरी नींद में सोये व्यक्ति के नाक से आने वाली खर्राटे की आवाज़", "snoring wheeze of deep sleeper", "ध्वनि: निद्रा"),
    ("बबड़ाट", "बड़बड़ाना", "muttering/babbling", "ध्वनि: वाक्"),
    ("भचाक", "धातु वाली वस्तु पर ज़ोर से किसी चीज़ के लगने की आवाज़", "loud metallic impact sound", "ध्वनि: धातु आघात"),
    ("भणाक", "दूर से कान में पड़ती ध्वनि", "distant hum reaching the ear", "ध्वनि: श्रवण"),
    ("भबड़ाट", "चूल्हे में जलती लकड़ियों से निकलने वाली भर्र-भर्र की आवाज़", "roaring blaze of firewood in hearth", "ध्वनि: अग्नि"),
    ("भिचोळाभिचोळि", "किसी दरवाज़े को ज़ोर-ज़ोर से धक्का देने की आवाज़", "rattling/battering against a door", "ध्वनि: कपाट आघात"),
    ("भिमणाट", "मक्खियों की भिनभिनाहट", "buzzing of swarm of flies", "ध्वनि: कीट"),
    ("लुल्याट", "ज़ोर-ज़ोर से रोने की आवाज़", "shrill prolonged weeping", "ध्वनि: क्रंदन"),
    ("ल्यराट", "बकरियों की मिमियाहट", "bleating of goats", "ध्वनि: पशु"),
    ("ससराट", "हवा की सरसराहट", "rustling sough of breeze", "ध्वनि: वायु"),
    ("सिंस्याट", "हवा की सरसराहट", "whistling draught of wind", "ध्वनि: वायु"),
    ("सिमणाट", "जुकाम के कारण नाक बंद होने पर साँस लेते समय नाक से उत्पन्न ध्वनि", "sniffling wheeze from congested nose", "ध्वनि: नासिका"),
    ("सुबड़ाट", "किसी तरल पदार्थ के बड़े-बड़े घूँट लेते हुए निकलने वाली सुड़-सुड़ की आवाज़", "slurping sound of drinking hot liquid", "ध्वनि: पान क्रिया"),
    ("हैंसारोळी", "समूह में हँसने का स्वर", "chorus of collective laughter", "ध्वनि: सामूहिक हास्य")
]
for g, h, e, n in sounds:
    add_entry("sound_onomatopoeia", "onomatopoeic_words", g, h, e, n)

# ==========================================
# 3. गंध बोधक शब्द (OLFACTORY LEXICON - Pages 433, 434)
# ==========================================
smells = [
    ("कचाण", "कच्चे या अधपके खाने से आने वाली गंध", "smell of raw or half-cooked food", "प्रत्यय: -ाण"),
    ("किकराण", "ऊनी वस्त्र जलने की गंध", "odor of singed woolen fabric", "प्रत्यय: -ाण"),
    ("किड़ाण", "बालों के जलने या बाघ से आने वाली गंध", "smell of burning hair or tiger musk", "प्रत्यय: -ाण"),
    ("कुकराण", "कुत्तों के शरीर से आने वाली दुर्गंध", "doggy wet-canine odor", "प्रत्यय: -ाण"),
    ("कुतराण", "सूती कपड़े जलने की गंध", "smell of burnt cotton cloth", "प्रत्यय: -ाण"),
    ("कुमराण", "ताजा घी बनाने की गंध", "aroma of freshly clarified butter/ghee", "प्रत्यय: -ाण"),
    ("कौंखाण", "अनाज से आने वाली गंध", "grain smell in granary", "प्रत्यय: -ाण"),
    ("खटाण", "छाँछ या दही से आने वाली खट्टेपन की गंध", "sour smell of whey or curd", "प्रत्यय: -ाण"),
    ("खिकराण", "मिर्च या कोई तीखी चीज़ जलने की गंध", "pungent acrid smell of burnt chilli", "प्रत्यय: -ाण"),
    ("खुड़कयाण", "छौंक की गंध", "sizzling tempering aroma", "प्रत्यय: -ाण"),
    ("खुमसाण", "पुराने अनाज से आने वाली गंध", "musty smell of aged grain", "प्रत्यय: -ाण"),
    ("खौंकाण", "सड़े या बहुत दिनों तक सीलन में रखे अनाज से आने वाली गंध", "damp mildewed grain smell", "प्रत्यय: -ाण"),
    ("गुवाण", "मल से आने वाली दुर्गंध", "fecal stench", "प्रत्यय: -ाण"),
    ("गौंताण", "गोमूत्र से आने वाली गंध", "smell of cow urine", "प्रत्यय: -ाण"),
    ("घियाण", "घी की गंध", "rich aroma of ghee", "प्रत्यय: -ाण"),
    ("चिलखाण", "कच्चे तेल की गंध", "strong pungent odor of raw mustard oil", "प्रत्यय: -ाण"),
    ("चुराण", "पेशाब की गंध", "urine smell", "प्रत्यय: -ाण"),
    ("चौंळाण", "चावलों के मांड/पानी से आने वाली गंध", "smell of rice starch water", "प्रत्यय: -ाण"),
    ("छौंकाण", "छौंक की गंध", "seasoning/tempering aroma", "प्रत्यय: -ाण"),
    ("जराण", "ज्वर के कारण शरीर से आने वाली गंध", "febrile body odor during fever", "प्रत्यय: -ाण"),
    ("टींकाण", "बदबू, तीव्र दुर्गंध", "foul stench", "प्रत्यय: -ाण"),
    ("तमळाण", "ताँबे के बर्तन में रखी वस्तु से आने वाली गंध", "metallic smell of copper utensil", "प्रत्यय: -ाण"),
    ("तेलांण", "किसी तली हुई चीज़ पर आने वाली कच्चे तेल की गंध", "smell of under-heated cooking oil on fry", "प्रत्यय: -ाण"),
    ("त्वमाण", "लौकी की प्रजाति 'त्वमड़ी' की गंध", "herbaceous smell of bitter bottle-gourd", "प्रत्यय: -ाण"),
    ("दुधाण", "दूध की गंध", "milky smell", "प्रत्यय: -ाण"),
    ("दौंदाण", "भिगाई हुई दाल को पीसकर बनाए गए अधपके साग पर आने वाली गंध", "raw smell of ground soaked lentils", "प्रत्यय: -ाण"),
    ("धुवांण", "धुएँ की गंध", "smoky smell", "प्रत्यय: -ाण"),
    ("पदाण", "अधोवायु की गंध", "odor of flatulence", "प्रत्यय: -ाण"),
    ("पितळाण", "पीतल के बर्तन में रखी खट्टी वस्तु से आने वाली गंध", "metallic tang of brass vessels", "प्रत्यय: -ाण"),
    ("पिपराण", "प्याज, मिर्च या सरसों के तेल आदि से आने वाली तीखी गंध", "sharp pungent fumes of onion/mustard", "प्रत्यय: -ाण"),
    ("फुक्याण", "जलने की गंध", "charred burnt smell", "प्रत्यय: -ाण"),
    ("बखराण", "बकरियों पर आने वाली गंध", "smell of goat flock", "प्रत्यय: -ाण"),
    ("ब्वखलाण/लुराण", "छोटे बच्चों के शरीर से आने वाली तेल आदि की गंध", "infant body oil fragrance", "प्रत्यय: -ाण"),
    ("भुज्याण", "किसी अनाज को भूनने पर आने वाली गंध", "nutty aroma of parched grain", "प्रत्यय: -ाण"),
    ("भुटाण", "छौंक की गंध", "crisp tempering smell", "प्रत्यय: -ाण"),
    ("भुभलाण", "खराब/बासी घी की गंध", "rancid ghee odor", "प्रत्यय: -ाण"),
    ("मछल्याण", "मछली की गंध", "fishy odor", "प्रत्यय: -ाण"),
    ("मटाण", "मिट्टी की सौंधी गंध", "petrichor / earthy scent", "प्रत्यय: -ाण"),
    ("मुंगाण", "मूंग दाल की गंध", "smell of green gram lentils", "प्रत्यय: -ाण"),
    ("मोळाण", "गोबर की गंध", "cowdung odor", "प्रत्यय: -ाण"),
    ("सड्याण", "सड़ी हुई वस्तु से आने वाली दुर्गंध", "putrid rot stench", "प्रत्यय: -ाण"),
    ("सिलपाण", "सीलन की गंध", "dampness/musty cellar odor", "प्रत्यय: -ाण"),
    ("हळदाण", "हल्दी की गंध", "turmeric aroma", "प्रत्यय: -ाण")
]
for g, h, e, n in smells:
    add_entry("olfactory", "smell_descriptors", g, h, e, n)

# ==========================================
# 4. स्पर्श बोधक शब्द (TACTILE LEXICON - Page 434)
# ==========================================
tactile = [
    ("कंड्या", "कंटीली वस्तु का स्पर्श", "thorny/prickly touch", "स्पर्श"),
    ("कटकटो", "सख्त/कड़ा", "hard/stiff", "स्पर्श"),
    ("खळखळो", "चिकना (नदी का पत्थर)", "water-worn smooth", "स्पर्श"),
    ("गलगलो", "ऐसी वस्तु जो उँगलियों से दबाने पर पिचक जाए", "squishy/pulpy to pinch", "स्पर्श"),
    ("गुवखली", "मांसल/गुद्देदार", "fleshy/succulent", "स्पर्श"),
    ("गदगदी", "मोटी एवं मुलायम", "thick and cushioned", "स्पर्श"),
    ("गळ्तो", "गुनगुना", "tepid/lukewarm", "स्पर्श"),
    ("गिंजगिंजो", "कीचड़युक्त, लिजलिजा", "slimy muddy texture", "स्पर्श"),
    ("चड़चड़ो", "अत्यंत गर्म (खौलता पानी)", "scalding hot", "स्पर्श"),
    ("चस्सो", "अत्यधिक ठंडा (बर्फ जैसा)", "ice-cold", "स्पर्श"),
    ("चिपचिपो", "चिपकने वाला तरल पदार्थ", "sticky/tacky", "स्पर्श"),
    ("चिफळो", "फिसलन वाला", "slippery", "स्पर्श"),
    ("चिफळपट्ट", "अत्यंत फिसलनयुक्त", "greased/extremely slick", "स्पर्श"),
    ("चिफल्वाणि", "लिजलिजा/फिसलने वाला", "slimy and slippery", "स्पर्श"),
    ("छसाक", "नुकीली वस्तु की हल्की चुभन", "prick of sharp object", "स्पर्श"),
    ("झमज्याट", "बिच्छू घास का स्पर्श/दंश", "nettle sting irritation", "स्पर्श"),
    ("टंगटंगो", "सख्त जिसमें लचीलापन न हो", "rigid/inflexible", "स्पर्श"),
    ("तातो", "गरम", "hot", "स्पर्श"),
    ("दरदरो", "मोटा, खुरदरा", "coarse/gritty", "स्पर्श"),
    ("पलपलो", "सूजे हुए भाग का नरम स्पर्श", "tender/puffy swelling touch", "स्पर्श"),
    ("बगडूया", "खुरदरे (काम करने से बने हाथ-पाँव)", "calloused/chapped rough skin", "स्पर्श"),
    ("मनततो", "हल्का गरम (पीने का पानी)", "pleasantly lukewarm", "स्पर्श"),
    ("मुलैम", "मुलायम/कोमल", "soft/velvety", "स्पर्श"),
    ("लसलसो", "महीन (मिट्टी, गुंथा हुआ आटा)", "finely malleable / glutinous", "स्पर्श"),
    ("लिचलिचो", "चिपचिपा/लसदार", "gummy/gooey", "स्पर्श")
]
for g, h, e, n in tactile:
    add_entry("tactile", "touch_descriptors", g, h, e, n)

# ==========================================
# 5. स्वाद बोधक शब्द (TASTE LEXICON - Page 435)
# ==========================================
taste = [
    ("अमलाण्याँ", "खट्टापन लिए हुए", "sourish/tart", "स्वाद: प्रत्यय -ाण्याँ"),
    ("कच्याण", "कच्चेपन का स्वाद", "raw unripe taste", "स्वाद"),
    ("कसैलो", "कसैला", "astringent", "स्वाद"),
    ("कड़ो", "कड़वा", "bitter", "स्वाद"),
    ("गळताण्याँ", "गला हुआ, अत्यधिक पका हुआ", "over-ripe softening taste", "स्वाद"),
    ("घळताण्याँ", "बहुत अधिक पका हुआ सड़ा फल", "mushy over-fermented taste", "स्वाद"),
    ("चिलखाण्याँ", "चरपरा/तीखा", "pungent pungent-sharp", "स्वाद"),
    ("छिटको", "कम मीठा, फीका", "mildly sweet, slightly bland", "स्वाद"),
    ("छांटो", "कम नमक वाला", "low salt / mildly seasoned", "स्वाद"),
    ("झांगरो", "झागयुक्त स्वाद", "foamy effervescent taste", "स्वाद"),
    ("टिपटिपो", "हल्का तीखा", "mildly zesty", "स्वाद"),
    ("तीखो", "तीखा", "sharp spicy", "स्वाद"),
    ("दौंदाण्याँ", "अधपका स्वाद", "half-cooked beany taste", "स्वाद"),
    ("धूंदलो", "फीका स्वाद", "insipid/flavorless", "स्वाद"),
    ("निस्वादो", "बेस्वाद", "tasteless", "स्वाद"),
    ("पक्यूँ", "पका हुआ, सुस्वादु", "ripe/properly cooked", "स्वाद"),
    ("पिपराण्याँ", "प्याज-राई जैसा चरपरा", "sharp mustard-like pungency", "स्वाद"),
    ("पीरू", "पीला और मीठा फल", "ripe golden yellow sweet", "स्वाद"),
    ("फुसफुसो", "बेस्वाद, सूखा", "fluffy dry tasteless", "स्वाद"),
    ("बकलो", "मोटा, भारी स्वाद", "doughy thick taste", "स्वाद"),
    ("बिस्यांदो", "बासी स्वाद", "stale leftover taste", "स्वाद"),
    ("मरचाण्याँ", "मिर्च जैसा तीखा", "peppery spicy hot", "स्वाद: प्रत्यय -ाण्याँ"),
    ("मिट्ठो", "मीठा", "sweet", "स्वाद"),
    ("मोळो", "बिना नमक का, अलौणा", "salt-free / unsalted", "स्वाद"),
    ("रसीलो", "रसदार, रसीला", "juicy/succulent", "स्वाद"),
    ("लोणकिटूट", "बहुत अधिक खारा, अत्यंत नमकीन", "extremely salty brine", "स्वाद"),
    ("ल्वण्यां", "नमकीन, नमकीन स्वाद", "salted / savory", "स्वाद"),
    ("सिटको", "बिना रस का, सूखा", "dried out juiceless", "स्वाद"),
    ("सिलो", "सीलन भरा स्वाद", "damp humid-spoiled taste", "स्वाद"),
    ("सुस्वादो", "स्वादिष्ट, रुचिकर", "delicious/palatable", "स्वाद"),
    ("हपुलो", "हल्का खट्टा-मीठा", "pleasantly tangy sweet-and-sour", "स्वाद")
]
for g, h, e, n in taste:
    add_entry("taste", "gustatory_descriptors", g, h, e, n)

# ==========================================
# 6. समूह वाचक शब्दावली (COLLECTIVE CLASSIFIERS - Pages 435, 436)
# ==========================================
classifiers = [
    ("नोट्वी गड्डी", "नोटों की गड्डी", "wad of currency notes", "वर्गीकारक: -्वी"),
    ("ठांकर्वी ग्वण्ड", "लाठियों का गट्ठा", "bundle of walking sticks", "वर्गीकारक: -्वी / ग्वण्ड"),
    ("बांदर्वी डाडर", "बंदरों का झुंड", "troupe of monkeys", "वर्गीकारक: -्वी / डाडर"),
    ("ग्वेर्वी पल्टण", "गायों-बैलों का झुंड", "herd of cattle", "वर्गीकारक: -्वी / पल्टण"),
    ("पोथल्वी घिमसाण", "चिड़ियों का बड़ा झुंड", "flock of chirping birds", "वर्गीकारक: -्वी / घिमसाण"),
    ("म्वारु भ्यण्डल", "मधुमक्खियों का छत्ता", "beehive swarm", "वर्गीकारक: भ्यण्डल"),
    ("साट्यू कुनको", "धान की फसल का ढेर", "heap of unhusked paddy", "वर्गीकारक: कुनको"),
    ("लाखड़्वी कठगळ", "लकड़ियों का ढेर/अलाव", "woodpile / firewood stack", "वर्गीकारक: -्वी / कठगळ"),
    ("कूट्यूं कुनको", "कुटे हुए अनाज का ढेर", "pile of pounded grain", "वर्गीकारक: कुनको"),
    ("घस्यार्वी धाणी", "घास काटने वाली महिलाओं का समूह", "party of grass-cutting women", "वर्गीकारक: -्वी / धाणी"),
    ("रुंण्वी डोळि", "बकरियों का झुंड", "flock of mountain goats", "वर्गीकारक: -्वी / डोळि"),
    ("ब्वारी-बेटी झुण्ड", "स्त्रियों-बेटियों का समूह", "group of village women and daughters", "समूहवाचक"),
    ("मिन्स्यों ग्वण्ड", "आदमियों का झुंड", "crowd of men", "समूहवाचक"),
    ("छांट्वी थपड़ी", "कटी हुई कंटीली झाड़ियों का ढेर", "pile of cleared thorn bushes", "वर्गीकारक: -्वी / थपड़ी"),
    ("फुलार्वी टोलकि", "फूलों की छोटी टोकरी", "basket of blossoms", "वर्गीकारक: -्वी / टोलकि"),
    ("घासे गडोळी", "घास की गठरी", "headload bundle of grass", "वर्गीकारक: गडोळी"),
    ("म्वार्वी घाण", "एक बार में पिसाई के लिए रखा अनाज", "batch of grain for mill-run", "वर्गीकारक: -्वी / घाण"),
    ("सळो कि घ्वाड़", "टिड्डियों का दल", "swarm of locusts", "वर्गीकारक: घ्वाड़"),
    ("बाळो कु थुपड़ो", "बालों का गुच्छा", "tuft/bunch of hair", "वर्गीकारक: थुपड़ो"),
    ("ढुंगू चट्टा", "पत्थरों का चट्टा", "masonry stack of dressed stones", "वर्गीकारक: चट्टा"),
    ("मोळे मरास", "गोबर का बड़ा ढेर", "manure heap of cow dung", "वर्गीकारक: मरास"),
    ("साग-भुज्जी लगुल्यो झिल्ल", "हरी शाक-सब्जी का बंधा गुच्छा", "bunch of green vegetables", "वर्गीकारक: झिल्ल"),
    ("बौणे लगुल्यो झिपल्याण", "घने जंगलों का सघन विस्तार", "dense canopy expanse of jungle", "वर्गीकारक: झिपल्याण"),
    ("न्यारो ठट्ट", "पशुओं का विशाल समूह", "great herd of livestock", "वर्गीकारक: ठट्ट"),
    ("साट्यों कि रास", "खलिहान में धान की फसल का ढेर", "harvested heap of paddy in threshing floor", "वर्गीकारक: रास"),
    ("पराळो खुम्म/परखुंडो", "पुआल/पैरा का बड़ा ढेर", "haystack / conical stack of straw", "वर्गीकारक: खुम्म"),
    ("भण्ड्वी चळंत", "बर्तनों का ढेर", "stack of metal vessels", "वर्गीकारक: -्वी / चळंत"),
    ("बाखर्वी रेड्", "बकरियों की लंबी कतार", "single file line of goats", "वर्गीकारक: -्वी / रेड्"),
    ("पुंगडू घडड़ो", "सीढ़ीदार खेतों की शृंखला", "terrace sequence of step-farms", "वर्गीकारक: घडड़ो"),
    ("गैण्वी गुरमळी", "जमीनी कीड़ों का झुंड", "cluster of soil grubs", "वर्गीकारक: -्वी / गुरमळी"),
    ("लस्यो कुरमुळो", "जूँओं का समूह", "clump of hair-lice", "वर्गीकारक: कुरमुळो"),
    ("माटे ढांग", "मिट्टी का विशाल टीला/ढांग", "high earthen bluff/mound", "वर्गीकारक: ढांग"),
    ("भाते मताळ", "पके हुए भात का बड़ा ढेर", "mountainous serving of cooked rice", "वर्गीकारक: मताळ"),
    ("कपड़ो बोदगु", "कपड़ों की गठरी", "bundle of laundry clothes", "वर्गीकारक: बोदगु"),
    ("केळो फिरकु", "केलों की घहर/गुच्छा", "hand/comb of bananas", "वर्गीकारक: फिरकु"),
    ("बीड्यो बण्डल", "बीड़ियों का बंडल", "pack of bidis", "वर्गीकारक: बण्डल"),
    ("धागो लच्छा", "धागे की लच्छी/अंटी", "skein/hank of thread", "वर्गीकारक: लच्छा"),
    ("किरमल्वी लूंग", "चींटियों की कतार", "column of marching ants", "वर्गीकारक: -्वी / लूंग"),
    ("कागजो रिम", "कागज़ों का रिम", "ream of paper", "वर्गीकारक: रिम"),
    ("पिसड््वी लकदड़", "पिसे हुए आटे का बड़ा ढेर", "heaped mass of freshly ground flour", "वर्गीकारक: -्वी / लकदड़"),
    ("जातरु जत्था", "तीर्थयात्रियों का जत्था", "contingent of pilgrims", "वर्गीकारक: जत्था"),
    ("छुलक्वी मुट्ट", "छिलकों/पतली लकड़ियों का गट्ठा", "faggot of kindling splinters", "वर्गीकारक: -्वी / मुट्ट")
]
for g, h, e, n in classifiers:
    add_entry("classifier", "collective_classifiers", g, h, e, n)

# ==========================================
# 7. संख्यावाची शब्द (NUMERALS - Pages 436, 437, 438)
# ==========================================
numerals = [
    ("अधेळ", "आधा भाग (फसल का आधा हिस्सा)", "half share in sharecropping", "संख्यावाची"),
    ("त्याढ़", "एक तिहाई", "one third", "संख्यावाची"),
    ("पैल्वाण", "पहली बार बच्चा देने वाला पशु", "primiparous animal", "पशु शब्दावली"),
    ("यकानि", "एक आने का सिक्का", "one anna coin", "सिक्का"),
    ("यकहडूया", "तवे में एक ही ओर पकाई गई रोटी", "bread cooked on one side only", "पाक शब्दावली"),
    ("इकसाँडाळ", "एक समान, एक जैसा", "uniform / identical", "विशेषण"),
    ("इखारो", "इकहरा, एक परत वाला", "single ply / monolayer", "संख्यावाची"),
    ("एकमुखी", "एक मुख वाला (रुद्राक्ष आदि)", "single-faced", "संख्यावाची"),
    ("यकहत्या", "ऐसी चीज़ जो एक ही व्यक्ति द्वारा संचालित हो", "single-handed tool", "संख्यावाची"),
    ("यखुट्टया", "एक पाँव वाला, लंगड़ा", "one-legged", "संख्यावाची"),
    ("इखरौण", "ओखल में धान एक बार कूटना", "pounding paddy once in mortar", "कृषि क्रिया"),
    ("यकुळा", "दिन में एक बार, आधा दिन", "once a day / half-day", "समय वाचक"),
    ("दुकुळा", "दोनों समय (सुबह और शाम)", "twice a day / morning and evening", "समय वाचक"),
    ("दुखंडो", "दो खंड वाला (मकान)", "two-storey / two-bay house", "स्थापत्य"),
    ("दुधर्या", "पूर्व पति का घर छोड़कर दूसरे पति के घर रहने वाली स्त्री", "woman taking a second husband", "सामाजिक शब्दावली"),
    ("दुफांग्याळो", "दो शाखाओं वाला (पेड़)", "bifurcated / two-branched", "संख्यावाची"),
    ("दुगड्डा", "दो नदियों/गाडों के मिलने वाला संगम स्थल", "confluence of two mountain rivulets", "भूगोल"),
    ("दुणगोड", "दूसरी बार की गुड़ाई", "second weeding of crops", "कृषि"),
    ("दुणयौण", "धान की बुवाई से पहले दूसरी बार खेत जोतना", "second ploughing before paddy sowing", "कृषि"),
    ("दुतरफु", "दोनों तरफ, दोनों ओर", "on both sides / bilaterally", "दिशा"),
    ("दुधड़ो", "दो भागों में बंटा हुआ", "split into two parts", "संख्यावाची"),
    ("दुनाळ्या", "दो नाल वाली (बंदूक)", "double-barrelled gun", "संख्यावाची"),
    ("दुबाटो", "दोराहा", "fork in the road / two-way junction", "मार्ग"),
    ("दुपाया", "दो पैरों वाला जीव", "biped", "जीव"),
    ("दुपाळ्या", "दो तरफ वाला", "double-sided", "संख्यावाची"),
    ("दुफाड़", "दो टुकड़ों में बंटा", "cleaved in two", "संख्यावाची"),
    ("दुबाळो", "नदी में वह स्थान जहां धारा दो भागों में बंटकर बीच में टापू बनाए", "river split around an islet", "भूगोल"),
    ("दुमाग", "दो मार्ग", "two paths", "मार्ग"),
    ("दुरंगी", "दो रंग की", "bicolor / double-colored", "संख्यावाची"),
    ("दुलख्या", "एक बार काटने के बाद दुबारा बढ़ी हुई घास", "second-growth grass after cutting", "कृषि"),
    ("दुसांद", "दो गाँवों की सीमा का मिलन स्थल", "boundary between two villages", "भूगोल"),
    ("दुहत्या", "दोनों हाथों से किया जाने वाला", "two-handed", "संख्यावाची"),
    ("दुसराण", "दूसरी बार बच्चा देने वाला पशु", "animal bearing young for second time", "पशु शब्दावली"),
    ("दोण", "दो डलोणे का एक मात्रक (द्रोण = 16 पाथा)", "traditional bushel measure (16 pathas)", "माप"),
    ("दूग्गा", "दो एक साथ जुड़े हुए", "pair joined together / twins", "संख्यावाची"),
    ("द्वारो", "दोहरा, दुगुना", "double / twofold", "संख्यावाची"),
    ("तिकोण्यां", "तीन कोने वाला, त्रिकोणीय", "triangular / three-cornered", "संख्यावाची"),
    ("तिपुरो", "तीन मंजिला मकान", "three-storeyed traditional house", "स्थापत्य"),
    ("तिमाण्याँ", "तीन सोने के मनकों वाला गले का आभूषण", "traditional necklace with three gold beads", "आभूषण"),
    ("तिमुंड्या", "तीन सिर वाला", "three-headed", "संख्यावाची"),
    ("तिरपुंड", "तीन आड़ी रेखाओं का तिलक", "tri-fold Shaivite forehead mark", "सांस्कृतिक"),
    ("तिरसूळ", "त्रिशूल", "trident", "सांस्कृतिक"),
    ("तिलडूया", "तीन लड़ियों वाला हार", "three-strand necklace", "आभूषण"),
    ("तिसराण", "तीसरी बार बच्चा देने वाला पशु", "animal calving for third time", "पशु शब्दावली"),
    ("त्यारु", "तिहरा, तीन तह वाला", "triple / threefold", "संख्यावाची"),
    ("चौदिसि", "चारों दिशाएँ", "four cardinal directions", "दिशा"),
    ("चौखंबा", "चार शिखरों वाला पर्वत", "four-peaked mountain massif", "भूगोल"),
    ("चौखुंट", "चारों किनारे/चारों कोने", "four edges / four corners", "संख्यावाची"),
    ("चौखुंटू", "चौकोर", "quadrilateral / square", "संख्यावाची"),
    ("चौथ", "चतुर्थी तिथि", "fourth lunar day", "तिथि"),
    ("चौथो", "हर चौथे दिन आने वाला मलेरिया बुखार", "quartan fever", "स्वास्थ्य"),
    ("चौपल", "जिसके चारों फलक आयताकार हों", "four-faceted block", "संख्यावाची"),
    ("चौपायो", "चार पैरों वाला पशु", "four-footed beast / quadruped", "पशु"),
    ("चौपुर्तु", "चार तह वाला, चौहरा", "four-layered", "संख्यावाची"),
    ("चौबाट्टा", "चौराहा", "crossroads / four-way intersection", "मार्ग"),
    ("चौमास", "वर्षा ऋतु के चार महीने", "four months of monsoon rains", "ऋतु"),
    ("चौमुख्या", "चार मुख वाला दीया आदि", "four-faced lamp", "सांस्कृतिक"),
    ("चौसिंग्या", "चार सींगों वाला मेढ़ा", "four-horned ram", "पशु"),
    ("चौसेरो", "चार सेर का पात्र (पाथो)", "four-seer volumetric measuring grain vessel", "माप"),
    ("चौहडूया", "चारों ओर से", "from all four quarters", "दिशा"),
    ("पंच", "पंचायत के पाँच सदस्य", "five village elders/panchas", "प्रशासन"),
    ("पंचगब", "पंचगव्य (दूध, दही, घी, गोमूत्र एवं शहद का मिश्रण)", "five sanctified cow products", "सांस्कृतिक"),
    ("पंचदेव", "पाँच देव (शिव, गणेश, विष्णु, सूर्य, दुर्गा)", "five primary Hindu deities", "धार्मिक"),
    ("पंचप्रयाग", "पाँच पवित्र संगम (विष्णु-, नंद-, कर्ण-, रुद्र-, देवप्रयाग)", "five sacred Himalayan river confluences", "भूगोल"),
    ("पंचकेदार", "पाँच केदार (केदारनाथ, तुंगनाथ, रुद्रनाथ, कल्पनाथ, मद्महेश्वर)", "five sacred Shiva shrines of Garhwal", "तीर्थ"),
    ("पंचबदरी", "पाँच बदरी (बदरीनाथ, आदिबदरी, योगध्यान-, भविष्य-, वृद्धबदरी)", "five Vishnu shrines of Badrinath", "तीर्थ"),
    ("पंचपथरी", "पाँच पत्थरों का पारंपरिक खेल", "traditional five-pebble game", "खेल"),
    ("पंचपात्र", "पूजा के पाँच पात्र", "five ceremonial vessels", "सांस्कृतिक"),
    ("पंचमि", "पंचमी तिथि", "fifth lunar tithi", "तिथि"),
    ("पंचकुंड", "पाँच पवित्र जल कुंड", "five sacred pools", "तीर्थ"),
    ("पंचगैं", "पाँच गाँवों का समूह/पट्टी", "cluster of five villages", "भूगोल"),
    ("पंचाळु", "प्रसूता स्त्री का प्रसव के बाद पाँचवाँ दिन का शुद्धिकरण", "fifth-day postpartum purification rite", "संस्कार"),
    ("पंचैत", "पंचायत", "village council", "प्रशासन"),
    ("छट", "नवजात शिशु के जन्म का छठे दिन का पूजन", "sixth day neonatal rite", "संस्कार"),
    ("सतनाजो", "सात अनाजों का पवित्र मिश्रण", "mixture of seven sacred food grains", "कृषि/संस्कार"),
    ("सत्वांसो", "वह बच्चा जो सातवें महीने में ही पैदा हो जाए", "child born in seventh gestational month", "शारीरिक"),
    ("सप्ताह", "सात दिन तक चलने वाला श्रीमद्भागवत अनुष्ठान", "seven-day Bhagavata Purana recitation", "धार्मिक"),
    ("सत्वाळा", "प्रसूता का सातवाँ दिन", "seventh postpartum day", "संस्कार"),
    ("अठ्वाड़", "आठ दिनों का अनुष्ठान जिसमें आठ बलियाँ दी जाती हैं", "eight-day tantric sacrificial ceremony", "धार्मिक"),
    ("अठ्वांसो", "समय से पूर्व आठवें मास में उत्पन्न होने वाला शिशु", "infant born in eighth month", "शारीरिक"),
    ("नवग्रह", "नौ आकाशीय ग्रह", "nine celestial planetary deities", "ज्योतिष"),
    ("नवरात्रा", "नौ पवित्र रात्रियाँ (देवी पूजन)", "nine nights of Navratri festival", "धार्मिक"),
    ("नौछमी", "नौ लीलाओं वाला", "nine-act ritual enactment", "सांस्कृतिक"),
    ("नौमी", "नवमी तिथि", "ninth lunar tithi", "तिथि"),
    ("नौलडूया", "नौ लड़ियों वाला आभूषण", "nine-string necklace", "आभूषण"),
    ("नौसेरु", "नौ शिराओं वाला", "nine-veined", "संख्यावाची"),
    ("नौलो", "नवजात शिशु के जन्म के नौवें दिन का संस्कार", "ninth-day infant ceremony", "संस्कार"),
    ("नौसूर्या", "नौ सुरों वाला वाद्य", "nine-tuned melodic instrument", "संगीत"),
    ("इकास/यकास", "एकादशी व्रत तिथि", "eleventh lunar fasting day", "तिथि"),
    ("यकासु", "मृतक के ग्यारहवें दिन का श्राद्ध संस्कार", "eleventh-day funeral obsequies", "संस्कार"),
    ("बारमस्या", "बारह महीनों फलने-फूलने वाले फल", "evergreen all-year fruiting tree", "पादप"),
    ("बारामासा", "वर्ष के बारह महीनों का पारंपरिक विरह गीत", "traditional twelve-month cycle song of separation", "लोक साहित्य"),
    ("तिरिसु", "मृतक का तीसवें दिन किया जाने वाला मासिक श्राद्ध", "thirtieth-day memorial rite", "संस्कार"),
    ("बावनी", "संवत् 1852 (1795 ई.) का भीषण ऐतिहासिक दुर्भिक्ष", "the Great Famine of Samvat 1852 in Garhwal", "इतिहास"),
    ("चौरासि", "चौरासी योनियों के कष्ट, चारों ओर से विपत्ति आना", "eighty-four afflictions / cyclic bondage", "सांस्कृतिक")
]
for g, h, e, n in numerals:
    add_entry("numeral_measure", "numerals_and_calendar_rites", g, h, e, n)

# ==========================================
# 8. लोक मात्रक एवं पुराने माप (FOLK MEASURES - Page 438 / 449)
# ==========================================
units = [
    ("अंग्वाळ्ठो", "हाथों को गोलाई में मोड़कर बनी जगह में समाने लायक घास/लकड़ी की मात्रा", "quantity embraced within encircled arms", "लोक मात्रक"),
    ("अंज्वाळ", "मिली हुई दोनों हथेलियों में समाने वाली वस्तु की मात्रा (अंजलि)", "both cupped hands full", "लोक मात्रक"),
    ("अधेळ", "खेत बटाई पर देने पर मिलने वाला आधा भाग", "half crop share", "भूमि मात्रक"),
    ("घट्टूड़", "पनचक्की (घराट) की पनधारा चलाने लायक जल की न्यूनतम मात्रा", "water volume required to turn a watermill wheel", "जल मात्रक"),
    ("घट्ट्वाळ", "पनचक्की में एक बार में पीसने के लिए रखी गई अनाज की मात्रा", "hopper-load of grain for watermill", "अनाज मात्रक"),
    ("घाण", "ओखल में एक बार में कूटे या घराट में पीसे जाने लायक अनाज", "one single milling/pounding batch", "अनाज मात्रक"),
    ("चुटकी", "दो उंगलियों के बीच समा सकने वाली चुटकी भर मात्रा", "pinch between thumb and forefinger", "लोक मात्रक"),
    ("जड़खो", "दोनों बाँहों को फैलाकर समेटी गई वस्तु की मात्रा", "armspan gathering of sheaves", "लोक मात्रक"),
    ("थुमक्यो", "बर्तन का तीन चौथाई भाग", "three-fourths capacity of a vessel", "आयतन मात्रक"),
    ("दबाळ", "एक हथेली में दबाकर रखी जाने वाली मात्रा", "single palm press measure", "लोक मात्रक"),
    ("न्याणी", "बाँहों में समा सकने लायक कटी हुई धान की पूली", "armful sheaf of harvested paddy", "कृषि मात्रक"),
    ("पौळि", "द्रव पदार्थ नापने का पारंपरिक मात्रक", "traditional liquid pour measure", "द्रव मात्रक"),
    ("बात", "बैलों की एक जोड़ी द्वारा एक दिन में जोती जाने वाली जमीन", "land ploughed by a pair of oxen in one single day", "भूमि मात्रक"),
    ("मुंड्यथ", "हाथ की मुट्ठी बंद करके कोहनी से मुट्ठी तक की लंबाई", "length from elbow to clenched fist", "दैर्घ्य मात्रक"),
    ("हात", "कोहनी से मध्यमा उंगली के सिरे तक की दूरी (हाथ/क्यूबिट)", "cubit length from elbow to middle fingertip", "दैर्घ्य मात्रक"),
    ("वीलु", "हाथ की चक्की (जंदरी) में एक बार में डाला जाने वाला मुट्ठी भर अनाज", "handful fed into domestic quern eye", "अनाज मात्रक"),
    ("तामी", "अनाज का पारंपरिक माप (लगभग एक पाव = 250 ग्राम)", "traditional weight measure of approx 250g", "पुराने माप: अनाज"),
    ("माणा", "दो तामी के बराबर अनाज का माप (लगभग आधा सेर/500 ग्राम)", "two taamis or half a seer (~500g)", "पुराने माप: अनाज"),
    ("पाथा", "चार माणे का पारंपरिक काठ/ताँबे का अनाज माप (लगभग 2 किलो)", "standard Himalayan four-maana wooden vessel (~2kg)", "पुराने माप: अनाज"),
    ("दोण", "सोलह पाथे के बराबर अनाज की मात्रा (लगभग 32 किलोग्राम)", "sixteen pathas (~32kg dry capacity)", "पुराने माप: अनाज"),
    ("खार", "बीस दोण के बराबर विशाल अनाज का माप (लगभग 640 किलोग्राम)", "twenty doans grain measure (~640kg)", "पुराने माप: अनाज"),
    ("मुट्ठी", "सोलह मुट्ठी = एक नाळी भूमि", "fistful seed-sowing land unit (1/16th of a Nali)", "पुराने माप: भूमि"),
    ("नाळी", "पहाड़ में भूमि नापने की मानक इकाई (240 वर्ग गज = 2160 वर्ग फीट)", "traditional Himalayan Nali land area unit (~2160 sq ft)", "पुराने माप: भूमि"),
    ("बिस्वा", "गढ़वाल में 405 वर्ग फीट भूमि", "Garhwali Biswa measure (405 sq ft)", "पुराने माप: भूमि"),
    ("बीघा", "बीस बिस्वा अथवा ढाई नाळी भूमि (8100 वर्ग फीट)", "Himalayan Bigha (8100 sq ft = 2.5 Nalis)", "पुराने माप: भूमि")
]
for g, h, e, n in units:
    add_entry("numeral_measure", "traditional_folk_measures", g, h, e, n)

# ==========================================
# 9. बचपन के खेल-खिलौने (CHILDHOOD GAMES - Page 439)
# ==========================================
games = [
    ("अंटि", "बच्चों के खेलने की काँच की गोलियाँ (कंचे)", "glass marbles game", "लोक खेल"),
    ("अट्ठा/पिठ्ठू", "आठ पत्थरों का ढेर बनाकर गेंद से गिराने और दौड़ाने का खेल (सतोलिया)", "seven/eight stones game with rubber ball", "लोक खेल"),
    ("पंचपथरी", "पाँच चिकने पत्थरों को उछालकर हाथों से लपकने का खेल", "five-pebbles toss and catch game", "लोक खेल"),
    ("कूड़िभांडि/चुलिभांडि", "मिट्टी, पत्थर व लकड़ी से नन्हे घर व चूल्हे बनाकर गृहस्थी का खेल", "playing miniature houses with stones and twigs", "लोक खेल"),
    ("कौं-कौं", "लकड़ी की टेक पर तख्ता रखकर दोनों ओर बच्चों के झूलने का खेल (सी-सॉ)", "traditional wooden seesaw across log pivot", "लोक खेल"),
    ("खुणखुणि", "हिलाने से बजने वाला बच्चों का पारंपरिक काठ का बाजा (झुनझुना)", "traditional wooden rattle toy", "खिलौना"),
    ("गारा/बट्टी", "बच्चों द्वारा खेलने के लिए बनाए गए पत्थर के छोटे टुकड़े", "smooth stone play-counters", "खेल सामग्री"),
    ("गिल्ली-डंडा", "काठ की गिल्ली और डंडे का पारंपरिक खेल", "tip-cat and stick game (gilli danda)", "लोक खेल"),
    ("गुत्थि", "ज़मीन में छोटा गड्ढा खोदकर दूर से सिक्के या बट्टी डालने का खेल", "coin/token pitching into ground hollow", "लोक खेल"),
    ("घुरणि", "लकड़ी की गोल चकती में दो छेद कर धागा पिरोकर घुमाए जाने वाला खिलौना", "spinning button/wooden disc on twisted string", "खिलौना"),
    ("चू-चक्की", "एक लकड़ी के ऊपर दूसरी लकड़ी रखकर बनाई गई बच्चों की गोल चरखी", "wooden roundabout pinwheel", "खिलौना"),
    ("पिच्चड़", "कागज़ के छोटे टुकड़ों से खेला जाने वाला खेल", "folded paper-flick game", "लोक खेल"),
    ("फिंफरी", "पीपल या बांज के ताजे हरे पत्तों को होंठों पर दबाकर बजाई जाने वाली तीखी सीटी", "sharp leaf-whistle blown between lips", "खिलौना"),
    ("फोबती", "बच्चों द्वारा एक-दूसरे के हाथ पीछे पकड़कर गोलाई में चक्कर काटने का खेल", "backward hand-linked spinning carousel game", "लोक खेल"),
    ("रड़ाघुस्स", "चिकने ढलवां चट्टानी पत्थर पर बैठकर नीचे फिसलने का खेल (प्राकृतिक स्लाइड)", "sliding down smooth polished bedrock slopes", "लोक खेल"),
    ("रिंगापत्ति", "एक-दूसरे के हाथ मजबूती से पकड़कर तीव्र गति से गोल-गोल घूमने का खेल", "ring-a-ring o' roses fast whirligig game", "लोक खेल"),
    ("लुकाछिपि", "छिपा-छिपी / आँख-मिचौनी का खेल", "hide and seek", "लोक खेल"),
    ("सागर/ऐच्चि-दुच्चि", "ज़मीन पर छह आयताकार खाने बनाकर एक पाँव से पत्थर उछालने का खेल (स्टापू)", "hopscotch with flat stone counter", "लोक खेल")
]
for g, h, e, n in games:
    add_entry("childhood_games", "traditional_games_and_toys", g, h, e, n)

# ==========================================
# 10. अनुभूति बोधक शब्द (AFFECTIVE STATES - Pages 444, 445)
# ==========================================
emotions = [
    ("अमोखो", "विस्मय, अचरज, अनपेक्षित आश्चर्य", "wonder / unexpected astonishment", "मनोभाव"),
    ("उकटाट", "भीतर से होने वाली बेचैनी व व्याकुलता", "inner restlessness / anxiety", "मनोभाव"),
    ("उचाट", "उदासी, मन न लगना, अनमनापन", "ennui / despondency / disinterest", "मनोभाव"),
    ("कळकळी", "अत्यधिक भूख या प्यास से पेट में होने वाली तड़प", "acute pangs of extreme hunger or thirst", "शारीरिक वेदना"),
    ("खुद", "अपने घर, मातृभूमि अथवा प्रियजनों की विरह-जनित तीव्र याद", "homesickness / deep nostalgic yearning for homeland", "सांस्कृतिक संवेग"),
    ("खुरखुरि", "मन में संशय या ईर्ष्या के कारण निरंतर होने वाली खलबली", "nagging inner jealousy or suspicion", "मनोभाव"),
    ("खोप", "मन में बैठा हुआ पुराना गहरा डर या सदमा", "deep-seated lingering terror / trauma", "मनोभाव"),
    ("घबळाट", "अचानक उत्पन्न घबराहट", "sudden panic / nervousness", "मनोभाव"),
    ("घांटु", "गले में रुँधने का भाव या अत्यधिक घुटन", "choking lump in the throat from emotion", "संवेग"),
    ("घुतघुति", "अज्ञात भय या प्रतीक्षा से दिल की तेज़ धड़कन", "palpitation / racing heart from apprehension", "संवेग"),
    ("घुमताळ", "चक्कर आना, सिर घूमना", "vertigo / spinning head", "शारीरिक"),
    ("चचड़ाट", "घाव या जले पर होने वाली जलन की तीव्र चुभन", "stinging smarting ache of burn/wound", "वेदना"),
    ("चणचणी", "अधीरता, किसी काम को तुरंत करने की छटपटाहट", "fidgety impatience / restless urgency", "मनोभाव"),
    ("चमराट/चिरी", "शरीर में अचानक भय या ठंड से रोंगटे खड़े होने वाली सिहरन", "shiver / spine-tingling thrill", "संवेग"),
    ("चमळाट", "तेज धूप या रोशनी से आँखें चौंधियाने की अनुभूति", "dazzle / glare blinding sensation", "संवेदी"),
    ("चळकण", "शरीर के किसी अंग में टीस मारता हुआ दर्द", "throbbing pulsing ache in a limb", "शारीरिक वेदना"),
    ("चांट", "किसी प्रिय वस्तु या आदत की तीव्र तलब", "intense craving or habitual hankering", "मनोभाव"),
    ("चिरड़", "मन में जमी हुई नाराजगी या खीझ", "lingering resentment / pique", "मनोभाव"),
    ("छपछपी", "भोजन या तृष्णा शांत होने पर मन की पूर्ण तृप्ति", "deep contented satiety after a full meal", "मनोभाव"),
    ("जळत", "छाती या पेट में होने वाली ईर्ष्या या एसिडिटी की जलन", "burning heartburn or consumed by envy", "संवेग"),
    ("झणझणि", "घिनौनी वस्तु देखकर त्वचा पर होने वाली घृणाजनित सरसराहट", "crawling repulsive skin shudder", "संवेग"),
    ("झमज्याट", "बिच्छू घास (कंडाली) लगने से त्वचा पर होने वाली तीव्र दाहयुक्त जलन", "burning tingling rash from stinging nettle", "शारीरिक संवेदी"),
    ("झसाक", "अंग में अचानक मोच या नस खिंचने पर होने वाली तीखी चुभन-सी टीस", "sharp twinge from sprain or sudden pulled muscle", "शारीरिक वेदना"),
    ("झिंगराट/झिंगरि", "अत्यधिक घृणा व नफ़रत का भाव", "intense revulsion / disgust", "मनोभाव"),
    ("झुर्याट", "इच्छा के विपरीत थोपे गए काम को लेकर मन में उठने वाली चिंता व संकोच", "mental vexation at reluctant unwanted chores", "मनोभाव"),
    ("झूरण", "अंदर ही अंदर घुटकर दुखी महसूस करना", "quiet grieving / brooding sorrow", "संवेग"),
    ("टणक", "उत्तेजना, जोश का आवेग", "excitement / sudden spurt of zeal", "मनोभाव"),
    ("टउणि", "हाथ-पाँव में कड़ाके की पाला ठंड से होने वाली अकड़न भरी पीड़ा", "frostnip ache in extremities from severe mountain freeze", "शारीरिक संवेदी"),
    ("टिटक/टिटखि", "अनाथ या दीन-हीन व्यक्ति को देखकर मन में उमड़ने वाली करुणामयी दया", "tender melting pity upon seeing helpless distress", "संवेग"),
    ("तीस", "अत्यधिक प्यास", "unquenched dry thirst", "शारीरिक"),
    ("दश्न", "भविष्य की गहरी चिंता या फिक्र", "deep gnawing worry about future", "मनोभाव"),
    ("दौंकार", "ईर्ष्या से उत्पन्न क्रोध व द्वेष", "spiteful malice born of jealousy", "मनोभाव"),
    ("धुकधुकि", "हृदय में निरंतर बनी रहने वाली अनहोनी की आशंका", "perpetual dread of impending misfortune", "मनोभाव"),
    ("धगद्याट", "अचानक किसी समाचार से मन में उत्पन्न होने वाली भारी चिंता या भय", "consternation / shock from alarming news", "मनोभाव"),
    ("निसेद्द", "बंद कमरे या धुएँ में दम घुटने की स्थिति", "suffocation / feeling stifled in tight smoke", "शारीरिक संवेदी"),
    ("पराज", "पैर के तलवों में होने वाली हल्की सरसराहट (लोकमान्यता: कोई अपना याद कर रहा है)", "tingling sole itch (folklore: distant kin is thinking of you)", "लोक विश्वास"),
    ("पुळ्याट", "अत्यधिक हर्ष, प्रसन्नता व पुलक का आल्हाद", "exuberant delight / joyful ecstasy", "संवेग"),
    ("फिफड़ाट", "दूसरे व्यक्ति के असह्य कष्ट को देखकर अपने हृदय में होने वाली तड़प", "empathetic agony at another's pain", "संवेग"),
    ("बगछट", "उत्सव या मेले में होने वाला अत्यधिक उल्लास", "revelry / boisterous festive euphoria", "मनोभाव"),
    ("बबराट", "असह्य शारीरिक या मानसिक पीड़ा से बिलबिलाना", "wailing anguish / moaning agony", "वेदना"),
    ("बाडुळी", "अचानक आने वाली हिचकी (लोकमान्यता: प्रियजन की याद)", "hiccup fit (folk belief: loved one is recalling you)", "लोक विश्वास"),
    ("बिकळ्वाण", "एक ही चीज़ बार-बार खाकर या देखकर मन ऊब जाना", "nausea / utter surfeit from over-consumption", "संवेदी"),
    ("भणमणि", "किसी मनपसंद खाद्य वस्तु को पाने की अधीर लालसा", "impatient craving for favorite delicacy", "मनोभाव"),
    ("भिरंगि", "छोटी-सी बात पर अचानक भड़क उठने वाला क्षणिक क्रोध", "sudden hot flare-up of quick temper", "मनोभाव"),
    ("ममराट/मिमराट", "मूल्यवान वस्तु खोने या क्षति होने पर मन में होने वाली बेचैन तड़प", "fretful angst over painful loss or damage", "मनोभाव"),
    ("रंफणाट", "परदेसी प्रियतम की तीव्र याद में होने वाली विरह बेचैनी", "feverish yearning for absent beloved", "सांस्कृतिक विरह"),
    ("रणमणि", "मिलन की मीठी कल्पना के साथ आने वाली प्रियजन की सुखद-दुखद स्मृति", "sweet-melancholic longing anticipating reunion", "सांस्कृतिक विरह"),
    ("रौंस", "उत्साहपूर्वक समूह में काम करते समय होने वाला आनंद व रस", "communal working joy / zestful camaraderie", "सांस्कृतिक संवेग"),
    ("सबळाट", "शरीर पर जूँ या कीड़ा रेंगने से होने वाली सरसराहट", "creepy-crawly itching skin sensation", "शारीरिक संवेदी"),
    ("सेळी", "दर्द या सूजन की तीव्रता में आने वाली शांति/कमी", "relief / subsiding abatement of throbbing pain", "स्वास्थ्य"),
    ("हुबलास", "अत्यधिक उमंग, उल्लास व उत्साह", "high buoyant spirits / lively enthusiasm", "मनोभाव")
]
for g, h, e, n in emotions:
    add_entry("affective_emotion", "experiential_states", g, h, e, n)

# ==========================================
# 11. शब्द युग्म (PAIRED COMPOUNDS - Pages 446, 447, 448, 449, 450)
# ==========================================
compounds = [
    ("उब्ब-उंद", "ऊपर-नीचे, ऊँच-नीच", "up and down / undulating terrain"),
    ("ऊजु-पैंछु", "थोड़े समय के लिए लिया गया घरेलू उधार", "short-term domestic petty loan/borrowing"),
    ("ऐड़ि-आंछरी", "पहाड़ की वन देवियाँ एवं अप्सराएँ", "sacred woodland mountain nymphs and fairies"),
    ("ऐथर-पैथर", "आगे-पीछे, आगे-पीछे का क्रम", "front and behind / back and forth"),
    ("ऐसर-पैसर", "आपसी आचार-व्यवहार, रीति-रिवाज", "social etiquette and customary conduct"),
    ("ओड़-छाड़", "ओर-छोर, आरंभ और अंत", "boundaries / from start to finish"),
    ("ओतरा-ओतरि", "उछल-कूद, बच्चों का कूदना", "capering / jumping up and down"),
    ("ओर-पोर", "इधर-उधर", "hither and thither / all around"),
    ("औतारु-पुजारु", "घर या समाज का सर्वेसर्वा, कर्ता-धर्ता", "supreme arbiter and caretaker of household"),
    ("कचर-बचर", "कुपथ्य भोजन, अनाप-शनाप खाना", "junk food / dietary indiscretion"),
    ("कटकर-मटकर", "कूड़ा-कबाड़, पुराना निरुपयोगी सामान", "clutter / useless scraps and junk"),
    ("कटाक-भटाक", "चोट-चपेट, मार-पीट", "blows and knocks / physical scuffle"),
    ("कत्तर-मत्तर", "छोटे-छोटे टुकड़े, कतरन", "shreds and clippings / minced bits"),
    ("कनै-मनै", "समझा-बुझाकर, फुसलाकर", "persuading gently / coaxing"),
    ("कबळि-जबळि", "दुविधा, असमंजस की स्थिति", "quandary / dilemma"),
    ("कमै-जमै", "कमाई, नियमित आमदनी", "earnings and accumulated income"),
    ("कळच-बळच", "कीचड़ ही कीचड़, दलदल", "slushy muck / quagmire"),
    ("कसौ-मसौ", "मजबूरीवश, मन मसोसकर", "begrudgingly / swallowing one's pride"),
    ("कांडा-मूंड़ा", "काँटे और झाड़-झंखाड़", "thorns and briars"),
    ("काचो-पाको", "कच्चा-पक्का, जैसा भी बना हो", "half-baked / rough and ready"),
    ("काठो-माठो", "गृहस्थी का छोटा-बड़ा काष्ठ सामान", "wooden domestic paraphernalia"),
    ("कूटि-काटी", "कूट-काटकर, पीटकर", "pounding and chopping thoroughly"),
    ("कूटो-पीसो", "चावल-आटा, अनाज का खानपान", "pounded rice and ground flour"),
    ("कूड़ि-भांडि", "घर-गृहस्थी, बर्तन-भांडे", "household hearth and domestic utensils"),
    ("कोणा-सांद्यों", "घर का कोना-कोना, चप्पा-चप्पा", "every nook and cranny"),
    ("कोदो-कंडाळो", "मोटा अनाज व बिच्छू घास (अत्यंत गरीबी का भोजन)", "coarse millet and wild nettle (poverty fare)"),
    ("कौ-बौ/कै-बै", "उकताहट, मानसिक व्याकुलता", "restless irritation / tedious vexation"),
    ("खंड-मंड", "पूरी तरह नष्ट-भ्रष्ट, खंडहर", "utterly ruined and devastated"),
    ("खच-बच", "वस्तु के जोड़ों का ढीला पड़ जाना", "loosening of joints / rickety rattling"),
    ("खड़को-दड़को", "खानपान का बड़ा भव्य आयोजन", "lavish community feast / grand spread"),
    ("खत-पत", "बरबादी, फसल की बर्बादी", "destruction / wastage of crop harvest"),
    ("खद-बद", "खानपान का बड़ा आयोजन", "cooking festivity / big feast"),
    ("खदर-बदर", "रसोई व दावत में खानपान की चहल-पहल", "bustle of culinary feasting preparations"),
    ("खर्च-पर्च", "आवश्यक घरेलू धनराशि, जेब खर्च", "daily living expenses / pocket money"),
    ("खाण-कमौण", "खाना-कमाना, आजीविका चलाना", "earning one's daily bread / livelihood"),
    ("खाणि-पेणि", "खान-पान, खान-पान का आतिथ्य", "eating and drinking / dining hospitality"),
    ("खांतड़ि-मुतड़ि", "पुराने फटे-पुराने वस्त्र, चीथड़े", "ragged clothes / everyday hand-me-downs"),
    ("खाणि-निखाणि", "खाने योग्य और न खाने योग्य चीजें", "edible and inedible things / food choices"),
    ("खाति-खाति", "लगातार, एक के बाद दूसरी विपत्ति", "one after another without pause"),
    ("खाब-खबाड़", "खुला हुआ बड़ा मुँह, गर्त", "wide-open gaping chasm or jaws"),
    ("खारु-खरबट", "पूरी बरबादी, सत्यानाश", "complete ruin and havoc"),
    ("खासि-बासी", "आभास दिलाकर, संकेत देकर", "giving a hint / subtle insinuation"),
    ("खुचर-पुचर", "निरंतर कुछ न कुछ करते रहना, मीन-मेख", "constant tinkering / petty nitpicking"),
    ("खोज्जा-खोज्जि", "खोज-बीन, ढूँढ़-ढूँढ़कर", "diligent search / questing"),
    ("खुदर-बुदर", "सामान को इधर-उधर बिखेरना", "rummaging and scattering in disorder"),
    ("गंज-मंज", "अव्यवस्था, घपला", "disorder / messy mix-up"),
    ("गजर-बजर", "उलट-पुलट, घालमेल", "topsy-turvy jumble"),
    ("गणौण-पुछौण", "ज्योतिषी या ओझा से पत्री दिखवाना", "consulting astrologer or shaman for oracles"),
    ("गद-बद", "उत्सव का खुशहाल माहौल", "merriment and festive high spirits"),
    ("गफळा-चिफळि", "द्वंद्वात्मक स्थिति, संशय", "conflicted indecision"),
    ("गब-ढब", "दुविधापूर्ण स्थिति", "ambiguous precarious state"),
    ("गर्द-बर्द", "कार्य सम्पन्न करने के लिए किया गया विशेष प्रयास", "strenuous special endeavor to finish work"),
    ("गळ्ज-बळ्ज", "अस्तव्यस्त स्थिति", "disheveled disarray"),
    ("गाजि-पाति", "घर का पशुधन, गाय-बैल-बकरियाँ", "household livestock property"),
    ("गारो-माटो", "गारा-मिट्टी, निर्माण सामग्री", "mud mortar and earthen plaster"),
    ("गाळि-मैकि", "गाली-गलौज, अपशब्द", "abusive invectives and foul language"),
    ("गुजरि-पुंजरि", "परिश्रम से एकत्र की गई थोड़ी-सी गृहस्थी", "hard-earned modest savings and belongings"),
    ("गोंजु-मोंजु", "कपड़े या कागज़ को बुरी तरह मरोड़ना", "crumpling into a tight wad"),
    ("गाँ-गौळा", "गाँव की गली-मुहल्ला", "village lanes and precincts"),
    ("गाँडा-गोजरा", "गंदा मैला स्थान", "filthy foul dumping ground"),
    ("गाँ-मौ", "गाँव तथा अपना विस्तृत परिवार", "village community and extended kin"),
    ("गौंणा-तगळा", "सोने-चाँदी के पारंपरिक गहने", "traditional gold and silver ornaments"),
    ("घच-पच", "अत्यधिक घनिष्ठता, सघन मेल-जोल", "intimate closeness / thick camaraderie"),
    ("घत्त-मत्त", "काम करने का सही समय व उचित तरीका", "optimal timing and methodology for tasks"),
    ("घर-बण", "घर और जंगल (पहाड़ी जीवन का दायरा)", "home and forest (twin domains of Pahari life)"),
    ("घळच-पळच", "कीचड़ ही कीचड़, वर्षा में दलदल", "swampy slushy mud of monsoon trails"),
    ("घसेड़ो-पतेड़ो", "गोशाला में पशुओं द्वारा छोड़ी गई जूठी सूखी घास", "leftover trampled fodder straw in cowshed"),
    ("घसै-लिप्यै", "गोबर-मिट्टी से घर की लिपाई-पुताई", "plastering mud walls with cowdung wash"),
    ("घात-जैकार", "अन्याय होने पर कुलदेवता के मंदिर में न्याय की पुकार", "invoking ancestral deity's wrath against injustice"),
    ("घामा-घामि", "दिन ढलने से पूर्व, शाम से पहले", "before sunset while sun rays linger"),
    ("घिचिर-पिचिर", "भारी भीड़-भाड़, धक्का-मुक्की", "choked bustling crowd / jostling"),
    ("घुंज-कौड़", "घुटनों को मोड़कर बैठना", "crouching with bent knees"),
    ("घ्यू-दै", "घी-दही, समृद्ध खानपान", "ghee and curd (symbols of Himalayan abundance)"),
    ("चंट-चालाक", "अत्यधिक चतुर व होशियार व्यक्ति", "shrewd and street-smart operator"),
    ("चखळ-पखळ", "गाँव में चहल-पहल व रौनक", "lively bustle and festivity in village"),
    ("चरक-फरक", "सूझ-बूझ, काम में फुर्ती", "alert agility and sharp wits"),
    ("चलक-मलक", "रौनक, सजी-धजी चमक-दमक", "glamour, festive glow and glitter"),
    ("चळका-मुतणि", "अत्यधिक भयभीत होकर पेशाब छूटने की दशा", "so terrified as to lose bladder control"),
    ("चाण-बाण", "वीर आज्ञाकारी सेवक, रक्षक", "loyal doughty retainer / champion"),
    ("चिट्ठी-पत्री", "संदेश, पत्र-व्यवहार", "letters and correspondence"),
    ("चिरखा-बिरखा", "कपड़ों के चिथड़े-चिथड़े हो जाना", "torn to tattered ribbons"),
    ("चेला-चांठा", "शिष्य-अनुयायी", "disciples, acolytes, and followers"),
    ("छंद-मंद", "उचित मौका, अनुकूल अवसर", "fitting opportunity / knack"),
    ("छद्टि-बद्द्टि", "इधर-उधर बिखराव", "scattered disarray"),
    ("छऽळ-छिरबट", "अदृश्य शक्तियों या हवा-बयार का दोष", "affliction by unseen spirits or negative energies"),
    ("छानो-छिपरो", "भूत-प्रेतादि की बाधा दूर करने के लिए रखा भोज्य", "offering placed in wicker basket to appease ghosts"),
    ("छिदर-बिदर", "अस्तव्यस्त होकर तितर-बितर होना", "scattered helter-skelter"),
    ("छुनको-मुनको", "घर के छोटे-मोटे छुटपुट काम", "minor domestic errands and chores"),
    ("छुन्यारु-पुन्यारु", "सेवा-सुश्रूषा करने वाला परिजन", "attendant caregiver / helpful relative"),
    ("छूटा-फूटा", "बचे-खुचे अंश", "remnants and odds and ends"),
    ("छैद्दु-बेद्दु", "बुरी तरह किसी के पीछे पड़ जाना", "houndingly pursuing relentlessly"),
    ("छोड़-कंडाळा", "खेत के किनारे का वह भाग जहाँ हल नहीं पहुँच पाता", "unploughed stony edge corners of terrace field"),
    ("छोरा-छापर", "अनाथ बालक, असहाय बच्चे", "orphaned destitute children"),
    ("छौं-जुदतु", "गंदगी, अस्वच्छता", "filth and squalor"),
    ("छौड़ा-छिंचड़ा", "पहाड़ी झरने व पानी की धाराएँ", "rushing brooks and cascading waterfalls"),
    ("छयाळु-न्याळु", "किसी विषय की पूर्ण गहरी जानकारी", "comprehensive firsthand familiarity"),
    ("जंक-जोड़", "कार्य सम्पन्न करने हेतु की गई ठोस व्यवस्था", "sound arrangements assembled for an event"),
    ("जंत-जोड़", "जुगाड़, तरकीब", "improvised practical contrivance"),
    ("जक्क-बक्क", "हक्का-बक्का, असमंजस में", "flabbergasted / dumbfounded"),
    ("जखौ-तख", "जहाँ-तहाँ, सर्वत्र", "here and there / everywhere"),
    ("जगवाळि-भगवाळि", "रक्षक द्वारा ही भक्षण किया जाना", "guardian turning predator / betrayal of trust"),
    ("जद्दि-बद्दि", "असंगत तर्कहीन बात", "preposterous absurd talk"),
    ("जनका-जनकि", "भारी वस्तु को बड़ी कठिनाई से उठाकर ले जाना", "straining under a ponderous burden"),
    ("जन्ने-कन्नै", "जैसे-तैसे, किसी तरह", "somehow or other / with great difficulty"),
    ("जळका-बळकि", "अत्यधिक उतावली, हड़बड़ाहट", "rash haste / flustered hurry"),
    ("जांगो-बांगो", "टेढ़ा-मेढ़ा, कुटिल", "crooked and zig-zagging"),
    ("जाच-पूछ", "पूछताछ, गहन छानबीन", "investigation and cross-examination"),
    ("जाण-पछाण", "जान-पहचान, परिचय", "acquaintance and familiarity"),
    ("जाणि-बूझि", "जान-बूझकर, सचेतन रूप से", "deliberately and knowingly"),
    ("जितमा-बुकड़ा", "शरीर के आंतरिक अवयव, आँतें व कलेजा", "viscera / inner vitals"),
    ("जोगि-जगम", "संन्यासी, विरक्त साधु", "itinerant renunciants and yogis"),
    ("ज्येष्ठो-बांठो", "अग्रज, घर का सबसे बड़ा समझदार सदस्य", "eldest senior wise head of family"),
    ("ज्यू-जामा", "स्वास्थ्य, शरीर का तंदुरुस्त होना", "physical health and robust vitality"),
    ("ज्वडु-म्यटु", "परिश्रम से संचित संग्रह", "carefully gathered store of provisions"),
    ("ज्वानि-जमानि", "यौवनावस्था, जवानी के दिन", "youthful bloom / prime of youth"),
    ("झक्को-तक्को", "घर का पूरा सामान, सब कुछ", "all household kit and caboodle"),
    ("झपोड़ा-झपोड़ि", "आपसी मारपीट, हाथापाई", "fistfight / physical brawl"),
    ("झर-फर", "मेले में चहल-पहल, आवाजाही", "bustling commotion of people"),
    ("झांजर-झाणा", "पहाड़ के पारंपरिक वाद्ययंत्र", "traditional brass cymbals and bells"),
    ("झाड़ा-ताड़ा", "झाड़-फूँक, पारंपरिक उपचार", "exorcism and healing incantations"),
    ("टंडु-टेपरो", "छोटा-बड़ा सामान, बिखरी वस्तुएँ", "odds and ends / minor gear"),
    ("टीं-पीं", "टेढ़ी-मेढ़ी बात, बहानेबाजी", "evasive squirming / crooked excuses"),
    ("टीपि-टापि", "चुन-चुनकर, संजोकर", "carefully picking and culling"),
    ("टूट-फूट", "प्राकृतिक आपदा से होने वाला नुकसान", "landslide and deluge damage"),
    ("टूतो-टालो", "टूटे-फूटे घर व बर्तनों की मरम्मत", "mending and patching broken items"),
    ("टोणि-मोणि", "जादू-टोना, तंत्र-मंत्र", "sorcery and spells"),
    ("ठंडु-माठु", "धीरे-धीरे, मंद गति से", "slowly, gently, and unhurriedly"),
    ("डांडा-कांठा", "ऊँचे पर्वत शिखर और चोटियाँ", "high mountain peaks and ridges"),
    ("डांडा-डुकर", "शैल-शिखर, चट्टानें", "crags, ridges, and rocky crests"),
    ("डाळि-बोटळि", "पेड़-पौधे, वनस्पति", "trees and vegetation"),
    ("डिपा-डिपि", "खेत अथवा नदी के किनारे-किनारे", "along the very fringes/banks"),
    ("डिमका-डिमकि", "उछल-कूद, बच्चों का कूदना", "frisking and romping"),
    ("डुकरा-डुकरि", "लगातार की जाने वाली गर्जना", "continuous menacing roaring"),
    ("डोखरि-पुंगड़ि", "सीढ़ीदार खेत-खलिहान", "terraced fields and threshing floors"),
    ("ड्यूडा-बांगा", "बेडौल, टेढ़ा-मेढ़ा", "misshapen and asymmetrical"),
    ("ढक-चक", "अस्तव्यस्त, बिखरा हुआ", "helter-skelter dishevelment"),
    ("ठट्ठा-मट्ठा", "हँसी-मज़ाक, परिहास", "jesting, banter, and merrymaking"),
    ("ढिमको-फसको", "सच-झूठ, अफवाह", "rumor / mix of truth and fabrication"),
    ("ढुंगा-डला", "पत्थर और मिट्टी के ढेले", "stones, rocks, and earthen clods"),
    ("तंतर-मंतर", "तंत्र-मंत्र", "occult rituals and spells"),
    ("तड़क-भड़क", "शान-शौकत, दिखावा", "pomp, dazzle, and showmanship"),
    ("तांण-पराण्", "अपनी संपूर्ण शक्ति व प्राणपण", "all one's strength and soul"),
    ("ताड़ि-फाड़ि", "अत्यधिक बेचैनी व छटपटाहट", "restless agonizing agitation"),
    ("तात-बात", "गर्मी-सर्दी का प्रभाव", "thermal chills and feverish heat"),
    ("तिबारि-सतीर", "पारंपरिक मकान की नक्काशीदार बालकनी व छत की शहतीर", "carved wooden verandah and roof beams"),
    ("तीर-ढीस", "ऊपर-नीचे, ऊँचाई और तराई", "up-slope and down-slope"),
    ("तोळि-बौळि", "उतावलापन, हड़बड़ी", "reckless impetuosity"),
    ("तौ-तमाम", "बहुतायत में, प्रचुर मात्रा में", "in great abundance"),
    ("था-थामि", "क्रोधित व्यक्ति को शांत करना", "pacifying / calming down"),
    ("थामा-थामि", "दो पक्षों के बीच झगड़े में किया गया बीच-बचाव", "intervening arbitration in a brawl"),
    ("थुका-थुकि", "बार-बार थूकने की अशोभनीय स्थिति", "spitting repeatedly / public nuisance"),
    ("दगड़ा-दगड़ि", "साथ-साथ, संग-संग", "side by side / in companionship"),
    ("दनका-दनकि", "दौड़-भाग, भागा-दौड़ी", "hectic scurrying and running around")
]
for g, h, e in compounds:
    add_entry("compound_word", "paired_compounds", g, h, e, "शब्द युग्म")

# ==========================================
# 12. दिन, राशि, नक्षत्र, तिथि, महीने (CALENDAR & ASTRONOMY - Page 451)
# ==========================================
days = [
    ("एत्वार", "रविवार (इतवार)", "Sunday"),
    ("सोमबार", "सोमवार", "Monday"),
    ("मंगळबार", "मंगलवार", "Tuesday"),
    ("बुधबार", "बुधवार", "Wednesday"),
    ("भिप्यार", "गुरुवार (बृहस्पतिवार)", "Thursday"),
    ("सुक्वार", "शुक्रवार", "Friday"),
    ("छंचर", "शनिवार (शनिश्चर)", "Saturday")
]
for g, h, e in days:
    add_entry("calendar", "days_of_week", g, h, e, "वार")

months = [
    ("चैत", "चैत्र मास (मार्च-अप्रैल)", "Chaitra (mid March - mid April)"),
    ("बैसाख", "वैशाख मास (अप्रैल-मई)", "Vaisakha (mid April - mid May)"),
    ("जेठ", "ज्येष्ठ मास (मई-जून)", "Jyeshtha (mid May - mid June)"),
    ("असाड़", "आषाढ़ मास (जून-जुलाई)", "Ashadha (mid June - mid July)"),
    ("सौंण", "श्रावण मास (जुलाई-अगस्त)", "Shravana (mid July - mid August)"),
    ("भादो", "भाद्रपद मास (अगस्त-सितंबर)", "Bhadrapada (mid August - mid September)"),
    ("असूज", "आश्विन मास (सितंबर-अक्टूबर)", "Ashvina (mid September - mid October)"),
    ("कातिग", "कार्तिक मास (अक्टूबर-नवंबर)", "Kartika (mid October - mid November)"),
    ("मंगसीर", "मार्गशीर्ष मास (नवंबर-दिसंबर)", "Margashirsha (mid November - mid December)"),
    ("पूस", "पौष मास (दिसंबर-जनवरी)", "Pausha (mid December - mid January)"),
    ("मौ", "माघ मास (जनवरी-फरवरी)", "Magha (mid January - mid February)"),
    ("फागुण", "फाल्गुन मास (फरवरी-मार्च)", "Phalguna (mid February - mid March)")
]
for g, h, e in months:
    add_entry("calendar", "garhwali_months", g, h, e, "महीना")

# ==========================================
# 13. अनेकार्थी शब्द (POLYSEMY / HOMONYMS - Pages 452, 453)
# ==========================================
polysemy = [
    ("अंटि", "1. बच्चों के खेलने की काँच की गोलियाँ 2. धोती के पल्ले पर बाँधी गई गाँठ 3. कच्चे सूत की लच्छी", "1. playing marble 2. knot in dhoti hem holding money 3. skein of raw thread"),
    ("अकाळ", "1. कमी, अभाव 2. अकाल, भुखमरी", "1. scarcity / deficit 2. famine / drought"),
    ("अजंड", "1. जो बिना उचित तरीके के ताकत के बल पर काम करे 2. मजबूत, बलिष्ठ", "1. bully working by brute force 2. robust / sturdy"),
    ("अट्ठा", "1. आठ का वाचक 2. बच्चों का एक खेल जिसमें आठ पत्थरों का ढेर बनाते हैं", "1. the number eight 2. eight-stone stack game"),
    ("अजाक", "1. स्तब्ध 2. नासमझ", "1. stunned / nonplussed 2. naive / foolish"),
    ("अटराइ", "1. तेल पेरने की मज़दूरी 2. तेल पेरने की क्रिया", "1. oil-milling wage 2. process of pressing oil"),
    ("अतै", "1. उतावली, हड़बड़ी 2. भगा देना, खदेड़ना", "1. hasty rush 2. driving away / chasing off"),
    ("अन्त", "1. समाप्त, अंत 2. रहस्य, गुप्त भेद", "1. end / finale 2. deep secret / mystery"),
    ("असल", "1. बड़ा, विशाल 2. उत्तम कुल या जाति वाला, असली", "1. large / substantial 2. noble lineage / authentic"),
    ("आँखा", "1. नेत्र, आँखें 2. रोपित किए गए पौधे पर वह स्थान जहाँ से कोंपलें फूटती हैं", "1. eyes 2. sprouting node/eye on plant cutting"),
    ("आड़ि", "1. खेत में इकट्ठा किए गए खरपतवार का छोटा ढेर 2. ओट, सहारा", "1. gathered weed pile in field 2. screen / shelter / prop"),
    ("इष्ट", "1. कुलदेवता, आराध्य देव 2. अभिलषित, प्रिय", "1. family tutelary deity 2. cherished desired wish"),
    ("उचड्न", "1. उछलना, कूदना 2. नाराज होना, बिदकना", "1. leaping / bounding 2. taking offense / getting sulky"),
    ("उठक-बैठक", "1. बारात के कन्या पक्ष के यहाँ पहुँचने और विदा होते समय बारातियों को दी जाने वाली दक्षिणा 2. दंड", "1. ceremonial honorarium gift given to wedding party 2. sit-up punishment"),
    ("उतरै", "1. पहाड़ की उतराई 2. नदी पार करने के लिए नाविक को दिया गया किराया", "1. downhill slope 2. ferry crossing fare"),
    ("ओद", "1. पानी में रहने वाला एक जीव (ऊदबिलाव) 2. मन की गहरी चिंता", "1. otter 2. gnawing mental worry"),
    ("ओळ", "1. फसली बुखार 2. पत्तों या छतों में हुआ छिद्र", "1. seasonal malaria/ague 2. leak-hole in thatched roof"),
    ("कंज्या", "1. छोटी माता (शीतला) 2. गोरख्या घास की जड़ों से बना ब्रश जिससे परूया साफ करते हैं", "1. chickenpox 2. grass-root scrubber brush for milking pail"),
    ("कंडारा", "1. मंदाकिनी घाटी में स्थित प्राचीन गढ़ 2. एक कंटीला जंगली पौधा", "1. ancient hill fort of Mandakini valley 2. thorny scrub bush"),
    ("करछी", "1. खाना परोसने की कड़छी 2. महिलाओं का कमरबंद जिसमें जंगल में दराँती खोंसते हैं", "1. serving ladle 2. woman's waist-sash for tucking sickle"),
    ("कस", "1. दाग, धातु या फल का कसैला रस 2. चिलम की फूँक/कश", "1. astringent stain/tannin juice 2. puff from pipe"),
    ("कसर", "1. कब्ज 2. कमी, त्रुटि", "1. constipation 2. shortfall / deficiency"),
    ("काठि", "1. सख्त, कठोर 2. घोड़े की पीठ पर कसी जाने वाली काठी (जीन) 3. मनुष्य के शरीर का ढाँचा", "1. rigid/hard 2. horse pack-saddle 3. skeletal physique"),
    ("काट", "1. काटने के लिए कहना 2. किसी की पीठ पीछे निन्दा करना", "1. order to cut 2. backbiting slander"),
    ("कितला", "1. केंचुए (जो जमीन में रहते हैं) 2. केतलियाँ", "1. earthworms 2. kettles"),
    ("कुंडि", "1. दरवाजे की चटकनी 2. पत्थर का बना चौड़े मुँह वाला बड़ा बरतन", "1. door latch bolt 2. wide-mouthed stone trough"),
    ("कुखराणि", "1. कुत्तों के शरीर से आने वाली दुर्गंध 2. गंभीर सभा में कही गई असंगत बेहूदा बात", "1. doggy foul stench 2. absurd inappropriate remark in a dignified assembly"),
    ("कुखड़ी", "1. मुर्ग़ी 2. हिमालयी वनों का एक सुंदर जंगली फूल", "1. hen 2. beautiful wild Himalayan flower"),
    ("कुयेड़ो", "1. पर्वत घाटियों का घना कोहरा 2. सीलन वाले स्थान पर लगने वाली सफेद फफूँद", "1. valley fog/mist 2. white mildew mold in damp cells"),
    ("खगास", "1. बेचैनी, छटपटाहट 2. गुमशुदा वस्तु की खोज", "1. restlessness 2. search for lost object"),
    ("खजिरु", "1. लाल-पीले रंग का जहरीला पहाड़ी कीड़ा 2. खजूर की प्रजाति का जंगली वृक्ष", "1. poisonous banded mountain insect 2. wild date-palm tree"),
    ("खार", "1. मन में बैठी ईर्ष्या-द्वेष 2. अनाज नापने का बड़ा मात्रक (20 दोण)", "1. bitter rancor / malice 2. large grain volume measure of 20 doans"),
    ("खुबरौण", "1. खेत में हल चलाने के बाद हल्की गुड़ाई करना 2. छोटे बछड़ों को जुए में जोतना सिखाना", "1. light inter-culture weeding 2. training young bullocks to yoke"),
    ("खेण", "1. अनमने मन से थोपा गया बेगार काम 2. नाव को पानी में खेना", "1. forced burdensome errand 2. rowing a boat"),
    ("खोट", "1. शरीर पर लगी पुरानी चोट का निशान 2. चरित्र में कमी या दोष", "1. scar of an old wound 2. blemish / flaw in character"),
    ("खोप", "1. लकड़ी को हथियार से काटकर बनाया गया साँचा/खाँचा 2. मन की दबी हुई अन्तर्वेदना", "1. mortise mortised wooden slot 2. deep hidden grief"),
    ("खोल", "1. खोलना 2. गोल चक्कर, परिक्रमा", "1. to open 2. circuit / round"),
    ("गट्टु", "1. तंग वस्त्र 2. वह भोजन जिसमें पानी की मात्रा बहुत कम हो", "1. tight-fitting garment 2. dry dense un-watered dish"),
    ("गति", "1. प्रविष्ट, सूर्य संक्रांति के अनुसार सौर मास का दिन 2. मृतक का अंतिम संस्कार व सद्गति", "1. day of solar month 2. funeral rites / salvation"),
    ("गढ़वाळी", "1. गढ़वाल देश का निवासी 2. यहाँ की मधुर लोकभाषा", "1. native resident of Garhwal 2. Garhwali language"),
    ("गरगरु", "1. अप्रसन्न, गुस्से में मुँह फुलाए हुए 2. जो खाना ठीक से न पका हो", "1. sullenly annoyed 2. undercooked grain"),
    ("गळदार", "1. पशुओं का क्रय-विक्रय करने वाला व्यापारी 2. बात-बात पर मुकरने वाला झूठा व्यक्ति", "1. cattle dealer / trader 2. liar who reneges on his word"),
    ("गाळु", "1. दाना 2. भीमल के रेशों की रस्सी बटते समय थोड़ा-थोड़ा करके रखे जाने वाले रेशे", "1. grain seed 2. strand of Bhimal tree bast fibers fed into cordage"),
    ("गोळ", "1. गोल आकार 2. गायब हो जाना", "1. circular round 2. disappeared / vanishing"),
    ("ग्वाळि", "1. एक जंगली जंतु 2. गायों को चराने की क्रिया/ग्वाला", "1. wild creature 2. cattle grazing / cowherd"),
    ("घट", "1. पानी से चलने वाली पनचक्की (घराट) 2. हृदय, अंतःकरण", "1. traditional watermill 2. human heart / inner shrine"),
    ("चलण", "1. रीति-रिवाज, कुल परंपरा 2. चलना", "1. custom and tradition 2. walking / conduct"),
    ("चलायूँ", "1. हाथ से फेंका हुआ 2. एक स्थान से दूसरे स्थान पर ले जाया गया", "1. thrown/flung 2. transported across sites"),
    ("चाम", "1. त्वचा, चर्म 2. चंपा का सुगंधित वृक्ष", "1. skin / hide 2. fragrant Champa magnolia tree"),
    ("चित्त", "1. मन, अंतःकरण 2. पूरी तरह से ढेर हो जाना (पहलवानी में)", "1. mind / conscious soul 2. pinned flat in wrestling"),
    ("चीरा", "1. तेज़ धारदार हथियार से कटने का घाव 2. दारुण असह्य कष्ट", "1. slash wound from blade 2. agonizing ordeal"),
    ("छाळु", "1. जलने पर त्वचा का फफोला 2. फुर्तीला व्यक्ति 3. साफ-सुथरा 4. पारदर्शी पानी", "1. skin blister 2. nimble active person 3. clean 4. crystal clear water"),
    ("छुटौण", "1. गाय-भैंस का दूध दुहना 2. किसी बंधन से छुड़ाना या वापस लेना", "1. milking livestock 2. liberating from bondage"),
    ("जात", "1. सामाजिक जाति 2. पहाड़ के देवी-देवताओं की भव्य तीर्थ यात्रा (उदा. नंदा राजजात)", "1. social caste 2. sacred deity pilgrimage pilgrimage (e.g. Nanda Raj Jat)"),
    ("जिबन", "1. नन्हा कीड़ा-मकोड़ा 2. जीवन, प्राण", "1. tiny insect organism 2. human life"),
    ("डाम", "1. गर्म लोहे से दागे जाने का निशान 2. भारी आर्थिक नुकसान", "1. brand mark from red-hot iron 2. heavy financial loss"),
    ("डौंर्या", "1. पारंपरिक डौर-थाली वाद्य बजाने वाला औजी 2. बलवान शक्तिशाली (जैसे डौंऱ्या बांदर)", "1. player of sacred Daur drum 2. muscular formidable alpha (e.g. Daurya bandar)"),
    ("थान", "1. कपड़े का पूरा थान 2. ग्राम देवता का पवित्र चबूतरा/स्थान", "1. bolt of uncut woven fabric 2. open-air village shrine terrace of deity"),
    ("दैंणा", "1. दाहिना हाथ 2. अनुकूल, कृपालु (जैसे देवता का दाहिना होना)", "1. right hand / right side 2. benign / propitious blessings of gods"),
    ("नौलु", "1. नाभि (शरीर) 2. नया, नूतन", "1. navel 2. brand new / fresh"),
    ("पट", "1. मंदिर या घर के कपाट/किवाड़ 2. जागर एवं मंगल गीतों में छंद का तुक", "1. door leaves / portal panels 2. rhyming refrain in ritual hymns"),
    ("पट्टी", "1. पहाड़ी रियासत में ग्रामों का प्रशासनिक समूह 2. हाथ से बुने ऊन का कम चौड़ा कपड़ा 3. बहकाने वाली बुरी सलाह 4. घाव पर बाँधी जाने वाली पट्टी", "1. administrative pargana tract of villages 2. handwoven woolen homespun strip 3. misleading counsel 4. wound bandage"),
    ("पत्ति", "1. वृक्ष की पत्ती 2. ताश का पत्ता 3. दाढ़ी बनाने का ब्लेड", "1. tree leaf 2. playing card 3. razor blade"),
    ("पस्वा", "1. वह भक्त जिसके शरीर पर देवता या पितृ अवतरित होते हैं (पश्वा) 2. पानी गिराने या नाली निकालने की ढाल", "1. divine trance medium possessed by deity 2. runoff drainage slope")
]
for g, h, e in polysemy:
    add_entry("polysemy_homonyms", "polysemous_words", g, h, e, "अनेकार्थी शब्द")

# ==========================================
# 14. समानार्थी एवं पर्यायवाची शब्द (SYNONYMS - Pages 440, 441)
# ==========================================
synonyms = [
    ("ठंड", "चस्सो, ठण्डो, सीत, पाळो", "cold / frost"),
    ("डांट", "भड़कि, घुड़की, डांट-फटकार, लपका", "scolding / rebuke"),
    ("तृप्ति", "छपछपी, तृपति, अघौण", "satiety / fulfillment"),
    ("तालाब", "खाळ, ताल, पोखरी", "pond / mountain tarn"),
    ("दुख", "कस्त, पीरा, संताप, विपदा", "sorrow / affliction"),
    ("दूल्हा", "बन्या, नौसा, लाड़ो", "bridegroom"),
    ("नकेल", "नाथ, नथली, मुहाव", "nose halter / control"),
    ("नदी", "गाड़, गदेरा, नदी, सरिता", "mountain river / stream"),
    ("नीचे", "उंद, तल, उंदार, हेठ", "below / downhill"),
    ("पंक्ति", "पांति, धाणी, पांत, डाडर", "row / line / troupe"),
    ("पति", "खसम, भरतार, मालक, लोग", "husband"),
    ("पत्नी", "सयाणी, ब्वारी, जनानी, घरवाळी", "wife"),
    ("पनघट", "पंधेरो, मंगरो, कुआँ", "mountain water spring / fountain"),
    ("पक्षी", "पंखेरू, चिल्यो, पोथलो, पंछी", "bird"),
    ("पिता", "बाबाजी, बौजी, पिताजी, बापू", "father"),
    ("पुत्र", "नौनु, लौंडो, बेटो, पूत", "son / boy"),
    ("पुत्री", "नौनी, लौंडी, बेटी, धी", "daughter / girl"),
    ("पेड़", "डाळि, बोट, रूख, वृक्ष", "tree"),
    ("भाभी", "ब्वारी, भौजी, भाभी", "elder brother's wife"),
    ("माँ", "मा, इजा, बौ, माता", "mother"),
    ("मित्र", "दगड़्या, साथी, मीत, संगी", "friend / companion"),
    ("राक्षस", "दैत, दानव, असूर, पिशाच", "demon / monster"),
    ("सांप", "कीड़ो, सर्प, नाग", "serpent / snake"),
    ("सुंदर", "छबीलो, रूपवंत, चंचल, सुघड़", "beautiful / charming"),
    ("शाम", "ब्याळि, संझा, गोरू-धुकि, दिसाँण", "dusk / evening"),
    ("शीशा", "आरसी, दपणि, आईना", "mirror"),
    ("अंगूठी", "मुंदड़ी, अंगोठी, गुंठि", "finger ring"),
    ("अंजलि", "अंज्वाळ, चुम्खि, अंजूळ", "cupped hands"),
    ("अभी", "अबि, अबरि, अमणि", "right now / immediately"),
    ("अरुचि", "बिच्छन, बिकळ्वाण, बिकूळ", "distaste / aversion"),
    ("आँच", "हाळ, हपराव, हळंगार", "heat of hearth embers / flames"),
    ("आँधी", "अंधालोटि, औडळु, बतरोळु", "gale / whirlwind"),
    ("आकाश", "आगास, द्यो, सर्ग", "sky / heavens"),
    ("आजकल", "अजब्याळि, अजालु, अजक्यालु, अचकाल", "nowadays"),
    ("आला", "खादरु, ब्यारु, ताक", "wall niche"),
    ("इच्छा", "मनसा, मर्जि, सुरता, अबलेखा", "wish / desire"),
    ("ईर्ष्या", "हीस, रीस, खेदद", "jealousy"),
    ("ईर्ष्यालु", "रिसाड़, हिरस्याळु, खेदिद", "jealous / envious"),
    ("उपद्रव", "उफन्दर, उपदर, उतपात, उछ्याद, उपड़ंग", "mischief / riot"),
    ("उमंग", "मतंग, रौफु, हौंस, रंगताट", "joyful enthusiasm"),
    ("ओखल", "उरख्याळो, वखळो, उखल्यार", "stone/wooden pounding mortar"),
    ("कंजूस", "कमचूस, चुंगण, कंजड़, लिच्चड़", "miser"),
    ("कंपन", "गगडाट, थथराट, कंपण", "trembling / vibration"),
    ("कपड़ा", "जुनखा, लत्ता, गात्ति, झुलड़ा, खंतड़ा", "cloth / clothes"),
    ("क्रोध", "नड़कु, कुरोध, भिरंगि", "anger / fury"),
    ("कीचड़", "हिल्लु, कचील, किचडु, कीच", "mud / mire"),
    ("कुशल", "सल्ली, होस्यार, गराड़", "expert / adept"),
    ("खेत", "पुंगड़ा, डोखरा, रिगड़", "terraced crop field"),
    ("गर्भवती", "बैसनार, असकदि, गरिं, दुबस्ता", "pregnant woman"),
    ("गाँठ", "गेडु, फांस, खरफांस", "knot"),
    ("गाल", "गल्वाड़ा, जमाळो, गलाड़ो, गलफाड़ो", "cheeks"),
    ("गोरा", "फुरपट्ट, फुर्या, गोरो", "fair-complexioned"),
    ("गोशाला", "गोठ, छानि, मरड़ो, गुठ्यार", "cowshed"),
    ("घमंड", "टिपोड़, टटाटेर, मरोड़, अकड़", "arrogance / pride"),
    ("चक्कर", "भ्यूर्रि, रिंग", "spinning / giddiness"),
    ("छलांग", "फाळ, सौफाळ, उफाट, उफाळ", "leap / bound"),
    ("छिद्र", "छेदा, दूळि, पौंर, औळ, वाड़, वडळ", "hole / aperture"),
    ("ज्यादा", "निम्कु, मस्त, मसत, बिणि्ड, छकण्यां, पौदु, बिज्यां", "excessive / abundant"),
    ("टहनी", "सांगि, फांगि, फौंटि", "tree sprig / branchlet")
]
for g, h, e in synonyms:
    add_entry("synonyms", "thesaurus_groups", g, h, e, "समानार्थी शब्द")

# ==========================================
# 15. विलोम शब्द (ANTONYMS - Pages 442, 443)
# ==========================================
antonyms = [
    ("टोंटगो", "उताणो", "face-down vs face-up"),
    ("तीर", "ढीस", "uphill vs downhill"),
    ("धणकर", "आलक्सी", "hardworking vs lazy"),
    ("निवातो", "चस्सो", "lukewarm vs ice-cold"),
    ("पगाळ", "नकद", "credit vs cash"),
    ("बौण्ड", "वबरा", "foolish vs clever"),
    ("भुला", "दिदा", "younger brother vs elder brother"),
    ("रूड़", "ह्युंद", "summer vs winter"),
    ("लाटो", "बांठो", "dumb/foolish vs eloquent/clever"),
    ("सगोरदार", "कुसगोरया", "orderly/clean vs clumsy/dirty"),
    ("सिरवाण", "पैंद्वाण", "head of bed vs foot of bed"),
    ("सुख्यारु", "दुख्यारु", "content/happy vs aggrieved/sorrowful"),
    ("हैंस्याड़", "रुंद्याड़", "cheerful vs tearful/mournful"),
    ("अंग्यूण", "टुकरौण", "welcoming embrace vs breaking off"),
    ("अओळ", "पक्यूळ", "unripe vs fully ripe"),
    ("अकुळो", "खानदानी", "lowborn vs noble/lineage"),
    ("अगनै", "पिछनै", "front vs behind"),
    ("अग्वाड़ी", "पिछवाड़ी", "front yard vs backyard"),
    ("अजम", "ढगड़्यांदो", "indigestible vs easily digestible"),
    ("अजाण", "सजाण", "ignorant vs knowledgeable"),
    ("अणमिल", "मिलणसार", "antisocial vs sociable"),
    ("अदानो", "दानो", "niggardly vs generous"),
    ("अपणो", "बिराणो", "one's own vs alien/stranger's"),
    ("अबडाळ", "छटगाळ", "inauspicious vs auspicious"),
    ("अबाजो", "सबाजो", "discordant vs harmonious"),
    ("आगास", "पाताळ", "sky vs netherworld"),
    ("अरुंठ", "दुख्यारु", "wealthy/comfortable vs destitute"),
    ("अळजाट", "घंट्याळु", "entanglement vs smooth bells"),
    ("आदि", "जांदि", "coming vs going"),
    ("उकाळ", "उंदार", "steep ascent vs steep descent"),
    ("उच्चो", "निस्सो", "high vs low"),
    ("उजाळो", "अंध्यारो", "light vs darkness"),
    ("अबेर", "सबेर", "late vs early"),
    ("आग", "पाछ", "before vs after"),
    ("आलकस", "चरक-फरक", "laziness vs brisk agility"),
    ("उंदो", "उब्बो", "downward vs upward"),
    ("उघाड़ो", "ढकायों", "uncovered vs covered"),
    ("औंस", "पूर्णमासी", "new moon vs full moon"),
    ("उळझण", "सुळझण", "entanglement vs resolution"),
    ("उळझौण", "सुळझौण", "to entangle vs to untangle"),
    ("उल्टों", "सुल्याँ", "reverse vs direct/right side"),
    ("कजिलि", "निकज्जि", "useful vs useless"),
    ("कठाकठि", "यकुला", "clustered crowd vs solitary"),
    ("कणसो", "जेठो", "youngest vs eldest"),
    ("कड़कड़ो", "लुतलुतो", "stiff/crisp vs tender/soft"),
    ("कड़ो", "मिट्ठो", "bitter vs sweet"),
    ("कमसल", "हसल", "inferior breed vs purebred"),
    ("कमाऊ", "समाऊ", "earning vs consuming"),
    ("कमौण", "समौण", "to earn vs to spend"),
    ("कुकरम", "सुकरम", "misdeed vs good deed"),
    ("कूट्यूं", "अणकुट्यो", "pounded vs unpounded"),
    ("कोमच्यार", "फैंतार", "narrow constricted vs wide spread"),
    ("क्वांरो", "बिवायू", "bachelor vs married"),
    ("क्वांसो", "घड़घड़ो", "hazy foggy vs crystal clear"),
    ("खतणो", "उकेरणी", "scraping off vs carving into"),
    ("खिलण", "पिलसण", "blooming vs withering"),
    ("खेंदु", "बांजु", "fertile vs barren"),
    ("गदरोळो", "सुनकर", "turbid mud-water vs settled clear"),
    ("गमगमो", "क्वांसो", "deep silence vs rumbling"),
    ("गवाळो", "अगवाळो", "back path vs front entrance"),
    ("गरुं", "हळ्कु", "heavy vs light"),
    ("गो", "अगो", "front vs behind"),
    ("घणो", "छाँटो", "dense/thick vs sparse"),
    ("घरखुंजु", "भैरगड्डो", "homebody vs vagabond outdoorsman"),
    ("घाम", "छैल", "sunshine vs shade"),
    ("चेतनि", "अचेत", "conscious vs unconscious"),
    ("चाँदो", "अर्चदो", "visible moonlit vs pitch dark"),
    ("छुचकार", "सत्कार", "rebuke vs respectful welcome"),
    ("जस", "अपजस", "fame vs infamy"),
    ("जाणकार", "अजाण", "informed vs uninformed"),
    ("ज्यूँदो", "मर्यूँ", "living vs dead"),
    ("जाग", "बिजोग", "union/vigil vs separation"),
    ("ज्वान", "बुड्या", "young vs old"),
    ("छाळो", "काजाळो", "clear bright vs soot-stained"),
    ("झपन्याळो", "खड़खड़ो", "leafy bushy vs bare skeletal"),
    ("झिल्लो", "गट्टो", "loose-baggy vs tight-fitting")
]
for g, h, e in antonyms:
    add_entry("antonyms", "antonym_pairs", g, h, e, "विलोम शब्द")

print(f"Total entries compiled: {len(lexicon_entries)}")

with open(OUTPUT_LEXICON, "w", encoding="utf-8") as f:
    for item in lexicon_entries:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")
print(f"Written lexicon to: {OUTPUT_LEXICON}")

# ==========================================
# 16. AUTHENTIC PARALLEL SENTENCES GENERATOR
# ==========================================
parallel_data = [
    {
        "garhwali": "लाखड़्वी कठगळ पर मटीतेल जन छिड़क, आगी लगि जालि।",
        "hindi": "लकड़ियों के ढेर पर मिट्टी का तेल मत छिड़क, आग लग जाएगी।",
        "english": "Do not sprinkle kerosene on the woodpile, it will catch fire.",
        "linguistic_phenomena": ["classifier_-्वी: लाखड़्वी कठगळ", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "बांदर्वी डाडरन सारा पुंगड़ा मा साट्यू कुनको तहस-नहस करि यालि।",
        "hindi": "बंदरों के झुंड ने पूरे खेत में धान का ढेर तहस-नहस कर डाला।",
        "english": "The troupe of monkeys completely ravaged the heap of harvested paddy in the field.",
        "linguistic_phenomena": ["classifier_-्वी: बांदर्वी डाडर", "ergative: -न", "lexicon: साट्यू कुनको", "retroflex: ळ"]
    },
    {
        "garhwali": "पोथल्वी घिमसाण बिहाने बिटेन बांजै डाळियों पर चहचहाणि च।",
        "hindi": "चिड़ियों का बड़ा झुंड सुबह से बांज के पेड़ों पर चहचहा रहा है।",
        "english": "A large flock of birds has been chirping on the oak trees since morning.",
        "linguistic_phenomena": ["classifier_-्वी: पोथल्वी घिमसाण", "lexicon: बांज", "retroflex: ळ"]
    },
    {
        "garhwali": "त्वेन साहुजी थे दस टका द्याई कि नोट्वी गड्डी द्याई?",
        "hindi": "तुमने साहुजी को दस टके दिए या नोटों की गड्डी दी?",
        "english": "Did you give ten rupees to the moneylender or a bundle of notes?",
        "linguistic_phenomena": ["currency: टका", "classifier_-्वी: नोट्वी गड्डी", "interrogative"]
    },
    {
        "garhwali": "घस्यार्वी धाणी जब जंगल जांदि, त ब्वारी-बेटी झुण्ड मंगल गीत गांद।",
        "hindi": "घास काटने वाली महिलाओं का समूह जब जंगल जाता है, तो स्त्रियाँ मंगल गीत गाती हैं।",
        "english": "When the party of grass-cutting women heads to the forest, the women sing auspicious songs.",
        "linguistic_phenomena": ["classifier_-्वी: घस्यार्वी धाणी", "habitual_zero_copula: जांदि/गांद", "retroflex: ळ"]
    },
    {
        "garhwali": "गैण्वी गुरमळी मा गोळ जन मार, चुपचाप बाटु हिँड़।",
        "hindi": "कीड़ों के झुंड में पत्थर मत मार, चुपचाप रास्ते पर चल।",
        "english": "Do not throw stones at the cluster of grubs; walk quietly on the path.",
        "linguistic_phenomena": ["classifier_-्वी: गैण्वी गुरमळी", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "फुलार्वी टोलकि हाथ मा ल्हैकि नौनी पंधेरा तरफ जांदि।",
        "hindi": "फूलों की टोकरी हाथ में लेकर लड़की पनघट की ओर जाती है।",
        "english": "Carrying a basket of blossoms in her hand, the young girl goes towards the mountain spring.",
        "linguistic_phenomena": ["classifier_-्वी: फुलार्वी टोलकि", "habitual_zero_copula: जांदि", "lexicon: नौनी/पंधेरो"]
    },
    {
        "garhwali": "किरमल्वी लूंग देखि बर बुबुन बोलि कि बरसाती आणा वळा च।",
        "hindi": "चींटियों की कतार देखकर दादाजी ने कहा कि बारिश आने वाली है।",
        "english": "Seeing the line of marching ants, grandfather remarked that rain was impending.",
        "linguistic_phenomena": ["classifier_-्वी: किरमल्वी लूंग", "retroflex: ळ", "kinship: बुबु"]
    },
    {
        "garhwali": "रुंण्वी डोळि डांडा-कांठा मा चरणि च।",
        "hindi": "बकरियों का झुंड पर्वत शिखरों पर चर रहा है।",
        "english": "The flock of mountain goats is grazing on the high ridges.",
        "linguistic_phenomena": ["classifier_-्वी: रुंण्वी डोळि", "compound: डांडा-कांठा", "retroflex: ळ"]
    },
    {
        "garhwali": "भण्ड्वी चळंत मा ढुंगा जन मार, काँसा का बाटा फूटी जैला।",
        "hindi": "बर्तनों के ढेर पर पत्थर मत मार, काँसे के कटोरे फूट जाएँगे।",
        "english": "Do not strike the stack of utensils with a stone, the bronze bowls will break.",
        "linguistic_phenomena": ["classifier_-्वी: भण्ड्वी चळंत", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "रसोई मा कुमराण ऐणि च, ब्वारिन नौणु घी कड़े यालि।",
        "hindi": "रसोई में ताजे घी की खुशबू आ रही है, बहू ने ताजा मक्खन कड़ाही में पिघला लिया है।",
        "english": "The aroma of fresh clarified butter is wafting from the kitchen; the daughter-in-law has rendered the butter.",
        "linguistic_phenomena": ["olfactory: कुमराण", "ergative: -न", "kinship: ब्वारी", "retroflex: ळ"]
    },
    {
        "garhwali": "अधपका दाल मा दौंदाण आंदि, इथैं अणी भली-भांति पको।",
        "hindi": "अधपकी दाल में कच्ची गंध आती है, इसे और अच्छी तरह पकाओ।",
        "english": "Under-cooked lentils smell raw; cook this further and thoroughly.",
        "linguistic_phenomena": ["olfactory: दौंदाण", "habitual_zero_copula: आंदि"]
    },
    {
        "garhwali": "चिलखाण तेल मा पकौड़ा जन तळा, कच्याण स्वाद रै जालो।",
        "hindi": "कच्चे तेल में पकौड़े मत तलो, कच्चेपन का स्वाद रह जाएगा।",
        "english": "Do not fry fritters in unheated pungent oil, the raw taste will linger.",
        "linguistic_phenomena": ["olfactory: चिलखाण", "taste: कच्याण", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "गोठ बिटेन मोळाण आंदि, कुयेड़ा मा बखराण भी मिलि गे।",
        "hindi": "गोशाला से गोबर की गंध आ रही है, कोहरे में बकरियों की गंध भी मिल गई।",
        "english": "The smell of cow dung wafts from the shed, and the scent of goats mingled with the valley fog.",
        "linguistic_phenomena": ["olfactory: मोळाण/बखराण", "lexicon: गोठ/कुयेड़ो", "retroflex: ळ"]
    },
    {
        "garhwali": "मर्च-जनी तीखी चटणी मा अमलाण्याँ नींबू निचोड़।",
        "hindi": "मिर्च जैसी तीखी चटनी में खट्टा नींबू निचोड़ो।",
        "english": "Squeeze tart lemon into the chilli-hot spicy relish.",
        "linguistic_phenomena": ["simile: मर्च-जनी", "taste: अमलाण्याँ"]
    },
    {
        "garhwali": "दाळ मा लूण घणो ह्वेगे, यो साग त लोणकिटूट बणि गे।",
        "hindi": "दाल में नमक बहुत ज्यादा हो गया, यह सब्जी तो अत्यंत खारी बन गई।",
        "english": "There is far too much salt in the lentils, this dish has turned extremely salty.",
        "linguistic_phenomena": ["taste: लोणकिटूट", "retroflex: ळ"]
    },
    {
        "garhwali": "ह्युं जसो चस्सो पाणी पीक मनततो चाय प्ये।",
        "hindi": "बर्फ जैसा अत्यधिक ठंडा पानी छोड़कर हल्का गर्म चाय पियो।",
        "english": "Instead of drinking ice-cold water, drink mildly warm tea.",
        "linguistic_phenomena": ["simile: ह्युं जसो", "tactile: चस्सो/मनततो"]
    },
    {
        "garhwali": "घराट का काठा पर चिफळपट्ट ह्वे रोंद, उख बाटु जन हिँड़ा।",
        "hindi": "पनचक्की की लकड़ी पर बहुत अधिक फिसलन रहती है, उस रास्ते से मत चलो।",
        "english": "The watermill's timber beams are extremely slippery, do not walk along that path.",
        "linguistic_phenomena": ["tactile: चिफळपट्ट", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "कंड्या झाड़ी मा हाथ जन लगा, बिच्छू घास बिटेन झमज्याट लगदु।",
        "hindi": "कंटीली झाड़ी में हाथ मत लगाओ, बिच्छू घास से तीव्र जलन होती है।",
        "english": "Do not touch the thorny bush, stinging nettle inflicts a severe burning itch.",
        "linguistic_phenomena": ["tactile: कंड्या/झमज्याट", "prohibitive: जन", "habitual: लगदु"]
    },
    {
        "garhwali": "परदेश मा बैठिक दीदा थे अपणी मैत की भारी खुद लगदि।",
        "hindi": "परदेश में बैठकर बड़े भाई को अपने मायके/गाँव की बहुत याद आती है।",
        "english": "Living in distant foreign lands, elder brother feels deep homesickness for his native village.",
        "linguistic_phenomena": ["affective: खुद", "kinship: दीदा", "habitual_zero_copula: लगदि"]
    },
    {
        "garhwali": "आज मिथे बार-बार बाडुळी ऐणि च, जाण्युं को परदेशी प्रियजन याद करणु च।",
        "hindi": "आज मुझे बार-बार हिचकी आ रही है, मालूम होता है कोई परदेशी प्रियजन याद कर रहा है।",
        "english": "Today I am repeatedly getting hiccups, it seems some absent loved one is thinking of me.",
        "linguistic_phenomena": ["affective: बाडुळी", "retroflex: ळ"]
    },
    {
        "garhwali": "छोरो जब सेना मा भर्ती ह्वेगे, त माँ का मन मा पुळ्याट छै गे।",
        "hindi": "बेटा जब सेना में भर्ती हो गया, तो माँ के मन में असीम उल्लास छा गया।",
        "english": "When the son was recruited into the army, overwhelming joy filled the mother's heart.",
        "linguistic_phenomena": ["affective: पुळ्याट", "kinship: माँ/छोरो", "retroflex: ळ"]
    },
    {
        "garhwali": "अनाथ नौना थे ठंड मा कांपदु देखिक मिथे टिटखि ऐ गे।",
        "hindi": "अनाथ बालक को ठंड में कांपते देखकर मेरे मन में दया उमड़ आई।",
        "english": "Seeing the orphan child shivering in the freezing cold, deep compassionate pity welled up in me.",
        "linguistic_phenomena": ["affective: टिटखि", "lexicon: नौनु/ठंड"]
    },
    {
        "garhwali": "कड़ाके की पाळा ठंड मा हाथ-पाँव मा टउणि ह्वे जांदि।",
        "hindi": "कड़ाके की पालेदार ठंड में हाथ-पैरों में अकड़न भरी पीड़ा हो जाती है।",
        "english": "In the severe freezing frost, an aching numbness seizes the extremities.",
        "linguistic_phenomena": ["affective: टउणि", "retroflex: ळ", "habitual_zero_copula: ह्वे जांदि"]
    },
    {
        "garhwali": "बिहाने बिटेन भूखा गोरू पेट मा कळकळी मारणा छन।",
        "hindi": "सुबह से भूखे मवेशी पेट में मरोड़ और तड़प से व्याकुल हैं।",
        "english": "Starving since morning, the cattle are suffering acute hunger pangs.",
        "linguistic_phenomena": ["affective: कळकळी", "retroflex: ळ"]
    },
    {
        "garhwali": "फौजी का शहीद होणा पर पूरा गौं मा फिफड़ाट छै गे।",
        "hindi": "सैनिक के शहीद होने पर पूरे गाँव में शोक-संतप्त वेदना छा गई।",
        "english": "Upon the soldier's martyrdom, shared grief and heartache engulfed the entire village.",
        "linguistic_phenomena": ["affective: फिफड़ाट", "retroflex: ळ"]
    },
    {
        "garhwali": "जाण-बूझिक बिना मतलबै खुरखुरि जन पाल, सब ठीक ह्वे जालो।",
        "hindi": "जान-बूझकर बिना मतलब की शंका और ईर्ष्या मत पालो, सब ठीक हो जाएगा।",
        "english": "Do not harbor needless petty jealousy knowingly, everything will turn out fine.",
        "linguistic_phenomena": ["compound: जाण-बूझिक", "affective: खुरखुरि", "prohibitive: जन"]
    },
    {
        "garhwali": "धौंतर्याट जन मचावा, दाजी भीतर सुत्यां छन।",
        "hindi": "उछल-कूद का शोरगुल मत मचाओ, बड़े भाई अंदर सोए हुए हैं।",
        "english": "Do not make a stomping racket jumping around, elder brother is asleep inside.",
        "linguistic_phenomena": ["sound: धौंतर्याट", "prohibitive: जन", "kinship: दाजी"]
    },
    {
        "garhwali": "आगास मा किड़कताळ सुणि बर गोरू-बाखरि बिदकि गिन।",
        "hindi": "आकाश में बिजली की तेज गड़गड़ाहट सुनकर गाय-बकरियाँ बिदक गईं।",
        "english": "Hearing the crash of thunder in the sky, the cattle and goats bolted in fright.",
        "linguistic_phenomena": ["sound: किड़कताळ", "compound: गोरू-बाखरि", "retroflex: ळ"]
    },
    {
        "garhwali": "झरना बिटेन छिंछ्याट ह्वे रोंद, गमग्याट पाणी गदेरा तरफ बगदु।",
        "hindi": "झरने से पानी के गिरने का तीव्र स्वर होता रहता है, कलकल करता पानी नाले की ओर बहता है।",
        "english": "The roar of falling water cascades from the waterfall, and the gurgling stream flows towards the ravine.",
        "linguistic_phenomena": ["sound: छिंछ्याट/गमग्याट", "habitual: बगदु"]
    },
    {
        "garhwali": "चूल्हा मा बलदी लाखड़ बिटेन भबड़ाट आंदि।",
        "hindi": "चूल्हे में जलती लकड़ियों से भर्र-भर्र की तेज आवाज आती है।",
        "english": "The roaring crackle of firewood blazes from the traditional hearth.",
        "linguistic_phenomena": ["sound: भबड़ाट", "habitual_zero_copula: आंदि", "retroflex: ळ"]
    },
    {
        "garhwali": "सौंण का मैना मा डांडा-कांठा मा दमड़ाट ओळा गिरिन।",
        "hindi": "सावन के महीने में पर्वत शिखरों पर तड़ातड़ ओले गिरे।",
        "english": "In the month of Shravan, hailstones pelted down loudly upon the mountain ridges.",
        "linguistic_phenomena": ["calendar: सौंण", "compound: डांडा-कांठा", "sound: दमड़ाट", "retroflex: ळ"]
    },
    {
        "garhwali": "सुबड़ाट करि बर गरम चाय जन प्ये, धीरे-धीरे चुस्की ल्है।",
        "hindi": "सुड़-सुड़ की आवाज करते हुए गर्म चाय मत पियो, धीरे-धीरे चुस्की लो।",
        "english": "Do not slurp your hot tea loudly, sip it gently.",
        "linguistic_phenomena": ["sound: सुबड़ाट", "prohibitive: जन"]
    },
    {
        "garhwali": "पहाड़ का डांडा-कांठा मा रूड़ का मैना घाम-छैल लगदु।",
        "hindi": "पहाड़ के शैल शिखरों पर गर्मियों के महीने में धूप-छाँव का खेल चलता है।",
        "english": "Across the mountain ridges during summer months, sun and shade constantly interplay.",
        "linguistic_phenomena": ["compound: डांडा-कांठा/घाम-छैल", "lexicon: रूड़", "retroflex: ळ"]
    },
    {
        "garhwali": "बूढ़ी इजा कनै-मनै नथुली बेचिक खर्च-पर्च जुटौंदि।",
        "hindi": "वृद्ध माँ समझा-बुझाकर नथ बेचकर घर का आवश्यक खर्च जुटाती है।",
        "english": "Persuading family gently, the elderly mother sells her nose-ring to meet household expenses.",
        "linguistic_phenomena": ["compound: कनै-मनै/खर्च-पर्च", "habitual_zero_copula: जुटौंदि", "kinship: इजा"]
    },
    {
        "garhwali": "घट मा एक घाण मंडुवा पिसाण का वास्ता पंधेरा छोड़ि बर ग्या।",
        "hindi": "पनचक्की में एक बार की पिसाई भर कोदा पीसने के लिए पनघट छोड़कर गए।",
        "english": "Leaving the water spring, they went to the watermill to grind a batch of finger-millet.",
        "linguistic_phenomena": ["measure: घाण", "lexicon: घट/मंडुवा/पंधेरो"]
    },
    {
        "garhwali": "तिबारि-सतीर का मकान मा ज्यू-जामा भलो रोंद।",
        "hindi": "नक्काशीदार बालकनी और मजबूत शहतीर वाले घर में स्वास्थ्य अच्छा रहता है।",
        "english": "Health and well-being thrive inside a traditional house with carved balconies and sturdy beams.",
        "linguistic_phenomena": ["compound: तिबारि-सतीर/ज्यू-जामा"]
    },
    {
        "garhwali": "आपस मा गाळि-मैकि जन करा, मिलि-जुलिक पंचैत मा ब्योरा सुलझावा।",
        "hindi": "आपस में गाली-गलौज मत करो, मिल-जुलकर पंचायत में मामला सुलझाओ।",
        "english": "Do not exchange abusive curses among yourselves; resolve the dispute together in the village council.",
        "linguistic_phenomena": ["compound: गाळि-मैकि", "prohibitive: जन", "lexicon: पंचैत", "retroflex: ळ"]
    },
    {
        "garhwali": "बौजीन घराट चलौण वास्ता घट्टूड़ पाणी नहर मा बाँधी यालि।",
        "hindi": "पिताजी ने पनचक्की चलाने के लिए पर्याप्त मात्रा में पानी गूल (नहर) में मोड़ लिया।",
        "english": "Father diverted the requisite mill-run head of water into the channel to turn the watermill.",
        "linguistic_phenomena": ["kinship: बौजी", "ergative: -न", "measure: घट्टूड़", "retroflex: ळ"]
    },
    {
        "garhwali": "गाँ-मौ का लोग जब जातर मा जांद, त रौंस मा हुबलास दिखेंद।",
        "hindi": "गाँव और परिवार के लोग जब देवयात्रा में जाते हैं, तो उत्साह और उमंग दिखाई देती है।",
        "english": "When village community members set out on the sacred pilgrimage, joyous camaraderie and exuberance shine forth.",
        "linguistic_phenomena": ["compound: गाँ-मौ", "lexicon: जातर/रौंस/हुबलास", "habitual_zero_copula: जांद/दिखेंद"]
    },
    {
        "garhwali": "अधेळ मा पुंगड़ा जन द्या, अपणा हात्यूं बैसाख मा धान बोवा।",
        "hindi": "बटाई (आधे हिस्से) पर खेत मत दो, अपने हाथों से वैशाख में धान बोओ।",
        "english": "Do not lease your terraced fields on sharecropping; sow the paddy with your own hands in Vaisakh.",
        "linguistic_phenomena": ["measure: अधेळ", "calendar: बैसाख", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "नौनीन दगड़्या दगड़ि ऐच्चि-दुच्चि खेलि बर साँझ का ब्याळि घर ऐ गे।",
        "hindi": "लड़की सहेलियों के साथ स्टापू का खेल खेलकर शाम के समय घर आ गई।",
        "english": "After playing hopscotch with her companions, the girl returned home at evening time.",
        "linguistic_phenomena": ["game: ऐच्चि-दुच्चि", "lexicon: ब्याळि", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "सोर-शराबा सुणि बर स्याळ-जनो चालाक मनखि जंगल भागि गे।",
        "hindi": "शोर-शराबा सुनकर सियार जैसा धूर्त आदमी जंगल की ओर भाग गया।",
        "english": "Hearing the commotion, the man crafty as a jackal fled into the forest.",
        "linguistic_phenomena": ["simile: स्याळ-जनो", "lexicon: मनखि", "retroflex: ळ"]
    },
    {
        "garhwali": "बुबुजीन हमथैं पखाणा सुणै कि 'अणपड़्या का बाटु लाटा का काठ' जन बणा।",
        "hindi": "दादाजी ने हमें कहावत सुनाई कि अनपढ़ों के रास्ते पर मूर्ख मत बनो।",
        "english": "Grandfather recited a proverb to us: do not act foolishly following ignorant ways.",
        "linguistic_phenomena": ["proverb: पखाणा", "prohibitive: जन", "kinship: बुबु", "retroflex: ळ"]
    },
    {
        "garhwali": "सळो कि घ्वाड़न साट्यों कि रास सफा चट करि यालि।",
        "hindi": "टिड्डियों के दल ने धान की फसल का पूरा ढेर चट कर डाला।",
        "english": "The swarm of locusts wiped out the entire harvested heap of paddy.",
        "linguistic_phenomena": ["classifier: सळो कि घ्वाड़", "classifier: साट्यों कि रास", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "जंदरी मा एक वीलु ग्यूँ डाळि बर दादीन पिसाइ सुरू करे।",
        "hindi": "हाथ की चक्की में एक मुट्ठी भर गेहूँ डालकर दादी ने पिसाई शुरू की।",
        "english": "Feeding a fistful of wheat into the quern eye, grandmother commenced grinding.",
        "linguistic_phenomena": ["folk_measure: वीलु", "kinship: दादी", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "पंधेरा बिटेन तातो पाणी ल्याक बुब्या का गोड़ धोवा।",
        "hindi": "पनघट से गर्म पानी लाकर दादाजी के पैर धोओ।",
        "english": "Bring warm water from the water spring and wash grandfather's feet.",
        "linguistic_phenomena": ["tactile: तातो", "kinship: बुब्या", "lexicon: पंधेरो"]
    },
    {
        "garhwali": "घरे बाखर्वी रेड् सांझ का ब्याळि गोठ मा ऐ जांदि।",
        "hindi": "घर की बकरियों की कतार शाम के समय गोशाला में आ जाती है।",
        "english": "The line of household goats returns to the shed in the evening.",
        "linguistic_phenomena": ["classifier_-्वी: बाखर्वी रेड्", "habitual_zero_copula: ऐ जांदि", "lexicon: ब्याळि/गोठ"]
    },
    {
        "garhwali": "केळो फिरकु पूज्या मा देवता थे चढ़ौण वास्ता रख्याँ च।",
        "hindi": "केलों का गुच्छा पूजा में देवता को अर्पित करने के लिए रखा है।",
        "english": "The comb of bananas is kept to offer to the deity in worship.",
        "linguistic_phenomena": ["classifier: केळो फिरकु", "retroflex: ळ"]
    },
    {
        "garhwali": "पिसड््वी लकदड़ पर बिलाई जन जांण द्या, छाणो ढाँक।",
        "hindi": "पिसे हुए आटे के ढेर पर बिल्ली को मत जाने दो, परात को ढँक दो।",
        "english": "Do not let the cat reach the pile of freshly ground flour; cover the container.",
        "linguistic_phenomena": ["classifier_-्वी: पिसड््वी लकदड़", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "जातरु जत्था जब बदरीनाथ पौंछि, त सब्यून जयकारा लगै।",
        "hindi": "तीर्थयात्रियों का जत्था जब बदरीनाथ पहुँचा, तो सबने जयकारा लगाया।",
        "english": "When the pilgrim group arrived at Badrinath, everyone raised joyous chants.",
        "linguistic_phenomena": ["classifier: जातरु जत्था", "pilgrimage: बदरीनाथ", "retroflex: ळ"]
    },
    {
        "garhwali": "छुलक्वी मुट्ट ल्हैकि नौनी बांजै जंगल बिटेन ऐणि च।",
        "hindi": "छालों और लकड़ियों का गट्ठा लेकर लड़की बांज के जंगल से आ रही है।",
        "english": "Carrying a bundle of kindling sticks, the girl is returning from the oak forest.",
        "linguistic_phenomena": ["classifier_-्वी: छुलक्वी मुट्ट", "lexicon: नौनी/बांज"]
    },
    {
        "garhwali": "खेत मा हल चलौण बाद बछड़ा थे जुआ मा खुबरौण सिखै।",
        "hindi": "खेत में हल चलाने के बाद बछड़े को जुए में जोतना सिखाया।",
        "english": "After ploughing the field, they trained the young calf to the yoke.",
        "linguistic_phenomena": ["polysemy: खुबरौण", "agriculture: हल/जुआ"]
    },
    {
        "garhwali": "गळदार मनखि पर कभै भरोसा जन करा, वो मुकरि जांद।",
        "hindi": "झूठे बात-बात पर मुकरने वाले व्यक्ति पर कभी भरोसा मत करो, वह मुकर जाता है।",
        "english": "Never trust a deceptive man who reneges on his promises; he will back out.",
        "linguistic_phenomena": ["polysemy: गळदार", "prohibitive: जन", "habitual: जांद", "retroflex: ळ"]
    },
    {
        "garhwali": "डौंऱ्या बांदरन तिबारि पर बैठिक काकड़ी छीनि यालि।",
        "hindi": "बलवान बंदर ने छज्जे पर बैठकर ककड़ी छीन ली।",
        "english": "The muscular alpha monkey perched on the verandah and snatched the cucumber.",
        "linguistic_phenomena": ["polysemy: डौंऱ्या", "architecture: तिबारि", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "ग्राम देवता कु थान पर्वत की चोटी पर बण्याँ च।",
        "hindi": "ग्राम देवता का पवित्र स्थान पर्वत की चोटी पर बना है।",
        "english": "The sacred open-air shrine terrace of the village deity is built on the mountain peak.",
        "linguistic_phenomena": ["polysemy: थान", "religion: ग्राम देवता"]
    },
    {
        "garhwali": "जब कुलदेवता दैंणा होंद, त घर मा सुख-समृद्धि रैंदि।",
        "hindi": "जब कुलदेवता कृपालु (दाहिने) होते हैं, तो घर में सुख-समृद्धि रहती है।",
        "english": "When the tutelary family deity is propitious and benign, peace and prosperity abide in the household.",
        "linguistic_phenomena": ["polysemy: दैंणा", "habitual_zero_copula: होंद/रैंदि"]
    },
    {
        "garhwali": "पट्टी का पटवारीन पाँच नाळी जमीन का कागजात तैयार करिन।",
        "hindi": "पट्टी के पटवारी ने पाँच नाळी जमीन के कागजात तैयार किए।",
        "english": "The village-tract revenue official prepared the land deed papers for five Nalis.",
        "linguistic_phenomena": ["polysemy: पट्टी", "folk_measure: नाळी", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "जागर मा पस्वा का अंग मा नरसिंह देवता अवतरित ह्वे गिन।",
        "hindi": "जागर अनुष्ठान में पश्वा (माध्यम) के शरीर में नरसिंह देवता अवतरित हो गए।",
        "english": "During the ritual vigil, Lord Narasimha possessed the trance medium.",
        "linguistic_phenomena": ["polysemy: पस्वा", "ritual: जागर"]
    },
    {
        "garhwali": "कुयेड़ा मा बाटु जन भुलो, लाठी टेकिक डिपा-डिपि हिँड़ा।",
        "hindi": "कोहरे में रास्ता मत भूलो, लाठी टेककर किनारे-किनारे चलो।",
        "english": "Do not lose your way in the dense fog; walk along the edges supporting yourself with a stick.",
        "linguistic_phenomena": ["polysemy: कुयेड़ो", "compound: डिपा-डिपि", "prohibitive: जन"]
    },
    {
        "garhwali": "संज्या का ब्याळि नौना-नौनी रिंगापत्ति खेलणा छन।",
        "hindi": "संध्या की शाम को बच्चे-बच्चियाँ गोल-गोल घूमने का खेल खेल रहे हैं।",
        "english": "In the evening dusk, the young boys and girls are playing the spinning whirligig game.",
        "linguistic_phenomena": ["childhood_game: रिंगापत्ति", "compound: नौना-नौनी", "lexicon: ब्याळि", "retroflex: ळ"]
    },
    {
        "garhwali": "बांज का पाता पर फिंफरी बजौण मा नौना बड़ा माहिर छन।",
        "hindi": "बांज के पत्ते से सीटी बजाने में बच्चे बड़े माहिर हैं।",
        "english": "The boys are remarkably skilled at blowing whistles made from oak leaves.",
        "linguistic_phenomena": ["childhood_game: फिंफरी", "lexicon: बांज/नौना"]
    },
    {
        "garhwali": "ढलवां चट्टान पर रड़ाघुस्स खेलिक लत्ता जन फाड़ा।",
        "hindi": "ढलवां चट्टान पर फिसलने का खेल खेलकर कपड़े मत फाड़ो।",
        "english": "Do not tear your clothes playing the bedrock slide on sloping rocks.",
        "linguistic_phenomena": ["childhood_game: रड़ाघुस्स", "prohibitive: जन", "lexicon: लत्ता"]
    },
    {
        "garhwali": "पंचपथरी खेल मा नौनीन पाँच ढुंगा एक साथ हाथ मा लपकि यालिन।",
        "hindi": "पाँच पत्थरों के खेल में लड़की ने पाँचों पत्थर एक साथ हाथ में लपक लिए।",
        "english": "In the five-pebbles game, the girl caught all five stones in her hand simultaneously.",
        "linguistic_phenomena": ["childhood_game: पंचपथरी", "ergative: -न", "lexicon: नौनी", "retroflex: ळ"]
    },
    {
        "garhwali": "घुरणि का धागा थे खीँचिक नौनुन खिलौना तेज़ी से घुमै।",
        "hindi": "घुरणि के धागे को खींचकर लड़के ने खिलौने को तेजी से घुमाया।",
        "english": "Tugging the twisted strings of the spinning disc, the boy spun the toy rapidly.",
        "linguistic_phenomena": ["childhood_game: घुरणि", "ergative: -न", "lexicon: नौनु", "retroflex: ळ"]
    },
    {
        "garhwali": "ओखल मा इखरौण धान कूटिक ब्वारिन भात पकाण वास्ता रखि यालि।",
        "hindi": "ओखल में एक बार धान कूटकर बहू ने भात पकाने के लिए रख लिया।",
        "english": "Pounding the paddy once in the mortar, the daughter-in-law set it aside for cooking rice.",
        "linguistic_phenomena": ["numeral: इखरौण", "kinship: ब्वारी", "ergative: -न", "retroflex: ळ"]
    },
    {
        "garhwali": "तिपुरो मकान मा सिरवाण और पैंद्वाण काठो-माठो सज्याँ च।",
        "hindi": "तीन मंजिला मकान में सिरहाने और पायताने घरेलू लकड़ी का सामान सजा है।",
        "english": "Inside the three-storeyed house, wooden domestic furnishings are arranged neatly at head and footboards.",
        "linguistic_phenomena": ["numeral: तिपुरो", "antonym: सिरवाण/पैंद्वाण", "compound: काठो-माठो"]
    },
    {
        "garhwali": "दुसांद पर दुगड्डा संगम ह्वे रोंद, उख दो गाँव की सीमा मिलदि।",
        "hindi": "सीमा स्थल पर दो गाडों (नदियों) का संगम होता है, वहाँ दो गाँवों की सीमा मिलती है।",
        "english": "At the border junction, two rivulets converge, marking where the boundaries of two villages meet.",
        "linguistic_phenomena": ["numeral: दुसांद/दुगड्डा", "habitual: मिलदि"]
    },
    {
        "garhwali": "बैसाख मा प्यूंली-सी फूल फुल्लिन, हर डांडा-कांठा पीळो ह्वेगे।",
        "hindi": "वैशाख में प्यूंली जैसे फूल खिले, प्रत्येक पर्वत शिखर पीला हो गया।",
        "english": "In the month of Vaisakh, pyunli blossoms bloomed, turning every mountain ridge golden-yellow.",
        "linguistic_phenomena": ["calendar: बैसाख", "simile: प्यूंली-सी", "compound: डांडा-कांठा", "retroflex: ळ"]
    },
    {
        "garhwali": "मंगसीर का मैना मा कड़ाके की पाळा ठंड मा चस्सो-जसो पाणी जन प्ये।",
        "hindi": "मार्गशीर्ष के महीने में कड़ाके की पालेदार ठंड में बर्फ जैसा ठंडा पानी मत पियो।",
        "english": "In the month of Margashirsha amidst biting frost, do not drink ice-cold water.",
        "linguistic_phenomena": ["calendar: मंगसीर", "simile: चस्सो-जसो", "prohibitive: जन", "retroflex: ळ"]
    },
    {
        "garhwali": "एत्वार का दिन पूरा गौं मा खड़को-दड़को दावत ह्वे।",
        "hindi": "रविवार के दिन पूरे गाँव में बड़े खानपान की दावत हुई।",
        "english": "On Sunday, a grand community feast was hosted across the entire village.",
        "linguistic_phenomena": ["calendar: एत्वार", "compound: खड़को-दड़को"]
    },
    {
        "garhwali": "बुधबार का दिन नौनुन पाँच टका मा एक माणा ग्यूँ मोल ल्ही।",
        "hindi": "बुधवार के दिन लड़के ने पाँच टके में एक माणा गेहूँ खरीदा।",
        "english": "On Wednesday, the boy purchased one maana of wheat for five rupees.",
        "linguistic_phenomena": ["calendar: बुधबार", "currency: टका", "folk_measure: माणा", "ergative: -न"]
    },
    {
        "garhwali": "जेठ का मैना मा घाम मा दनका-दनकि जन करा, लू लगि जालि।",
        "hindi": "ज्येष्ठ के महीने में धूप में भागा-दौड़ी मत करो, लू लग जाएगी।",
        "english": "Do not scurry around in the scorching sun in the month of Jyeshtha, you will catch sunstroke.",
        "linguistic_phenomena": ["calendar: जेठ", "compound: दनका-दनकि", "prohibitive: जन"]
    },
    {
        "garhwali": "भादो का चौमास मा गदेरा उफान पर आंद, उख डुबकी जन लगा।",
        "hindi": "भाद्रपद के वर्षाकाल में नाले उफान पर आते हैं, वहाँ डुबकी मत लगाओ।",
        "english": "During the monsoon of Bhadrapada, mountain streams surge in spate; do not plunge in there.",
        "linguistic_phenomena": ["calendar: भादो/चौमास", "prohibitive: जन", "habitual_zero_copula: आंद"]
    },
    {
        "garhwali": "नौलडूया हार पहिनिक नौसा की ब्वारी सुघड़ दिखेंद।",
        "hindi": "नौ लड़ियों वाला हार पहनकर दूल्हे की पत्नी सुंदर दिखाई देती है।",
        "english": "Adorned with a nine-strand necklace, the bride of the groom looks lovely.",
        "linguistic_phenomena": ["numeral: नौलडूया", "lexicon: नौसा/ब्वारी", "habitual: दिखेंद"]
    },
    {
        "garhwali": "पंचप्रयाग मा अलकनंदा का संगम पर पितरों का श्राद्ध करदु।",
        "hindi": "पंचप्रयाग में अलकनंदा के संगम पर पूर्वजों का श्राद्ध करते हैं।",
        "english": "At the confluences of Panch Prayag on the Alaknanda, people perform ancestral memorial rites.",
        "linguistic_phenomena": ["pilgrimage: पंचप्रयाग", "habitual: करदु"]
    },
    {
        "garhwali": "कजिलि काठ बिटेन हलो बणौंद, निकज्जि झाड़ी बिटेन सिर्फ आगी बळदि।",
        "hindi": "उपयोगी लकड़ी से हल बनाते हैं, बेकार झाड़ियों से केवल आग जलती है।",
        "english": "Useful seasoned wood is fashioned into ploughs; useless brushwood serves only for fire.",
        "linguistic_phenomena": ["antonym: कजिलि/निकज्जि", "habitual_zero_copula: बणौंद/बळदि", "retroflex: ळ"]
    },
    {
        "garhwali": "लाटो मनखि चुप रैंद, पण बांठो मनखि सभा मा बात सुलझौंद।",
        "hindi": "नासमझ व्यक्ति चुप रहता है, लेकिन चतुर व्यक्ति सभा में बात सुलझाता है।",
        "english": "The simple-minded man stays silent, but the articulate man resolves matters in the council.",
        "linguistic_phenomena": ["antonym: लाटो/बांठो", "habitual_zero_copula: रैंद/सुलझौंद", "lexicon: मनखि"]
    },
    {
        "garhwali": "जाणकार बुबुजीन बोलि कि अपणा गाँव की भाषा कभै जन बिसरा।",
        "hindi": "विद्वान दादाजी ने कहा कि अपने गाँव की भाषा कभी मत भूलो।",
        "english": "The knowledgeable grandfather advised never to forget the language of one's native village.",
        "linguistic_phenomena": ["antonym: जाणकार/अजाण", "prohibitive: जन", "kinship: बुबु"]
    }
]

print(f"Total synthetic parallel sentences created: {len(parallel_data)}")

with open(OUTPUT_PARALLEL, "w", encoding="utf-8") as f:
    for item in parallel_data:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")
print(f"Written parallel pairs to: {OUTPUT_PARALLEL}")
