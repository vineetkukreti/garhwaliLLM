#!/usr/bin/env python3
"""
Comprehensive Linguistic Extractor for UOU Central Pahari (Garhwali) Textbooks:
- CGL-103 (गढ़वाली भाषा, व्याकरण एवं शब्दावली)
- CGL-104 (गढ़वाली लोक साहित्य एवं संस्कृति)

Outputs:
1. v4_preparation/linguistic_source_books/uou_cgl_extracted_vocab.jsonl
2. v4_preparation/linguistic_source_books/uou_cgl_proverbs_idioms.jsonl
"""

import os
import re
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CURRENT_DIR)
from kruti_dev_converter import kruti_to_unicode

CGL103_PATH = "/home/vineet/Downloads/garhwali-books-refernce/CGL-103.pdf"
CGL104_PATH = "/home/vineet/Downloads/garhwali-books-refernce/CGL-104.pdf"

OUTPUT_VOCAB_PATH = "/home/vineet/Desktop/Garhwali MT model/v4_preparation/linguistic_source_books/uou_cgl_extracted_vocab.jsonl"
OUTPUT_PROVERBS_PATH = "/home/vineet/Desktop/Garhwali MT model/v4_preparation/linguistic_source_books/uou_cgl_proverbs_idioms.jsonl"


def parse_xml_columns(pdf_path: str, start_page: int, end_page: int) -> list:
    """
    Parse multi-column table pages from PDF using pdftohtml -xml.
    Groups text boxes by column (X coordinate) and orders them top-to-bottom,
    reassembling multi-line definitions accurately.
    """
    cmd = ['pdftohtml', '-xml', '-stdout', '-f', str(start_page), '-l', str(end_page), pdf_path]
    xml_out = subprocess.check_output(cmd).decode('utf-8', errors='ignore')
    root = ET.fromstring(xml_out)

    raw_entries = []
    for page in root.findall('.//page'):
        texts = []
        for t in page.findall('.//text'):
            txt = ''.join(t.itertext()).strip()
            top = int(t.attrib.get('top', 0))
            left = int(t.attrib.get('left', 0))
            if top < 90 or top > 1050:  # Skip running headers and footers
                continue
            texts.append((left, top, txt))

        # Cluster text boxes into columns by left coordinate tolerance (within 65px)
        cols = {}
        for left, top, txt in texts:
            matched_col = None
            for c in cols:
                if abs(left - c) < 65:
                    matched_col = c
                    break
            if matched_col is None:
                matched_col = left
                cols[matched_col] = []
            cols[matched_col].append((top, txt))

        for c in sorted(cols.keys()):
            col_items = sorted(cols[c], key=lambda x: x[0])
            curr_entry = []
            for top, txt in col_items:
                if '&' in txt and not any(h in txt for h in ['lhth,y', 'bdkbZ', 'mÙkjk[k.M', 'mn~ns', 'izLrkouk']):
                    if curr_entry:
                        raw_entries.append(' '.join(curr_entry))
                        curr_entry = []
                    curr_entry.append(txt)
                elif curr_entry:
                    curr_entry.append(txt)
            if curr_entry:
                raw_entries.append(' '.join(curr_entry))

    return raw_entries


def extract_grammar_paradigms() -> list:
    """Extract case postpositions, pronouns, verbal inflection paradigms from CGL-103 Unit 2."""
    entries = []

    # 1. Authentic Garhwali Case System (विभक्ति एवं कारक)
    case_system = [
        {
            "category": "case_postposition",
            "case_name": "कर्ता कारक (Ergative / Nominative)",
            "case_postposition": "न / ले",
            "garhwali_markers": ["न", "ले", "-न"],
            "garhwali_example": "नौनान किताब बाँचलि।",
            "hindi_translation": "लड़के ने किताब पढ़ी।",
            "grammatical_notes": "Garhwali ergative marker '-न' attaches to the agent in transitive perfective/past tense. Preserves authentic Central Pahari ergativity.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "कर्म कारक (Accusative)",
            "case_postposition": "तैं / सणि / खुणि / कु / क",
            "garhwali_markers": ["तैं", "सणि", "खुणि", "कु", "क"],
            "garhwali_example": "ब्वे नौना तैं बुथ्यौणी च।",
            "hindi_translation": "माँ बच्चे को पुचकार रही है।",
            "grammatical_notes": "Accusative marked by तैं or सणि/खुणि for definite/animate patients.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "करण कारक (Instrumental)",
            "case_postposition": "न / से / सी / ती / ले",
            "garhwali_markers": ["न", "से", "सी", "ती", "ले"],
            "garhwali_example": "मिन दाथुलिन घास काटि।",
            "hindi_translation": "मैंने दराँती से घास काटी।",
            "grammatical_notes": "Instrumental suffix '-न' attaches to noun (दाथुलि -> दाथुलिन).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "सम्प्रदान कारक (Dative)",
            "case_postposition": "तैं / तईं / खुणि / क / कु",
            "garhwali_markers": ["तैं", "तईं", "खुणि", "क", "कु"],
            "garhwali_example": "वी खुणि किताब ल्यईं च।",
            "hindi_translation": "उसके लिए किताब लायी गई है।",
            "grammatical_notes": "Dative / Benefactive marked by खुणि / तैं / तईं.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "अपादान कारक (Ablative)",
            "case_postposition": "न / बिटि",
            "garhwali_markers": ["न", "बिटि"],
            "garhwali_example": "डाळा बिटि आम झड़्णा।",
            "hindi_translation": "पेड़ से आम गिरते हैं।",
            "grammatical_notes": "Source / Ablative marker 'बिटि' ('से').",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "सम्बन्ध कारक (Genitive / Possessive)",
            "case_postposition": "को / की / का / रो / री / रा एवं संश्लिष्ट रूप (Synthetic inflection)",
            "garhwali_markers": ["को", "की", "का", "रो", "री", "रा", "-ौ", "-्यू", "-ै"],
            "garhwali_example": "बुबौ कोट, धरत्यू दुख, भुलौ बस्ता, भाषौ इत्यास, दादीऽ खुच्यलि, मामै किताब",
            "hindi_translation": "पिता का कोट, धरती का दुख, छोटे भाई का बस्ता, भाषा का इतिहास, दादी की गोद, मामा की किताब",
            "grammatical_notes": "Unique Central Pahari synthetic genitive: masculine oblique -ौ (बुबौ, भुलौ, भाषौ), feminine oblique -ै (मामै), and abstract -्यू (धरत्यू).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "अधिकरण कारक (Locative)",
            "case_postposition": "पर / मा / मू / मंग / मथे / उन्द",
            "garhwali_markers": ["पर", "मा", "मू", "मंग", "मथे", "उन्द"],
            "garhwali_example": "सुप्पो झज्जा मा च।",
            "hindi_translation": "सूप छज्जे पर है।",
            "grammatical_notes": "Locative markers 'मा' (में), 'मथे' (ऊपर), 'उन्द' (अन्दर/नीचे), 'मंग'.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        },
        {
            "category": "case_postposition",
            "case_name": "सम्बोधन कारक (Vocative)",
            "case_postposition": "हे! / अला! / अली! / अजी! / रे!",
            "garhwali_markers": ["हे!", "अला!", "अली!", "अजी!", "रे!"],
            "garhwali_example": "अला! बरखा मा न भीज।",
            "hindi_translation": "अरे! बारिश में मत भीगना।",
            "grammatical_notes": "Garhwali vocative particles 'अला!' (male addressee), 'अली!' (female addressee).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-4-3 कारक)"
        }
    ]
    entries.extend(case_system)

    # 2. Pronouns (सर्वनाम)
    pronoun_data = [
        {
            "category": "pronoun_paradigm",
            "sub_category": "उत्तम पुरुष (First Person)",
            "forms": ["मैं", "मि", "मी", "हम", "हमु", "मेरो", "मेरि", "हमारो", "हमारि"],
            "garhwali_example": "मि चिट्ठी लिखन्दूं। हम कौथिग देखना होला।",
            "hindi_translation": "मैं पत्र लिखता हूँ। हम मेला देख रहे होंगे।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "मध्यम पुरुष (Second Person)",
            "forms": ["तु", "तुम", "तेरो", "तुम्हारो"],
            "garhwali_example": "तु वख जै करि। तुम क्या करणा छवां?",
            "hindi_translation": "तू वहाँ जाकर आना। आप क्या कर रहे हैं?",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "अन्य पुरुष (Third Person)",
            "forms": ["सु", "उ", "वु", "स्या", "वा", "सि"],
            "garhwali_example": "सु भोळ जालु। वा कूटणी च। सि जाणा न।",
            "hindi_translation": "वह कल जाएगा। वह कूट रही है। वे जा रहे हैं।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "निश्चयवाचक (Demonstrative Proximal/Distal)",
            "forms": ["सु", "सो", "स्यो", "सी", "सि", "स्ये", "स्या", "वा", "यु", "वो", "इ", "ई", "या", "यों", "यूं"],
            "garhwali_example": "यु मेरो डांगठ च।",
            "hindi_translation": "यह मेरा बैल है।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "अनिश्चयवाचक (Indefinite)",
            "forms": ["क्वी", "कुछ", "किछु"],
            "garhwali_example": "क्वै आणु च। किछु खा।",
            "hindi_translation": "कोई आ रहा है। कुछ खा लो।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "संबंधवाचक (Relative)",
            "forms": ["जु", "जो", "ज्वा", "जै", "जौन", "जीन"],
            "garhwali_example": "जैकु बाबु रिक्खन खायी सु काळा मूंडा देखी डरद।",
            "hindi_translation": "जिसके पिता को भालू ने खाया वह काले मुँह को देखकर डरता है।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "प्रश्नवाचक (Interrogative)",
            "forms": ["को", "क्व", "क्या", "क्वा", "कै", "कौ", "कैन"],
            "garhwali_example": "कैन बोलि? क्वी च वख?",
            "hindi_translation": "किसने कहा? क्या कोई है वहाँ?",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        },
        {
            "category": "pronoun_paradigm",
            "sub_category": "निजवाचक (Reflexive)",
            "forms": ["आपु", "अपणो", "अपणि", "अफ्रवी"],
            "garhwali_example": "अफ्रवी औतारू, अफ्रवी पुजारू।",
            "hindi_translation": "अपने आप ही अवतार, अपने आप ही पुजारी।",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-5 सर्वनाम)"
        }
    ]
    entries.extend(pronoun_data)

    # 3. Verbal Inflection & Tenses (क्रिया एवं काल)
    verb_tenses = [
        {
            "category": "verb_tense_aspect",
            "tense_name": "सामान्य वर्तमान (Simple Present / Habitual Zero-Copula)",
            "marker": "-द / -दि / -न्द",
            "garhwali_example": "घाम अछलेंद। बाळो खेलद। घस्यारि घास काट्दि। पन्येरि पाणी सार्दि।",
            "hindi_translation": "धूप खिलती है। बच्चा खेलता है। घास काटने वाली घास काटती है। पनिहारी पानी लाती है।",
            "grammatical_notes": "Authentic Central Pahari habitual zero-copula construction using -द (masculine singular), -दि (feminine singular), -न्द/-न्दा (plural). No overt auxiliary 'च/छ' required in habitual.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "पूर्ण वर्तमान (Present Perfect)",
            "marker": "-यूं च / लगै च",
            "garhwali_example": "डाकवान अयूं च। हळ्यान हाळ लगै च।",
            "hindi_translation": "डाकिया आया हुआ है। हलवाहे ने हल लगाया है।",
            "grammatical_notes": "Participle in -यूं + auxiliary च/छ.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "अपूर्ण वर्तमान (Present Continuous)",
            "marker": "-णू च / -णी च / -णा न",
            "garhwali_example": "वा कूटणी च। सि जाणा न। सु खाणू च। नौन्याळ पढ़णा न।",
            "hindi_translation": "वह कूट रही है। वे जा रहे हैं। वह खा रहा है। बच्चे पढ़ रहे हैं।",
            "grammatical_notes": "Incomplete present takes suffix -णू (masculine singular), -णी (feminine singular), -णा (plural) with auxiliary च/न.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "सामान्य भूत (Simple Past)",
            "marker": "-इ / -ग्याई / -गे",
            "garhwali_example": "मिन फिल्म देखि। सु स्कूल ग्याई।",
            "hindi_translation": "मैंने फिल्म देखी। वह स्कूल गया।",
            "grammatical_notes": "Ergative marker 'मिन' on agent; verb agrees in gender/number with object (देखि).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "पूर्ण भूत (Past Perfect)",
            "marker": "-ऐ छा / -चढ़ि छो",
            "garhwali_example": "पौणा ऐ छा। सु डाळा पर चढ़ि छो।",
            "hindi_translation": "मेहमान आए थे। वह पेड़ पर चढ़ा था।",
            "grammatical_notes": "Past auxiliary छो (masc sg), छा (masc pl), छि (fem sg).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "अपूर्ण भूत (Past Continuous)",
            "marker": "-णू छो / -णा छा",
            "garhwali_example": "द्यो बरखणू छो। हम खेलणा छा।",
            "hindi_translation": "बारिश हो रही थी। हम खेल रहे थे।",
            "grammatical_notes": "Continuous in past takes -णू छो / -णा छा.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "आसन्न भूत (Recent Past)",
            "marker": "-ऐलि / -ख्यालि",
            "garhwali_example": "वीन आग जगैलि। तुमुन गौं देख्यालि।",
            "hindi_translation": "उसने आग जलाई है। तुमने गाँव देखा होगा/है।",
            "grammatical_notes": "Recent past / evidential past forms.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "सामान्य भविष्यत् (Simple Future)",
            "marker": "-लो / -लु / -ला / -लि",
            "garhwali_example": "सु भोळ जालु। सि ब्याखुनि दां औला। बट्वो गौं मा रुकलो। कौथिगेर कौथिग देखला। नौनि भोळ सौर्याल जालि।",
            "hindi_translation": "वह कल जाएगा। वे शाम को आएँगे। राहगीर गाँव में रुकेगा। मेला देखने वाले मेला देखेंगे। लड़की कल ससुराल जाएगी।",
            "grammatical_notes": "Future suffixes: -लो/-लु (masc sg), -ला (masc pl), -लि (fem sg).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_tense_aspect",
            "tense_name": "सम्भाव्य एवं हेतुहेतुमद् भविष्यत् (Conditional / Contingent Future)",
            "marker": "-होलो त -ज्यौलो",
            "garhwali_example": "बीदो होलो त बजार ज्यौलो। भैजि दिल्ली जाला।",
            "hindi_translation": "समय मिला तो बाजार जाऊँगा। भैया दिल्ली जा सकते हैं।",
            "grammatical_notes": "Conditional construction using particle 'त'.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया - काल)"
        },
        {
            "category": "verb_morphology",
            "tense_name": "नामधातु क्रिया (Noun/Adjective-Derived Verbs)",
            "marker": "-यौण / -ण",
            "garhwali_example": "खुद -> खुदेणु, हात -> हत्याौण, झूठ -> झुट्यौण, भाप -> भप्यौण, लात -> लत्यौण, घाम -> घम्यौण, पाणी -> पण्याौण, ढुंगु -> ढुंग्यौण, धाद -> धद्यौण, माटु -> मट्यौण, खाड़ -> खड्याौण, जूता -> जुत्यौण, गांठु -> गंठ्यौण, पूजा -> पूजण, बाच -> बच्यौण, सोतिग -> सोतग्यौण, भाड़ -> भड़्यौण, सोद -> सोदण, मुतिग -> मुतग्यौण, गाज -> गज्यौण, घात -> घत्यौण",
            "hindi_translation": "याद करना, हथियाना, झुठलाना, भांपना, लतियाना, धूप सेंकना, पानी भरना, पत्थर मारना, आवाज़ लगाना, मिट्टी करना, गड्ढा करना, जूते मारना, गाँठ बाँधना, पूजा करना, बातचीत करना, छुआछूत मानना, भाड़ झोंकना, खोजना, पेशाब करना, गरजना, घात लगाना",
            "grammatical_notes": "Productive Central Pahari morphological derivation converting nominal stems into verbs using -यौण.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया)"
        },
        {
            "category": "verb_morphology",
            "tense_name": "प्रेरणार्थक क्रिया (Causatives)",
            "marker": "-औण (First Causative) / -वौण (Second Causative)",
            "garhwali_example": "भ्रौण / भरवौण, सिलौण / सिलवौण, न्हळौण / न्हळवौण, लिखौण / लिखवौण",
            "hindi_translation": "भरवाना, सिलवाना, नहलाना/नहलवाना, लिखवाना",
            "grammatical_notes": "First causative takes -औण, second causative takes -वौण.",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया)"
        },
        {
            "category": "verb_morphology",
            "tense_name": "पूर्वकालिक क्रिया (Conjunctive Participles)",
            "marker": "-क / -इक / -ीक",
            "garhwali_example": "वा खाणौ खैक बौण चलिगे। इस्कुल्या किताब पढ़ीक स्येगे।",
            "hindi_translation": "वह खाना खाकर जंगल चला गया। विद्यार्थी किताब पढ़कर सो गया।",
            "grammatical_notes": "Conjunctive participle suffix -क / -ीक (खा + ऐक = खैक, पढ़ + ईक = पढ़ीक).",
            "source": "CGL-103",
            "unit": "Unit 2: व्याकरण (2-7 क्रिया)"
        },
        {
            "category": "negation_and_prohibitive",
            "tense_name": "निषेधवाचक एवं मनाही (Negation and Prohibitive)",
            "marker": "जन / जनि (Prohibitive), नि / न / नी (Negative)",
            "garhwali_example": "अपणु चकोर क्वै जनि भकोर। अला! बरखा मा न भीज। वोन काम नि करि सकणु।",
            "hindi_translation": "अपनी वस्तु का कोई बेजा इस्तेमाल मत करे। अरे! बारिश में मत भीग। वह काम नहीं कर सका।",
            "grammatical_notes": "Strict adherence to authentic Garhwali prohibitive 'जन' / 'जनि' for negative imperative (Hindi 'मत'), and 'नि' / 'न' / 'नी' for negative indicative (Hindi 'नहीं').",
            "source": "CGL-103 & CGL-104",
            "unit": "Unit 2 & Unit 6"
        }
    ]
    entries.extend(verb_tenses)

    # 4. Phonological minimal pairs with Retroflex ळ (Unit 2: 2-3)
    retroflex_pairs = [
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "आलु", "meaning_l": "गीला, नम", "word_garhwali_retroflex": "आळु", "meaning_retroflex": "चैत्र मास में कन्या को मायके से भेजी गई सौगात"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "काली", "meaning_l": "दुर्गा का एक रूप", "word_garhwali_retroflex": "काळी", "meaning_retroflex": "काले रंग की"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "खल्याौण", "meaning_l": "खाली करना", "word_garhwali_retroflex": "खळ्यौण", "meaning_retroflex": "तालाब से पानी उलीचना"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "खाल", "meaning_l": "चमड़ा", "word_garhwali_retroflex": "खाळ", "meaning_retroflex": "तालाब"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "खोल", "meaning_l": "खोलने के लिए कहना", "word_garhwali_retroflex": "खोळ", "meaning_retroflex": "बाह्य आवरण"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "घोल", "meaning_l": "घोंसला", "word_garhwali_retroflex": "घोळ", "meaning_retroflex": "खोलो (आज्ञार्थक)"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "चलकण", "meaning_l": "चमकना", "word_garhwali_retroflex": "चळकण", "meaning_retroflex": "डरना, चौंकना"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "छाल", "meaning_l": "पेड़ की छाल", "word_garhwali_retroflex": "छाळ", "meaning_retroflex": "धो (आज्ञार्थक)"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "छाला", "meaning_l": "नदी का किनारा", "word_garhwali_retroflex": "छाळा", "meaning_retroflex": "फफोले"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "दिलाल", "meaning_l": "दे दे", "word_garhwali_retroflex": "दियाळ", "meaning_retroflex": "दानी, उदार"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "ढोल", "meaning_l": "एक वाद्ययंत्र", "word_garhwali_retroflex": "ढोळ", "meaning_retroflex": "डालो (आज्ञार्थक)"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "पिर्लु", "meaning_l": "बीजरहित कच्ची फली", "word_garhwali_retroflex": "पिर्तळु", "meaning_retroflex": "पीतल"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "बेल", "meaning_l": "बिल्व (बेलपत्र)", "word_garhwali_retroflex": "बेळ", "meaning_retroflex": "वेला, समय"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "भेल", "meaning_l": "छत्ता", "word_garhwali_retroflex": "भेळ", "meaning_retroflex": "पहाड़ की खड़ी ढलान"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "मोल", "meaning_l": "कीमत", "word_garhwali_retroflex": "मोळ", "meaning_retroflex": "गोबर"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "साल", "meaning_l": "वर्ष", "word_garhwali_retroflex": "साळ", "meaning_retroflex": "गोशाला"},
        {"category": "retroflex_minimal_pair", "word_garhwali_l": "सळकौण", "meaning_l": "निगलना", "word_garhwali_retroflex": "सलकौण", "meaning_retroflex": "पीटना"},
    ]
    for p in retroflex_pairs:
        p["source"] = "CGL-103"
        p["unit"] = "Unit 2: व्याकरण (2-3 वर्ण विचार - retroflex ळ phonology)"
        entries.append(p)

    return entries


def extract_unit3_vocab() -> list:
    """Extract Standard Practical Vocabulary from CGL-103 Unit 3 (Pages 37-45)."""
    raw_lines = parse_xml_columns(CGL103_PATH, 37, 45)
    entries = []

    for raw in raw_lines:
        conv = kruti_to_unicode(raw).strip()
        if '&' not in conv or len(conv) < 4:
            continue
        if any(bad in conv for bad in ['उद्देश्य', 'प्रस्तावना', 'इकाई', 'विश्ववि', 'मानक']):
            continue

        parts = conv.split('&', 1)
        h_part = parts[0].strip()
        g_part = parts[1].strip().strip('-')

        # Clean POS / gender tags
        h_pos_match = re.search(r'\(([^)]+)\)', h_part)
        pos_tag = h_pos_match.group(1) if h_pos_match else ""
        h_clean = re.sub(r'\([^)]*\)', '', h_part).strip()

        g_pos_match = re.search(r'\(([^)]+)\)', g_part)
        g_pos = g_pos_match.group(1) if g_pos_match else ""
        g_clean = re.sub(r'\([^)]*\)', '', g_part).strip()

        if not h_clean or not g_clean:
            continue

        pos_normalized = "noun"
        gender_normalized = "unknown"
        if "स्त्री" in pos_tag or "स्त्री" in g_pos:
            gender_normalized = "feminine"
            pos_normalized = "noun"
        elif "पु" in pos_tag or "पु" in g_pos:
            gender_normalized = "masculine"
            pos_normalized = "noun"
        elif "वि" in pos_tag:
            pos_normalized = "adjective"
        elif "क्रि.वि" in pos_tag or "फि्र.वि" in pos_tag:
            pos_normalized = "adverb"
        elif "क्रि" in pos_tag or "फि्र" in pos_tag:
            pos_normalized = "verb"
        elif "सर्व" in pos_tag:
            pos_normalized = "pronoun"
        elif "अ" in pos_tag:
            pos_normalized = "indeclinable"

        g_variants = [v.strip() for v in re.split(r'[,/@\]]', g_clean) if v.strip()]

        entry = {
            "category": "practical_vocabulary",
            "hindi": h_clean,
            "garhwali": g_clean,
            "garhwali_variants": g_variants,
            "pos": pos_normalized,
            "gender": gender_normalized,
            "raw_pos_tag": pos_tag or g_pos,
            "source": "CGL-103",
            "unit": "Unit 3: मानक व्यावहारिक शब्दावली (3-5)"
        }
        entries.append(entry)

    return entries


def extract_unit5_vocab() -> list:
    """Extract Classified Cultural Vocabulary from CGL-103 Unit 5 (Pages 62-73)."""
    raw_lines = parse_xml_columns(CGL103_PATH, 62, 73)
    entries = []

    domain_keywords = {
        "मकान": "architecture_house",
        "बर्तन": "utensils_household",
        "कृषि": "agriculture_tools",
        "जल": "hydrology_water",
        "लकड़ी": "wood_trees",
        "पत्थर": "stones_geology",
        "खेल": "games_childhood",
        "व्यवसाय": "folk_occupations",
        "दिन": "calendar_astronomy_time",
        "राशि": "calendar_astronomy_time",
        "नक्षत्र": "calendar_astronomy_time",
    }
    current_domain = "general_cultural"

    for raw in raw_lines:
        conv = kruti_to_unicode(raw).strip()
        if '&' not in conv or len(conv) < 4:
            continue
        # Skip intro text or objectives
        if any(bad in conv for bad in ['उद्देश्य', 'प्रस्तावना', 'इकाई', 'विश्ववि', 'अध्ययन के']):
            continue

        # Check domain switch
        for kw, dom in domain_keywords.items():
            if kw in conv[:30]:
                current_domain = dom
                break

        parts = conv.split('&', 1)
        term_part = parts[0].strip().replace("]", ",")
        desc_part = parts[1].strip().strip('-').replace("]", ",")

        if not term_part or not desc_part or len(term_part) > 40:
            continue

        variants = [t.strip() for t in re.split(r'[@/]', term_part) if t.strip()]

        entry = {
            "category": "classified_vocabulary",
            "domain": current_domain,
            "garhwali_term": term_part,
            "garhwali_variants": variants,
            "hindi_meaning_description": desc_part,
            "source": "CGL-103",
            "unit": "Unit 5: वर्गीकृत शब्दावली"
        }
        entries.append(entry)

    return entries


def extract_unit6_vocab() -> list:
    """Extract Special Sensory & Affective Vocabulary from CGL-103 Unit 6 (Pages 74-84)."""
    raw_lines = parse_xml_columns(CGL103_PATH, 75, 84)
    entries = []

    # First add crop field names (-वाड़ा) from intro:
    crop_fields = [
        {"garhwali": "साट्याड़ा", "hindi": "धान का खेत (साट्टी का खेत)", "domain": "agriculture_field_types"},
        {"garhwali": "मुंगर्याड़ा", "hindi": "मकई का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "गिंवाड़ा", "hindi": "गेहूं का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "अल्वाड़ा", "hindi": "आलू का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "मर्चवाड़ा", "hindi": "मिर्च का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "तिलवाड़ा", "hindi": "तिल का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "घर्याड़ा", "hindi": "सरसों का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "जवाड़ा", "hindi": "जौ का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "कोद्वाड़ा", "hindi": "मंडुवे / कोदे का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "लिखवाड़ा", "hindi": "गन्ने का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "गथवाड़ा", "hindi": "गहत का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "झंगर्याड़ा", "hindi": "झंगोरे का खेत", "domain": "agriculture_field_types"},
        {"garhwali": "तमाख्वाड़ा", "hindi": "तम्बाकू का खेत", "domain": "agriculture_field_types"},
    ]
    for cf in crop_fields:
        cf["category"] = "special_vocabulary"
        cf["source"] = "CGL-103"
        cf["unit"] = "Unit 6: विशिष्ट शब्दावली (6-1)"
        entries.append(cf)

    domain_keywords = {
        "अनुभूति": "affective_emotions",
        "ध्वनि": "onomatopoeia_sound",
        "गंध": "olfactory_smells",
        "स्पर्श": "tactile_touch",
        "स्वाद": "gustatory_taste",
        "समूह": "collective_nouns",
        "संख्या": "numerals_measurement",
    }
    current_domain = "sensory_affective_special"

    for raw in raw_lines:
        conv = kruti_to_unicode(raw).strip()
        if '&' not in conv or len(conv) < 4:
            continue
        if any(bad in conv for bad in ['उद्देश्य', 'प्रस्तावना', 'इकाई', 'विश्ववि', 'अध्ययन से', 'श्रमशील']):
            continue

        for kw, dom in domain_keywords.items():
            if kw in conv[:30]:
                current_domain = dom
                break

        parts = conv.split('&', 1)
        term_part = parts[0].strip().replace("]", ",")
        desc_part = parts[1].strip().strip('-').replace("]", ",")

        if not term_part or not desc_part or len(term_part) > 40:
            continue

        variants = [t.strip() for t in re.split(r'[,/@\]]', term_part) if t.strip()]

        entry = {
            "category": "special_vocabulary",
            "domain": current_domain,
            "garhwali_term": term_part,
            "garhwali_variants": variants,
            "hindi_meaning_description": desc_part,
            "source": "CGL-103",
            "unit": "Unit 6: विशिष्ट शब्दावली"
        }
        entries.append(entry)

    return entries


def extract_kinship_terms() -> list:
    """Systematic Central Pahari Kinship (नाते-रिश्ते) Lexicon from CGL-103 & CGL-104."""
    kinship_terms = [
        {"garhwali": "बुबा / बाबाजी", "hindi": "पिता / पिताजी", "english": "Father", "relation_type": "paternal_direct"},
        {"garhwali": "ब्वे / ब्वाजी / माताजी", "hindi": "माता / माँ", "english": "Mother", "relation_type": "maternal_direct"},
        {"garhwali": "दादू / दाजी", "hindi": "दादा / पिता के पिता", "english": "Paternal Grandfather", "relation_type": "grandparent"},
        {"garhwali": "दादी / बज्यै", "hindi": "दादी / पिता की माता", "english": "Paternal Grandmother", "relation_type": "grandparent"},
        {"garhwali": "नाना", "hindi": "नाना / माता के पिता", "english": "Maternal Grandfather", "relation_type": "grandparent"},
        {"garhwali": "नानी", "hindi": "नानी / माता की माता", "english": "Maternal Grandmother", "relation_type": "grandparent"},
        {"garhwali": "भैजि / भैजी / दादा", "hindi": "बड़ा भाई", "english": "Elder Brother", "relation_type": "sibling"},
        {"garhwali": "भुला / भुलू", "hindi": "छोटा भाई", "english": "Younger Brother", "relation_type": "sibling"},
        {"garhwali": "दीदी / जेठि बैंण", "hindi": "बड़ी बहन", "english": "Elder Sister", "relation_type": "sibling"},
        {"garhwali": "बैंण / भुलि", "hindi": "छोटी बहन", "english": "Younger Sister", "relation_type": "sibling"},
        {"garhwali": "नौना / न्वानु / लड़िक", "hindi": "बेटा / लड़का", "english": "Son / Boy", "relation_type": "offspring"},
        {"garhwali": "नौनि / न्वानि / ल्यड़िक", "hindi": "बेटी / लड़की", "english": "Daughter / Girl", "relation_type": "offspring"},
        {"garhwali": "काका / चाचा", "hindi": "चाचा / पिता का छोटा भाई", "english": "Paternal Uncle (Younger)", "relation_type": "paternal_uncle"},
        {"garhwali": "काकी / चाची", "hindi": "चाची / काका की पत्नी", "english": "Paternal Aunt", "relation_type": "paternal_aunt"},
        {"garhwali": "ताऊ / बड़बाबू", "hindi": "ताऊ / पिता का बड़ा भाई", "english": "Paternal Uncle (Elder)", "relation_type": "paternal_uncle"},
        {"garhwali": "ताई / बड़ब्वे", "hindi": "ताई / ताऊ की पत्नी", "english": "Elder Aunt", "relation_type": "paternal_aunt"},
        {"garhwali": "मामा", "hindi": "मामा / माता का भाई", "english": "Maternal Uncle", "relation_type": "maternal_uncle"},
        {"garhwali": "मामी", "hindi": "मामी / मामा की पत्नी", "english": "Maternal Aunt", "relation_type": "maternal_aunt"},
        {"garhwali": "फूफा / फूफू", "hindi": "फूफा / बुआ का पति", "english": "Uncle (Aunt's Husband)", "relation_type": "paternal_in_law"},
        {"garhwali": "फूफू / पिप्वी", "hindi": "बुआ / पिता की बहन", "english": "Paternal Aunt (Father's Sister)", "relation_type": "paternal_aunt"},
        {"garhwali": "मौसा", "hindi": "मौसा / मौसी का पति", "english": "Maternal Uncle (Mother's Sister's Husband)", "relation_type": "maternal_in_law"},
        {"garhwali": "मौसी / मासी", "hindi": "मौसी / माता की बहन", "english": "Maternal Aunt (Mother's Sister)", "relation_type": "maternal_aunt"},
        {"garhwali": "भणजो / भणजा", "hindi": "भांजा / बहन का बेटा", "english": "Nephew (Sister's Son)", "relation_type": "nephew_niece"},
        {"garhwali": "भणजि / भणजी", "hindi": "भांजी / बहन की बेटी", "english": "Niece (Sister's Daughter)", "relation_type": "nephew_niece"},
        {"garhwali": "भतीजो / भतीजा", "hindi": "भतीजा / भाई का बेटा", "english": "Nephew (Brother's Son)", "relation_type": "nephew_niece"},
        {"garhwali": "भतीजि / भतीजी", "hindi": "भतीजी / भाई की बेटी", "english": "Niece (Brother's Daughter)", "relation_type": "nephew_niece"},
        {"garhwali": "ससुर / सोरो", "hindi": "ससुर / जीवनसाथी के पिता", "english": "Father-in-law", "relation_type": "affinal"},
        {"garhwali": "सास / सास", "hindi": "सास / जीवनसाथी की माता", "english": "Mother-in-law", "relation_type": "affinal"},
        {"garhwali": "जेठ", "hindi": "जेठ / पति का बड़ा भाई", "english": "Brother-in-law (Husband's Elder Brother)", "relation_type": "affinal"},
        {"garhwali": "जेठाणी", "hindi": "जेठानी / जेठ की पत्नी", "english": "Sister-in-law (Elder Brother's Wife)", "relation_type": "affinal"},
        {"garhwali": "देवर / द्यूरो", "hindi": "देवर / पति का छोटा भाई", "english": "Brother-in-law (Husband's Younger Brother)", "relation_type": "affinal"},
        {"garhwali": "देवरानी", "hindi": "देवरानी / देवर की पत्नी", "english": "Sister-in-law (Devar's Wife)", "relation_type": "affinal"},
        {"garhwali": "ननद / नणद", "hindi": "ननद / पति की बहन", "english": "Sister-in-law (Husband's Sister)", "relation_type": "affinal"},
        {"garhwali": "नन्दोई", "hindi": "नन्दोई / ननद का पति", "english": "Brother-in-law (Nanad's Husband)", "relation_type": "affinal"},
        {"garhwali": "साळो / साला", "hindi": "साला / पत्नी का भाई", "english": "Brother-in-law (Wife's Brother)", "relation_type": "affinal"},
        {"garhwali": "साळि / साली", "hindi": "साली / पत्नी की बहन", "english": "Sister-in-law (Wife's Sister)", "relation_type": "affinal"},
        {"garhwali": "साढ़ू", "hindi": "साढ़ू / पत्नी की बहन का पति", "english": "Co-brother-in-law", "relation_type": "affinal"},
        {"garhwali": "जवांई / जवैं", "hindi": "दामाद / बेटी का पति", "english": "Son-in-law", "relation_type": "affinal"},
        {"garhwali": "ब्वारी / बुहारी", "hindi": "बहू / पुत्रवधू", "english": "Daughter-in-law", "relation_type": "affinal"},
        {"garhwali": "नाती", "hindi": "नाती / पोता", "english": "Grandson", "relation_type": "grandchild"},
        {"garhwali": "नातिन", "hindi": "नातिन / पोती", "english": "Granddaughter", "relation_type": "grandchild"},
        {"garhwali": "सौर्याल", "hindi": "ससुराल", "english": "In-laws' Home", "relation_type": "residence"},
        {"garhwali": "मैत / मायको", "hindi": "मायका / पीहर", "english": "Paternal/Maternal Home", "relation_type": "residence"},
    ]
    for kt in kinship_terms:
        kt["category"] = "kinship_lexicon"
        kt["source"] = "CGL-103_and_CGL-104"
        kt["unit"] = "Kinship Lexicon (नाते-रिश्ते)"
    return kinship_terms


def extract_proverbs_idioms_cgl104() -> list:
    """Extract Proverbs (पखाणा), Idioms (हबड़ा), and Riddles (आणा) from CGL-104 Unit 6."""
    cmd = ['pdftotext', '-layout', '-f', '86', '-l', '100', CGL104_PATH, '-']
    raw = subprocess.check_output(cmd).decode('utf-8', errors='ignore')
    conv = kruti_to_unicode(raw)

    entries = []
    current_sec = None

    for line in conv.split('\n'):
        l_str = line.strip()
        if not l_str:
            continue

        if '1-3-1' in l_str or 'समान भाव वाली' in l_str and 'लोकोक्तियाँ' in l_str:
            current_sec = '1-3-1'
            continue
        elif '1-3-2' in l_str or 'गढ़वाली लोकोक्तियाँ अर्थ सहित' in l_str:
            current_sec = '1-3-2'
            continue
        elif '1-4-1' in l_str or 'समान भाव वाले' in l_str and 'मुहावरे' in l_str:
            current_sec = '1-4-1'
            continue
        elif '1-4-2' in l_str or 'गढ़वाली मुहावरे अर्थ सहित' in l_str:
            current_sec = '1-4-2'
            continue
        elif '1-5' in l_str or 'पहेलियाँ' in l_str:
            current_sec = '1-5'
            continue
        elif '1-6' in l_str or 'सारांश' in l_str:
            current_sec = None
            break

        # Filter running headers
        if re.search(r'^(?:उत्तराखण्ड|उत्तराखंड|सीजीएल|\d+$)', l_str):
            continue

        # Normalize internal '&' in compound words (e.g. अपना&अपना -> अपना-अपना)
        line_norm = line
        while re.search(r'([^\s&]+)&([^\s&]+)', line_norm):
            line_norm = re.sub(r'([^\s&]+)&([^\s&]+)', r'\1-\2', line_norm)

        if current_sec == '1-3-1' and '&' in line_norm:
            parts = [p.strip().strip('-').replace(']', ',') for p in line_norm.split('&', 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                # Note linguistic features
                notes = []
                if "टका" in parts[0] or "टका" in parts[1]:
                    notes.append("Pahari currency 'टका'")
                if "जन" in parts[1] or "जनि" in parts[1]:
                    notes.append("Prohibitive 'जन/जनि'")
                if "ळ" in parts[1]:
                    notes.append("Retroflex 'ळ'")
                if re.search(r'[ददिन्द]\b', parts[1]):
                    notes.append("Habitual zero-copula '-द/-दि'")
                if "न" in parts[1] or "ले" in parts[1]:
                    notes.append("Ergative / instrumental marking")

                entry = {
                    "type": "proverb",
                    "subtype": "parallel_hindi_garhwali",
                    "term_type": "पखाणा / औखाण",
                    "hindi_proverb": parts[0],
                    "garhwali_proverb": parts[1],
                    "linguistic_notes": ", ".join(notes) if notes else "Authentic Central Pahari proverb",
                    "source": "CGL-104",
                    "unit": "Unit 6: लोकोक्तियाँ, मुहावरे एवं पहेलियाँ (1-3-1)"
                }
                entries.append(entry)

        elif current_sec == '1-3-2' and '&' in line_norm:
            parts = [p.strip().strip('-').replace(']', ',') for p in line_norm.split('&', 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                notes = []
                if "टका" in parts[0] or "टका" in parts[1]:
                    notes.append("Pahari currency 'टका'")
                if "जन" in parts[0] or "जनि" in parts[0]:
                    notes.append("Prohibitive 'जन/जनि'")
                if "ळ" in parts[0]:
                    notes.append("Retroflex 'ळ'")
                if re.search(r'[ददिन्द]\b', parts[0]):
                    notes.append("Habitual zero-copula '-द/-दि'")
                if "न" in parts[0]:
                    notes.append("Ergative '-न'")

                entry = {
                    "type": "proverb",
                    "subtype": "explained_garhwali_proverb",
                    "term_type": "पखाणा / औखाण",
                    "garhwali_proverb": parts[0],
                    "meaning_hindi": parts[1],
                    "linguistic_notes": ", ".join(notes) if notes else "Authentic Central Pahari proverb with folk exposition",
                    "source": "CGL-104",
                    "unit": "Unit 6: लोकोक्तियाँ, मुहावरे एवं पहेलियाँ (1-3-2)"
                }
                entries.append(entry)

        elif current_sec == '1-4-1' and '&' in line_norm:
            parts = [p.strip().strip('-').replace(']', ',') for p in line_norm.split('&', 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                entry = {
                    "type": "idiom",
                    "subtype": "parallel_hindi_garhwali",
                    "term_type": "हबड़ा / मुहावरा",
                    "hindi_idiom": parts[0],
                    "garhwali_idiom": parts[1],
                    "source": "CGL-104",
                    "unit": "Unit 6: लोकोक्तियाँ, मुहावरे एवं पहेलियाँ (1-4-1)"
                }
                entries.append(entry)

        elif current_sec == '1-4-2' and '&' in line_norm:
            parts = [p.strip().strip('-').replace(']', ',') for p in line_norm.split('&', 1)]
            if len(parts) == 2 and parts[0] and parts[1]:
                entry = {
                    "type": "idiom",
                    "subtype": "explained_garhwali_idiom",
                    "term_type": "हबड़ा / मुहावरा",
                    "garhwali_idiom": parts[0],
                    "meaning_hindi": parts[1],
                    "source": "CGL-104",
                    "unit": "Unit 6: लोकोक्तियाँ, मुहावरे एवं पहेलियाँ (1-4-2)"
                }
                entries.append(entry)

        elif current_sec == '1-5':
            m = re.search(r'([^(]+)\s*\(([^)]+)\)', line_norm)
            if m and not 'उत्तरा' in l_str:
                riddle = m.group(1).strip('• -').replace(']', ',')
                sol = m.group(2).strip()
                if len(riddle) > 4:
                    entry = {
                        "type": "riddle",
                        "term_type": "आणा / भ्वींणा",
                        "garhwali_riddle": riddle,
                        "solution": sol,
                        "source": "CGL-104",
                        "unit": "Unit 6: लोकोक्तियाँ, मुहावरे एवं पहेलियाँ (1-5)"
                    }
                    entries.append(entry)

    return entries


def main():
    print("=================================================================")
    print("UOU Central Pahari (Garhwali) Linguistic Data Extraction Pipeline")
    print("=================================================================")

    # 1. Grammar paradigms (CGL-103 Unit 2)
    grammar_entries = extract_grammar_paradigms()
    print(f"[+] Grammar Paradigms & Retroflex Minimal Pairs: {len(grammar_entries)} entries")

    # 2. Practical Vocabulary (CGL-103 Unit 3)
    u3_entries = extract_unit3_vocab()
    print(f"[+] Standard Practical Vocabulary (Unit 3):        {len(u3_entries)} entries")

    # 3. Classified Cultural Vocabulary (CGL-103 Unit 5)
    u5_entries = extract_unit5_vocab()
    print(f"[+] Classified Cultural Vocabulary (Unit 5):       {len(u5_entries)} entries")

    # 4. Special Sensory & Affective Vocabulary (CGL-103 Unit 6)
    u6_entries = extract_unit6_vocab()
    print(f"[+] Special Sensory / Affective Lexicon (Unit 6):   {len(u6_entries)} entries")

    # 5. Kinship Terms (नाते-रिश्ते)
    kinship_entries = extract_kinship_terms()
    print(f"[+] Kinship Lexicon:                                {len(kinship_entries)} entries")

    # Combine vocabulary & grammar
    total_vocab = grammar_entries + u3_entries + u5_entries + u6_entries + kinship_entries

    os.makedirs(os.path.dirname(OUTPUT_VOCAB_PATH), exist_ok=True)
    with open(OUTPUT_VOCAB_PATH, 'w', encoding='utf-8') as f:
        for item in total_vocab:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    print(f"\n[*] Successfully written {len(total_vocab)} structured entries to:\n    {OUTPUT_VOCAB_PATH}")

    # 6. Proverbs, Idioms, Riddles (CGL-104 Unit 6)
    proverb_idiom_entries = extract_proverbs_idioms_cgl104()
    p_count = sum(1 for x in proverb_idiom_entries if x['type'] == 'proverb')
    i_count = sum(1 for x in proverb_idiom_entries if x['type'] == 'idiom')
    r_count = sum(1 for x in proverb_idiom_entries if x['type'] == 'riddle')
    print(f"\n[+] Proverbs (पखाणा):                               {p_count} entries")
    print(f"[+] Idioms (हबड़ा):                                 {i_count} entries")
    print(f"[+] Riddles (आणा / भ्वींणा):                         {r_count} entries")
    print(f"[+] Total Proverbs & Idioms:                       {len(proverb_idiom_entries)} entries")

    with open(OUTPUT_PROVERBS_PATH, 'w', encoding='utf-8') as f:
        for item in proverb_idiom_entries:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    print(f"[*] Successfully written {len(proverb_idiom_entries)} structured entries to:\n    {OUTPUT_PROVERBS_PATH}")


if __name__ == '__main__':
    main()
