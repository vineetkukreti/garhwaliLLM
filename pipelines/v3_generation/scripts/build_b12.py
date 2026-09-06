#!/usr/bin/env python3
"""Generator script for V3 Batch B-12.
Regenerates data/staging/v3_candidates/B-12.raw.json with validated data.
"""

import json
from pathlib import Path

RECORDS = [
  {
    "id": "V3-B12-00001",
    "hindi_devanagari": "क्या सुनीता ऋषिकेश के सरकारी अस्पताल में नया प्रमाण पत्र बनवाएगी?",
    "garhwali_devanagari": "क्य सुनीता ऋषिकेश का सरकारी अस्पताल मा नौ परमान पत्तर बणौलि?",
    "garhwali_roman": "kya sunītā ṛṣhīkesh kā sarakārī aspatāl mā nau paramān pattar baṇouli?",
    "pronunciation": "kya su-ni-ta ri-shi-kesh ka sar-ka-ri as-pa-tal ma nau par-man pat-tar ban-ou-li",
    "gloss": "क्य=क्या | सुनीता=सुनीता | ऋषिकेश=ऋषिकेश | का=के | सरकारी=सरकारी | अस्पताल=अस्पताल | मा=में | नौ=नया | परमान पत्तर=प्रमाण पत्र | बणौलि=बनवाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00002",
    "hindi_devanagari": "बबीता गंगोत्री के डाकघर से अपनी पेंशन का पैसा कब निकालेगी?",
    "garhwali_devanagari": "बबीता गंगोत्री का डाकघर बटि अपणि पेंशन कु रुप्या कब कडल़ि?",
    "garhwali_roman": "babītā gaṅgotrī kā ḍākaghar baṭi apṇi peṃśan ku rupyā kab kaḍaḷi?",
    "pronunciation": "ba-bi-ta gan-go-tri ka dak-ghar ba-ti ap-ni pen-shan ku rup-ya kab kad-li",
    "gloss": "बबीता=बबीता | गंगोत्री=गंगोत्री | का=के | डाकघर=डाकघर | बटि=से | अपणि=अपनी | पेंशन=पेंशन | कु=का | रुप्या=पैसा | कब=कब | कडल़ि=निकालेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00003",
    "hindi_devanagari": "ममता केदारनाथ के विकास खंड कार्यालय में अपना आवेदन पत्र कब जमा करेगी?",
    "garhwali_devanagari": "ममता केदारनाथ का बिकास खंड दफ्तर मा अपणो आवेदन कब जमा करलि?",
    "garhwali_roman": "mamatā kedāranāth kā bikās khaṇḍ daphtar mā apṇo āvedan kab jamā karali?",
    "pronunciation": "mam-ta ke-dar-nath ka bi-kas khand daf-tar ma ap-no a-ve-dan kab ja-ma kar-li",
    "gloss": "ममता=ममता | केदारनाथ=केदारनाथ | का=के | बिकास खंड=विकास खंड | दफ्तर=कार्यालय | मा=में | अपणो=अपना | आवेदन=आवेदन पत्र | कब=कब | जमा करलि=जमा करेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00004",
    "hindi_devanagari": "नेगी जी की बेटी गीता सरकारी योजना का फॉर्म भरने तहसील कब जाएगी?",
    "garhwali_devanagari": "नेगी की नौनि गीता सरकारी योजना कु फार्म भरणा तहसील कब जौलि?",
    "garhwali_roman": "negī kī nauni gītā sarakārī yojanā ku phārm bharaṇā tahasīl kab jauli?",
    "pronunciation": "ne-gi ki nau-ni gi-ta sar-ka-ri yoj-na ku farm bhar-na tah-sil kab jau-li",
    "gloss": "नेगी=नेगी | की=की | नौनि=बेटी | गीता=गीता | सरकारी=सरकारी | योजना=योजना | कु=का | फार्म भरणा=फॉर्म भरने | तहसील=तहसील | कब=कब | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00005",
    "hindi_devanagari": "रेखा ग्राम पंचायत की खुली बैठक में पानी की समस्या कब उठाएगी?",
    "garhwali_devanagari": "रेखा ग्राम पंचायत की खुली बैठक मा पाणी की समस्या कब उठौलि?",
    "garhwali_roman": "rekhā grām pañchāyat kī khulī baiṭhak mā pāṇī kī samasyā kab uṭhouli?",
    "pronunciation": "re-kha gram pan-cha-yat ki khu-li bai-thak ma pa-ni ki sa-mas-ya kab uth-ou-li",
    "gloss": "रेखा=रेखा | ग्राम पंचायत=ग्राम पंचायत | की=की | खुली बैठक=खुली बैठक | मा=में | पाणी=पानी | की=की | समस्या=समस्या | कब=कब | उठौलि=उठाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00006",
    "hindi_devanagari": "क्या कमला देवी ब्लॉक कार्यालय में राशन कार्ड का नवीनीकरण कराएगी?",
    "garhwali_devanagari": "क्य कमला देवी ब्लाक दफ्तर मा राशन कार्ड कु नवीनीकरण करौलि?",
    "garhwali_roman": "kya kamalā devī blāk daphtar mā rāshan kārḍ ku navīnīkaraṇ karouli?",
    "pronunciation": "kya kam-la de-vi blak daf-tar ma ra-shan kard ku na-vi-ni-ka-ran kar-ou-li",
    "gloss": "क्य=क्या | कमला=कमला | देवी=देवी | ब्लाक=ब्लॉक | दफ्तर=कार्यालय | मा=में | राशन कार्ड=राशन कार्ड | कु=का | नवीनीकरण=नवीनीकरण | करौलि=कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00007",
    "hindi_devanagari": "महिला पटवारी सुनीता तहसील में नए सीढ़ीदार खेत की नाप कब करेगी?",
    "garhwali_devanagari": "महिला पटवारी सुनीता तहसील मा नौ सारि की नाप कब करलि?",
    "garhwali_roman": "mahilā paṭavārī sunītā tahasīl mā nau sāri kī nāp kab karali?",
    "pronunciation": "ma-hi-la pat-wa-ri su-ni-ta tah-sil ma nau sa-ri ki nap kab kar-li",
    "gloss": "महिला=महिला | पटवारी=पटवारी | सुनीता=सुनीता | तहसील=तहसील | मा=में | नौ=नए | सारि=सीढ़ीदार खेत | की=की | नाप=नाप | कब=कब | करलि=करेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00008",
    "hindi_devanagari": "क्या बबीता कल ग्राम विकास अधिकारी से सड़क निर्माण के लिए मिलेगी?",
    "garhwali_devanagari": "क्य बबीता भोल ग्राम विकास अधिकारी दगड़ि सड़क बणाणा खुणि मिललि?",
    "garhwali_roman": "kya babītā bhol grām vikās adhikārī dagaṛi saṛak baṇāṇā khuṇi milali?",
    "pronunciation": "kya ba-bi-ta bhol gram vi-kas adhi-ka-ri dag-di sa-dak ban-a-na khu-ni mil-li",
    "gloss": "क्य=क्या | बबीता=बबीता | भोल=कल | ग्राम विकास अधिकारी=ग्राम विकास अधिकारी | दगड़ि=से | सड़क बणाणा=सड़क निर्माण | खुणि=के लिए | मिललि=मिलेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00009",
    "hindi_devanagari": "प्रधान ममता गाँव के सरकारी स्कूल में नया पुस्तकालय कब बनवाएगी?",
    "garhwali_devanagari": "प्रधान ममता गौं का सरकारी स्कूल मा नौ पुस्तकालय कब बणौलि?",
    "garhwali_roman": "pradhān mamatā gau~ kā sarakārī skūl mā nau pustakālay kab baṇouli?",
    "pronunciation": "pradh-an mam-ta gaun ka sar-ka-ri skul ma nau pus-ta-ka-lay kab ban-ou-li",
    "gloss": "प्रधान=प्रधान | ममता=ममता | गौं=गाँव | का=के | सरकारी=सरकारी | स्कूल=स्कूल | मा=में | नौ=नया | पुस्तकालय=पुस्तकालय | कब=कब | बणौलि=बनवाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00010",
    "hindi_devanagari": "गीता अपने बुबा के साथ मतदाता पहचान पत्र बनवाने कचहरी कब जाएगी?",
    "garhwali_devanagari": "गीता अपणा बुबा दगड़ि वोटर आइडी बणाणा कचहरी कब जौलि?",
    "garhwali_roman": "gītā apṇā bubā dagaṛi voṭar āīḍī baṇāṇā kachaharī kab jauli?",
    "pronunciation": "gi-ta ap-na bu-ba dag-di vo-tar i-di ban-a-na ka-chah-ri kab jau-li",
    "gloss": "गीता=गीता | अपणा=अपने | बुबा=बुबा | दगड़ि=के साथ | वोटर आइडी बणाणा=मतदाता पहचान पत्र बनवाने | कचहरी=कचहरी | कब=कब | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00011",
    "hindi_devanagari": "रेखा अपनी ब्वै के इलाज के लिए सरकारी स्वास्थ्य केंद्र कब जाएगी?",
    "garhwali_devanagari": "रेखा अपणि ब्वै का इलाज खुणि सरकारी अस्पताल कब जौलि?",
    "garhwali_roman": "rekhā apṇi bwai kā ilāj khuṇi sarakārī aspatāl kab jauli?",
    "pronunciation": "re-kha ap-ni bwai ka i-laj khu-ni sar-ka-ri as-pa-tal kab jau-li",
    "gloss": "रेखा=रेखा | अपणि=अपनी | ब्वै=माँ | का=के | इलाज=इलाज | खुणि=के लिए | सरकारी=सरकारी | अस्पताल=स्वास्थ्य केंद्र | कब=कब | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00012",
    "hindi_devanagari": "दादी जी गाँव के पंचायत भवन में आधार कार्ड कब सुधरवाएंगी?",
    "garhwali_devanagari": "दादी जी गौं का पंचायत भवन मा आधार कार्ड कब सुधरौँला?",
    "garhwali_roman": "dādī jī gau~ kā pañchāyat bhavan mā ādhār kārḍ kab sudharou~lā?",
    "pronunciation": "da-di ji gaun ka pan-cha-yat bha-van ma a-dhar kard kab sudh-roun-la",
    "gloss": "दादी=दादी | जी=जी | गौं=गाँव | का=के | पंचायत भवन=पंचायत भवन | मा=में | आधार कार्ड=आधार कार्ड | कब=कब | सुधरौँला=सुधरवाएंगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "aap",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00013",
    "hindi_devanagari": "क्या नातिन स्कूल में छात्रवृत्ति का नया फॉर्म समय पर भरेगी?",
    "garhwali_devanagari": "क्य नातींण स्कूल मा बजीफा कु नौ फार्म समै पर भरलि?",
    "garhwali_roman": "kya nātīṃṇ skūl mā bajīphā ku nau phārm samai par bharali?",
    "pronunciation": "kya na-tin-an skul ma ba-ji-pha ku nau farm sa-mai par bhar-li",
    "gloss": "क्य=क्या | नातींण=नातिन | स्कूल=स्कूल | मा=में | बजीफा=छात्रवृत्ति | कु=का | नौ=नया | फार्म=फॉर्म | समै पर=समय पर | भरलि=भरेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00014",
    "hindi_devanagari": "क्या विवाहिता महिला सरकारी रोजगार गारंटी योजना में काम करेगी?",
    "garhwali_devanagari": "क्य महिला सरकारी रोजगार गारंटी मा काम करलि?",
    "garhwali_roman": "kya mahilā sarakārī rojāgār gāraṃṭī mā kām karali?",
    "pronunciation": "kya ma-hi-la sar-ka-ri roj-gar ga-ran-ti ma kam kar-li",
    "gloss": "क्य=क्या | महिला=महिला | सरकारी=सरकारी | रोजगार गारंटी=रोजगार गारंटी | मा=में | काम करलि=काम करेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00015",
    "hindi_devanagari": "क्या होशियार छात्रा सरकारी प्रतियोगी परीक्षा के लिए सामान्य ज्ञान पढ़ेगी?",
    "garhwali_devanagari": "क्य छात्रि सरकारी परीक्षा खातिर सामान्य गियान पढ़लि?",
    "garhwali_roman": "kya chhātri sarakārī parīkṣhā khātir sāmānya giyān paṛhali?",
    "pronunciation": "kya chhat-ri sar-ka-ri pa-rik-sha kha-tir sa-man-ya gi-yan padh-li",
    "gloss": "क्य=क्या | छात्रि=छात्रा | सरकारी=सरकारी | परीक्षा=प्रतियोगी परीक्षा | खातिर=के लिए | सामान्य गियान=सामान्य ज्ञान | पढ़लि=पढ़ेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00016",
    "hindi_devanagari": "महिला कर्मचारी सरकारी रजिस्टर में नागरिकों के नाम कब लिखेगी?",
    "garhwali_devanagari": "महिला कर्मचारी सरकारी रजिस्टर मा मनख्यों का नौ कब लेखलि?",
    "garhwali_roman": "mahilā karamachārī sarakārī rajisṭar mā manakhyõ kā nau kab lekhalī?",
    "pronunciation": "ma-hi-la kar-ma-cha-ri sar-ka-ri ra-jis-tar ma man-khyon ka nau kab lekh-li",
    "gloss": "महिला=महिला | कर्मचारी=कर्मचारी | सरकारी=सरकारी | रजिस्टर=रजिस्टर | मा=में | मनख्यों=नागरिकों | का=के | नौ=नाम | कब=कब | लेखलि=लिखेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00017",
    "hindi_devanagari": "क्या सुनीता ऋषिकेश नगर निगम में जल कर जमा करने जाएगी?",
    "garhwali_devanagari": "क्य सुनीता ऋषिकेश नगर निगम मा पाणी कु टैक्स भरणा जौलि?",
    "garhwali_roman": "kya sunītā ṛṣhīkesh nagar nigam mā pāṇī ku ṭaiks bharaṇā jauli?",
    "pronunciation": "kya su-ni-ta ri-shi-kesh na-gar ni-gam ma pa-ni ku tax bhar-na jau-li",
    "gloss": "क्य=क्या | सुनीता=सुनीता | ऋषिकेश=ऋषिकेश | नगर निगम=नगर निगम | मा=में | पाणी कु टैक्स=जल कर | भरणा=जमा करने | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00018",
    "hindi_devanagari": "क्या बबीता गंगोत्री के तहसील परिसर में नए नियम की प्रति लेगी?",
    "garhwali_devanagari": "क्य बबीता गंगोत्री का तहसील मा नौ नियम की नकल ल्हेलि?",
    "garhwali_roman": "kya babītā gaṅgotrī kā tahasīl mā nau niyam kī nakal lhaili?",
    "pronunciation": "kya ba-bi-ta gan-go-tri ka tah-sil ma nau ni-yam ki na-kal lhai-li",
    "gloss": "क्य=क्या | बबीता=बबीता | गंगोत्री=गंगोत्री | का=के | तहसील=तहसील | मा=में | नौ=नए | नियम=नियम | की=की | नकल=प्रति | ल्हेलि=लेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00019",
    "hindi_devanagari": "ममता केदारनाथ के आपदा प्रबंधन केंद्र में अपनी शिकायत कब दर्ज कराएगी?",
    "garhwali_devanagari": "ममता केदारनाथ का आपदा केंद्र मा अपणि शिकायत कब लिखाउलि?",
    "garhwali_roman": "mamatā kedāranāth kā āpadā kendra mā apṇi shikāyat kab likhāuli?",
    "pronunciation": "mam-ta ke-dar-nath ka ap-da ken-dra ma ap-ni shi-ka-yat kab li-khau-li",
    "gloss": "ममता=ममता | केदारनाथ=केदारनाथ | का=के | आपदा केंद्र=आपदा प्रबंधन केंद्र | मा=में | अपणि=अपनी | शिकायत=शिकायत | कब=कब | लिखाउलि=दर्ज कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00020",
    "hindi_devanagari": "नेगी परिवार की बहू गीता महिला समूह की बैठक में कब बोलेगी?",
    "garhwali_devanagari": "नेगी घराणा की ब्वारी गीता महिला मंगल दल की बैठक मा कब बोललि?",
    "garhwali_roman": "negī gharāṇā kī bwārī gītā mahilā maṅgal dal kī baiṭhak mā kab bolalī?",
    "pronunciation": "ne-gi gha-ra-na ki bwa-ri gi-ta ma-hi-la man-gal dal ki bai-thak ma kab bol-li",
    "gloss": "नेगी=नेगी | घराणा=परिवार | की=की | ब्वारी=बहू | गीता=गीता | महिला मंगल दल=महिला समूह | की=की | बैठक=बैठक | मा=में | कब=कब | बोललि=बोलेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00021",
    "hindi_devanagari": "क्या रेखा सरकारी जल संस्थान से नल का नया कनेक्शन लेगी?",
    "garhwali_devanagari": "क्य रेखा जल संस्थान बटि धारा कु नौ कनेक्शन ल्हेलि?",
    "garhwali_roman": "kya rekhā jal saṃsthān baṭi dhārā ku nau kanekśan lhaili?",
    "pronunciation": "kya re-kha jal san-sthan ba-ti dha-ra ku nau co-nnec-tion lhai-li",
    "gloss": "क्य=क्या | रेखा=रेखा | जल संस्थान=जल संस्थान | बटि=से | धारा=नल | कु=का | नौ=नया | कनेक्शन=कनेक्शन | ल्हेलि=लेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00022",
    "hindi_devanagari": "कमला गाँव के प्राथमिक स्वास्थ्य केंद्र में टीकाकरण कराने कब जाएगी?",
    "garhwali_devanagari": "कमला गौं का सरकारी अस्पताल मा टीका लगाणा कब जौलि?",
    "garhwali_roman": "kamalā gau~ kā sarakārī aspatāl mā ṭīkā lagāṇā kab jauli?",
    "pronunciation": "kam-la gaun ka sar-ka-ri as-pa-tal ma ti-ka la-ga-na kab jau-li",
    "gloss": "कमला=कमला | गौं=गाँव | का=के | सरकारी अस्पताल=प्राथमिक स्वास्थ्य केंद्र | मा=में | टीका लगाणा=टीकाकरण कराने | कब=कब | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00023",
    "hindi_devanagari": "महिला सरपंच सुनीता गाँव के सार्वजनिक रास्ते की मरम्मत कब कराएगी?",
    "garhwali_devanagari": "महिला सरपंच सुनीता गौं की गैल की मरम्मत कब करौलि?",
    "garhwali_roman": "mahilā sarapañch sunītā gau~ kī gail kī marammat kab karouli?",
    "pronunciation": "ma-hi-la sar-panch su-ni-ta gaun ki gail ki ma-ram-mat kab kar-ou-li",
    "gloss": "महिला=महिला | सरपंच=सरपंच | सुनीता=सुनीता | गौं=गाँव | की=के | गैल=सार्वजनिक रास्ते | की=की | मरम्मत=मरम्मत | कब=कब | करौलि=कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00024",
    "hindi_devanagari": "क्या बबीता बिजली विभाग के दफ्तर में भारी बिल कम कराएगी?",
    "garhwali_devanagari": "क्य बबीता बिजली दफ्तर मा भारू बिल घटौलि?",
    "garhwali_roman": "kya babītā bijalī daphtar mā bhārū bil ghaṭouli?",
    "pronunciation": "kya ba-bi-ta bij-li daf-tar ma bha-ru bil gha-tou-li",
    "gloss": "क्य=क्या | बबीता=बबीता | बिजली दफ्तर=बिजली विभाग के दफ्तर | मा=में | भारू=भारी | बिल=बिल | घटौलि=कम कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00025",
    "hindi_devanagari": "ममता कृषि विज्ञान केंद्र से उन्नत बीज और खाद कब लाएगी?",
    "garhwali_devanagari": "ममता कृषि केंद्र बटि नौ बी अर खाद कब लाळि?",
    "garhwali_roman": "mamatā kṛṣhi kendra baṭi nau bī ar khād kab lāḷi?",
    "pronunciation": "mam-ta kri-shi ken-dra ba-ti nau bi ar khad kab la-li",
    "gloss": "ममता=ममता | कृषि केंद्र=कृषि विज्ञान केंद्र | बटि=से | नौ=उन्नत | बी=बीज | अर=और | खाद=खाद | कब=कब | लाळि=लाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00026",
    "hindi_devanagari": "गीता समाज कल्याण विभाग से विधवा पेंशन की जांच कब कराएगी?",
    "garhwali_devanagari": "गीता समाज कल्याण विभाग बटि पेंशन की जांच कब करौलि?",
    "garhwali_roman": "gītā samāj kalyāṇ vibhāg baṭi peṃśan kī jāñch kab karouli?",
    "pronunciation": "gi-ta sa-maj kal-yan vi-bhag ba-ti pen-shan ki janch kab kar-ou-li",
    "gloss": "गीता=गीता | समाज कल्याण विभाग=समाज कल्याण विभाग | बटि=से | पेंशन=विधवा पेंशन | की=की | जांच=जांच | कब=कब | करौलि=कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00027",
    "hindi_devanagari": "क्या रेखा सरकारी बैंक की शाखा में अपना बचत खाता खोलेगी?",
    "garhwali_devanagari": "क्य रेखा सरकारी बैंक मा अपणो बचत खातो खोललि?",
    "garhwali_roman": "kya rekhā sarakārī baiṅk mā apṇo bachat khāto kholali?",
    "pronunciation": "kya re-kha sar-ka-ri baink ma ap-no ba-chat kha-to khol-li",
    "gloss": "क्य=क्या | रेखा=रेखा | सरकारी=सरकारी | बैंक=बैंक | मा=में | अपणो=अपना | बचत खातो=बचत खाता | खोललि=खोलेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00028",
    "hindi_devanagari": "कमला महिला सुरक्षा हेल्पलाइन पर आपातकालीन सहायता के लिए कब फोन करेगी?",
    "garhwali_devanagari": "कमला हेल्पलाइन पर मदद खुणि फोन कब करलि?",
    "garhwali_roman": "kamalā helpalāin par madad khuṇi phon kab karali?",
    "pronunciation": "kam-la help-line par ma-dad khu-ni phone kab kar-li",
    "gloss": "कमला=कमला | हेल्पलाइन=महिला सुरक्षा हेल्पलाइन | पर=पर | मदद=आपातकालीन सहायता | खुणि=के लिए | फोन=फोन | कब=कब | करलि=करेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00029",
    "hindi_devanagari": "क्या सुनीता ऋषिकेश बस डिपो में परिवहन पास के लिए आवेदन करेगी?",
    "garhwali_devanagari": "क्य सुनीता ऋषिकेश बस डिपो मा पास खातिर अर्जी देलि?",
    "garhwali_roman": "kya sunītā ṛṣhīkesh bas ḍipo mā pās khātir arjī deli?",
    "pronunciation": "kya su-ni-ta ri-shi-kesh bas di-po ma pass kha-tir ar-ji de-li",
    "gloss": "क्य=क्या | सुनीता=सुनीता | ऋषिकेश=ऋषिकेश | बस डिपो=बस डिपो | मा=में | पास=परिवहन पास | खातिर=के लिए | अर्जी देलि=आवेदन करेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00030",
    "hindi_devanagari": "बबीता गंगोत्री मार्ग पर आपदा राहत शिविर में स्वयंसेवक कब बनेगी?",
    "garhwali_devanagari": "बबीता गंगोत्री गैल मा राहत कैंप मा सेवक कब बणलि?",
    "garhwali_roman": "babītā gaṅgotrī gail mā rāhat kaiṃp mā sevak kab baṇali?",
    "pronunciation": "ba-bi-ta gan-go-tri gail ma ra-hat camp ma se-vak kab ban-li",
    "gloss": "बबीता=बबीता | गंगोत्री=गंगोत्री | गैल=मार्ग | मा=पर | राहत कैंप=आपदा राहत शिविर | मा=में | सेवक=स्वयंसेवक | कब=कब | बणलि=बनेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00031",
    "hindi_devanagari": "क्या ममता केदारनाथ यात्रा मार्ग पर सफाई अभियान में भाग लेगी?",
    "garhwali_devanagari": "क्य ममता केदारनाथ गैल मा सफाई अभियान मा हिस्सा ल्हेलि?",
    "garhwali_roman": "kya mamatā kedāranāth gail mā saphāī abhiyān mā hissā lhaili?",
    "pronunciation": "kya mam-ta ke-dar-nath gail ma sa-pha-i abhi-yan ma his-sa lhai-li",
    "gloss": "क्य=क्या | ममता=ममता | केदारनाथ=केदारनाथ | गैल=यात्रा मार्ग | मा=पर | सफाई अभियान=सफाई अभियान | मा=में | हिस्सा ल्हेलि=भाग लेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00032",
    "hindi_devanagari": "नेगी जी की बहन गीता सरकारी नलकूप की मरम्मत के लिए किसे कहेगी?",
    "garhwali_devanagari": "नेगी की बैणी गीता सरकारी बोरिंग खातिर कै तैं बोललि?",
    "garhwali_roman": "negī kī baiṇī gītā sarakārī boriṅg khātir kai taiṃ bolali?",
    "pronunciation": "ne-gi ki bai-ni gi-ta sar-ka-ri bo-ring kha-tir kai tain bol-li",
    "gloss": "नेगी=नेगी | की=की | बैणी=बहन | गीता=गीता | सरकारी=सरकारी | बोरिंग=नलकूप | खातिर=के लिए | कै तैं=किसे | बोललि=कहेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00033",
    "hindi_devanagari": "क्या रेखा ग्राम सभा में महिला आरक्षण के अधिकार की बात रखेगी?",
    "garhwali_devanagari": "क्य रेखा ग्राम सभा मा अपणा हक की बात धरलि?",
    "garhwali_roman": "kya rekhā grām sabhā mā apṇā hak kī bāt dharali?",
    "pronunciation": "kya re-kha gram sa-bha ma ap-na hak ki bat dhar-li",
    "gloss": "क्य=क्या | रेखा=रेखा | ग्राम सभा=ग्राम सभा | मा=में | अपणा हक=महिला आरक्षण के अधिकार | की=की | बात=बात | धरलि=रखेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00034",
    "hindi_devanagari": "कमला गाँव की सार्वजनिक धर्मशाला में सौर ऊर्जा की बत्ती कब लगवाएगी?",
    "garhwali_devanagari": "कमला धरमसाला मा सौर बत्ती कब लगौलि?",
    "garhwali_roman": "kamalā dharamasālā mā saur battī kab lagouli?",
    "pronunciation": "kam-la dha-ram-sa-la ma saur bat-ti kab la-gouli",
    "gloss": "कमला=कमला | धरमसाला=सार्वजनिक धर्मशाला | मा=में | सौर बत्ती=सौर ऊर्जा की बत्ती | कब=कब | लगौलि=लगवाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00035",
    "hindi_devanagari": "क्या महिला अधिवक्ता सुनीता जिला अदालत में जनता के मुकदमे लड़ेगी?",
    "garhwali_devanagari": "क्य महिला बकील सुनीता कचहरी मा मुकदमा लड़लि?",
    "garhwali_roman": "kya mahilā bakīl sunītā kachaharī mā mukadamā laṛali?",
    "pronunciation": "kya ma-hi-la ba-kil su-ni-ta ka-chah-ri ma mu-kad-ma lad-li",
    "gloss": "क्य=क्या | महिला=महिला | बकील=अधिवक्ता | सुनीता=सुनीता | कचहरी=जिला अदालत | मा=में | मुकदमा=मुकदमे | लड़लि=लड़ेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00036",
    "hindi_devanagari": "क्या बबीता वन विभाग की चौकी पर पौधरोपण अभियान का फॉर्म लेगी?",
    "garhwali_devanagari": "क्य बबीता जंगल चौकी बटि पौधरोपण कु फार्म ल्हेलि?",
    "garhwali_roman": "kya babītā jaṅgal chaukī baṭi paudharopaṇ ku phārm lhaili?",
    "pronunciation": "kya ba-bi-ta jan-gal chau-ki ba-ti pau-dha-ro-pan ku farm lhai-li",
    "gloss": "क्य=क्या | बबीता=बबीता | जंगल चौकी=वन विभाग की चौकी | बटि=से | पौधरोपण=पौधरोपण अभियान | कु=का | फार्म=फॉर्म | ल्हेलि=लेगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00037",
    "hindi_devanagari": "ममता खाद्य सुरक्षा योजना के तहत सरकारी सस्ते गल्ले की दुकान कब जाएगी?",
    "garhwali_devanagari": "ममता सस्ता राशन की दुकान मा कब जौलि?",
    "garhwali_roman": "mamatā sastā rāshan kī dukān mā kab jauli?",
    "pronunciation": "mam-ta sas-ta ra-shan ki du-kan ma kab jau-li",
    "gloss": "ममता=ममता | सस्ता राशन की दुकान=सरकारी सस्ते गल्ले की दुकान | मा=में | कब=कब | जौलि=जाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00038",
    "hindi_devanagari": "गीता आंगनबाड़ी केंद्र में छोटे बच्चों के लिए पौष्टिक आहार कब लाएगी?",
    "garhwali_devanagari": "गीता आंगनबाड़ी मा ल्हुका नौनों खातिर पोसार कब लाळि?",
    "garhwali_roman": "gītā āṅganabāṛī mā lhukā naunõ khātir posār kab lāḷi?",
    "pronunciation": "gi-ta an-gan-ba-di ma lhu-ka nau-non kha-tir po-sar kab la-li",
    "gloss": "गीता=गीता | आंगनबाड़ी=आंगनबाड़ी केंद्र | मा=में | ल्हुका=छोटे | नौनों=बच्चों | खातिर=के लिए | पोसार=पौष्टिक आहार | कब=कब | लाळि=लाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00039",
    "hindi_devanagari": "क्या रेखा निर्वाचन आयोग की मतदाता सूची में अपना नाम जुड़वाएगी?",
    "garhwali_devanagari": "क्य रेखा वोटर लिस्ट मा अपणो नौ जुड़ौलि?",
    "garhwali_roman": "kya rekhā voṭar lisṭ mā apṇo nau juṛouli?",
    "pronunciation": "kya re-kha vo-tar list ma ap-no nau jud-ou-li",
    "gloss": "क्य=क्या | रेखा=रेखा | वोटर लिस्ट=मतदाता सूची | मा=में | अपणो=अपना | नौ=नाम | जुड़ौलि=जुड़वाएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00040",
    "hindi_devanagari": "कमला सरकारी बीमा योजना के अंतर्गत अपनी फसल का बीमा कब कराएगी?",
    "garhwali_devanagari": "कमला सरकारी बीमा योजना मा फसल कु बीमा कब करौलि?",
    "garhwali_roman": "kamalā sarakārī bīmā yojanā mā phasal ku bīmā kab karouli?",
    "pronunciation": "kam-la sar-ka-ri bi-ma yoj-na ma pha-sal ku bi-ma kab kar-ou-li",
    "gloss": "कमला=कमला | सरकारी=सरकारी | बीमा योजना=बीमा योजना | मा=में | फसल=फसल | कु=का | बीमा=बीमा | कब=कब | करौलि=कराएगी",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00041",
    "hindi_devanagari": "क्या दीपक ऋषिकेश के तहसील कार्यालय में भूमि का प्रमाण पत्र बनवाएगा?",
    "garhwali_devanagari": "क्य दीपक ऋषिकेश का तहसील मा जमीन कु परमान पत्तर बणौलो?",
    "garhwali_roman": "kya dīpak ṛṣhīkesh kā tahasīl mā jamīn ku paramān pattar baṇoulo?",
    "pronunciation": "kya di-pak ri-shi-kesh ka tah-sil ma ja-min ku par-man pat-tar ban-ou-lo",
    "gloss": "क्य=क्या | दीपक=दीपक | ऋषिकेश=ऋषिकेश | का=के | तहसील=तहसील | मा=में | जमीन=भूमि | कु=का | परमान पत्तर=प्रमाण पत्र | बणौलो=बनवाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00042",
    "hindi_devanagari": "महेश गंगोत्री के डाकघर में अपना नया बचत खाता कब खोलेगा?",
    "garhwali_devanagari": "महेश गंगोत्री का डाकघर मा नौ खातो कब खोललो?",
    "garhwali_roman": "mahesh gaṅgotrī kā ḍākaghar mā nau khāto kab kholalo?",
    "pronunciation": "ma-hesh gan-go-tri ka dak-ghar ma nau kha-to kab khol-lo",
    "gloss": "महेश=महेश | गंगोत्री=गंगोत्री | का=के | डाकघर=डाकघर | मा=में | नौ=नया | खातो=बचत खाता | कब=कब | खोललो=खोलेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00043",
    "hindi_devanagari": "जगदीश केदारनाथ के विकास भवन में सड़क निर्माण का ठेका कब लेगा?",
    "garhwali_devanagari": "जगदीश केदारनाथ का बिकास भवन मा सड़क कु ठेका कब ल्हेलो?",
    "garhwali_roman": "jagadīsh kedāranāth kā bikās bhavan mā saṛak ku ṭhekā kab lhailo?",
    "pronunciation": "jag-dish ke-dar-nath ka bi-kas bha-van ma sa-dak ku the-ka kab lhai-lo",
    "gloss": "जगदीश=जगदीश | केदारनाथ=केदारनाथ | का=के | बिकास भवन=विकास भवन | मा=में | सड़क कु ठेका=सड़क निर्माण का ठेका | कब=कब | ल्हेलो=लेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00044",
    "hindi_devanagari": "नेगी जी का बेटा हरीश सरकारी नौकरी का प्रवेश पत्र कब निकालेगा?",
    "garhwali_devanagari": "नेगी कु बेटु हरीश सरकारी नौकरी कु परवेस पत्तर कब कडल़ो?",
    "garhwali_roman": "negī ku beṭu harīsh sarakārī naukarī ku paraves pattar kab kaḍaḷo?",
    "pronunciation": "ne-gi ku be-tu ha-rish sar-ka-ri nau-kri ku par-ves pat-tar kab kad-lo",
    "gloss": "नेगी=नेगी | कु=का | बेटु=बेटा | हरीश=हरीश | सरकारी=सरकारी | नौकरी=नौकरी | कु=का | परवेस पत्तर=प्रवेश पत्र | कब=कब | कडल़ो=निकालेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00045",
    "hindi_devanagari": "भाई विनोद ग्राम पंचायत की बैठक में बिजली की शिकायत कब दर्ज करेगा?",
    "garhwali_devanagari": "भाई विनोद पंचायत की बैठक मा बिजली की शिकायत कब धरलो?",
    "garhwali_roman": "bhāī vinod pañchāyat kī baiṭhak mā bijalī kī shikāyat kab dharalo?",
    "pronunciation": "bha-i vi-nod pan-cha-yat ki bai-thak ma bij-li ki shi-ka-yat kab dhar-lo",
    "gloss": "भाई=भाई | विनोद=विनोद | पंचायत=ग्राम पंचायत | की=की | बैठक=बैठक | मा=में | बिजली=बिजली | की=की | शिकायत=शिकायत | कब=कब | धरलो=दर्ज करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00046",
    "hindi_devanagari": "क्या छोटा लड़का प्रकाश ब्लॉक में किसान क्रेडिट कार्ड जमा करेगा?",
    "garhwali_devanagari": "क्य ल्हुको नौनु प्रकाश ब्लाक मा किसान कार्ड जमा करलो?",
    "garhwali_roman": "kya lhuko naunu prakāsh blāk mā kisān kārḍ jamā karalo?",
    "pronunciation": "kya lhu-ko nau-nu pra-kash blak ma ki-san kard ja-ma kar-lo",
    "gloss": "क्य=क्या | ल्हुको नौनु=छोटा लड़का | प्रकाश=प्रकाश | ब्लाक=ब्लॉक | मा=में | किसान कार्ड=किसान क्रेडिट कार्ड | जमा करलो=जमा करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00047",
    "hindi_devanagari": "पटवारी भाई दीपक सीढ़ीदार खेत का नक्शा बनाने कब आएगा?",
    "garhwali_devanagari": "पटवारी भाई दीपक सारि कु नक्सा बणाणा कब औलो?",
    "garhwali_roman": "paṭavārī bhāī dīpak sāri ku naksā baṇāṇā kab aulo?",
    "pronunciation": "pat-wa-ri bha-i di-pak sa-ri ku nak-sa ban-a-na kab au-lo",
    "gloss": "पटवारी=पटवारी | भाई=भाई | दीपक=दीपक | सारि=सीढ़ीदार खेत | कु=का | नक्सा बणाणा=नक्शा बनाने | कब=कब | औलो=आएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00048",
    "hindi_devanagari": "क्या महेश कल खंड विकास अधिकारी से सिंचाई नहर के लिए मिलेगा?",
    "garhwali_devanagari": "क्य महेश भोल बिकास अधिकारी दगड़ि गूल खातिर मिललो?",
    "garhwali_roman": "kya mahesh bhol bikās adhikārī dagaṛi gūl khātir milalo?",
    "pronunciation": "kya ma-hesh bhol bi-kas adhi-ka-ri dag-di gul kha-tir mil-lo",
    "gloss": "क्य=क्या | महेश=महेश | भोल=कल | बिकास अधिकारी=विकास अधिकारी | दगड़ि=से | गूल=सिंचाई नहर | खातिर=के लिए | मिललो=मिलेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00049",
    "hindi_devanagari": "जगदीश गाँव के सार्वजनिक रास्ते पर सीमेंट की नाली कब बनवाएगा?",
    "garhwali_devanagari": "जगदीश गौं की गैल मा सीमेंट की नाळी कब बणौलो?",
    "garhwali_roman": "jagadīsh gau~ kī gail mā sīmeṃṭ kī nāḷī kab baṇoulo?",
    "pronunciation": "jag-dish gaun ki gail ma ci-ment ki na-li kab ban-ou-lo",
    "gloss": "जगदीश=जगदीश | गौं=गाँव | की=के | गैल=सार्वजनिक रास्ते | मा=पर | सीमेंट=सीमेंट | की=की | नाळी=नाली | कब=कब | बणौलो=बनवाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00050",
    "hindi_devanagari": "हरीश अपने बुबा के साथ जमीन की रजिस्ट्री कराने तहसील कब जाएगा?",
    "garhwali_devanagari": "हरीश अपणा बुबा दगड़ि रजिस्ट्री करौणा तहसील कब जौलो?",
    "garhwali_roman": "harīsh apṇā bubā dagaṛi rajisṭrī karouṇā tahasīl kab jaulo?",
    "pronunciation": "ha-rish ap-na bu-ba dag-di ra-jis-tri kar-ou-na tah-sil kab jau-lo",
    "gloss": "हरीश=हरीश | अपणा=अपने | बुबा=बुबा | दगड़ि=के साथ | रजिस्ट्री करौणा=रजिस्ट्री कराने | तहसील=तहसील | कब=कब | जौलो=जाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00051",
    "hindi_devanagari": "विनोद अपनी ब्वै के इलाज का सरकारी अनुदान लेने अस्पताल कब जाएगा?",
    "garhwali_devanagari": "विनोद ब्वै का इलाज खुणि सरकारी अस्पताल कब जौलो?",
    "garhwali_roman": "vinod bwai kā ilāj khuṇi sarakārī aspatāl kab jaulo?",
    "pronunciation": "vi-nod bwai ka i-laj khu-ni sar-ka-ri as-pa-tal kab jau-lo",
    "gloss": "विनोद=विनोद | ब्वै=माँ | का=के | इलाज=इलाज | खुणि=के लिए | सरकारी=सरकारी | अस्पताल=अस्पताल | कब=कब | जौलो=जाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00052",
    "hindi_devanagari": "दादा जी तहसील में अपनी पुरानी पेंशन का कागजात कब दिखाएंगे?",
    "garhwali_devanagari": "दादा जी तहसील मा अपणि पुराणि पेंशन का कागद कब दिखौला?",
    "garhwali_roman": "dādā jī tahasīl mā apṇi purāṇi peṃśan kā kāgad kab dikhoulā?",
    "pronunciation": "da-da ji tah-sil ma ap-ni pu-ra-ni pen-shan ka ka-gad kab dikh-ou-la",
    "gloss": "दादा=दादा | जी=जी | तहसील=तहसील | मा=में | अपणि=अपनी | पुराणि=पुरानी | पेंशन=पेंशन | का=के | कागद=कागजात | कब=कब | दिखौला=दिखाएंगे",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "aap",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00053",
    "hindi_devanagari": "क्या नाती गाँव के पंचायत घर में कंप्यूटर सीखने रोजाना जाएगा?",
    "garhwali_devanagari": "क्य नाति पंचायत भवन मा कंप्यूटर सीखणा रोज जौलो?",
    "garhwali_roman": "kya nāti pañchāyat bhavan mā kaṃpyūṭar sīkhaṇā roj jaulo?",
    "pronunciation": "kya na-ti pan-cha-yat bha-van ma com-pu-ter sikh-na roj jau-lo",
    "gloss": "क्य=क्या | नाति=नाती | पंचायत भवन=पंचायत घर | मा=में | कंप्यूटर सीखणा=कंप्यूटर सीखने | रोज=रोजाना | जौलो=जाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00054",
    "hindi_devanagari": "क्या दामाद ज्वाँई सरकारी जल जीवन मिशन में काम करेगा?",
    "garhwali_devanagari": "क्य ज्वाँई सरकारी पाणी योजना मा काम करलो?",
    "garhwali_roman": "kya jwā~ī sarakārī pāṇī yojanā mā kām karalo?",
    "pronunciation": "kya jwan-i sar-ka-ri pa-ni yoj-na ma kam kar-lo",
    "gloss": "क्य=क्या | ज्वाँई=दामाद ज्वाँई | सरकारी=सरकारी | पाणी योजना=जल जीवन मिशन | मा=में | काम करलो=काम करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00055",
    "hindi_devanagari": "क्या होशियार लड़का प्रकाश सरकारी गजट में विज्ञापन पढ़ेगा?",
    "garhwali_devanagari": "क्य हुसियार नौनु प्रकाश सरकारी गजट मा बिज्ञापन पढ़लो?",
    "garhwali_roman": "kya husiyār naunu prakāsh sarakārī gajaṭ mā bijñāpan paṛhalo?",
    "pronunciation": "kya hu-si-yar nau-nu pra-kash sar-ka-ri ga-zat ma big-ya-pan padh-lo",
    "gloss": "क्य=क्या | हुसियार नौनु=होशियार लड़का | प्रकाश=प्रकाश | सरकारी=सरकारी | गजट=गजट | मा=में | बिज्ञापन=विज्ञापन | पढ़लो=पढ़ेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00056",
    "hindi_devanagari": "पुरुष कर्मचारी सरकारी पंजिका में करदाताओं के नाम कब लिखेगा?",
    "garhwali_devanagari": "कर्मचारी सरकारी बही मा करदाता कु नौ कब लेखलो?",
    "garhwali_roman": "karamachārī sarakārī bahī mā karadātā ku nau kab lekhalo?",
    "pronunciation": "kar-ma-cha-ri sar-ka-ri ba-hi ma kar-da-ta ku nau kab lekh-lo",
    "gloss": "कर्मचारी=पुरुष कर्मचारी | सरकारी=सरकारी | बही=पंजिका | मा=में | करदाता=करदाताओं | कु=का | नौ=नाम | कब=कब | लेखलो=लिखेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00057",
    "hindi_devanagari": "क्या दीपक ऋषिकेश बस स्टैंड पर परिवहन निगम का नया समय पत्रक देखेगा?",
    "garhwali_devanagari": "क्य दीपक ऋषिकेश बस अड्डा मा समै सारणी देखलो?",
    "garhwali_roman": "kya dīpak ṛṣhīkesh bas aḍḍā mā samai sāraṇī dekhalo?",
    "pronunciation": "kya di-pak ri-shi-kesh bas ad-da ma sa-mai sar-ni dekh-lo",
    "gloss": "क्य=क्या | दीपक=दीपक | ऋषिकेश=ऋषिकेश | बस अड्डा=बस स्टैंड | मा=पर | समै सारणी=समय पत्रक | देखलो=देखेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00058",
    "hindi_devanagari": "क्या महेश गंगोत्री धाम के तीर्थ पुरोहित संघ में अपना पंजीकरण कराएगा?",
    "garhwali_devanagari": "क्य महेश गंगोत्री मा पुरोहित संघ मा पंजीकरण करौलो?",
    "garhwali_roman": "kya mahesh gaṅgotrī mā purohit saṅgh mā pañjīkaraṇ karoulo?",
    "pronunciation": "kya ma-hesh gan-go-tri ma pu-ro-hit sangh ma pan-ji-ka-ran kar-ou-lo",
    "gloss": "क्य=क्या | महेश=महेश | गंगोत्री=गंगोत्री | मा=में | पुरोहित संघ=तीर्थ पुरोहित संघ | मा=में | पंजीकरण=पंजीकरण | करौलो=कराएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00059",
    "hindi_devanagari": "जगदीश केदारनाथ हेलीपैड पर टिकट व्यवस्था का निरीक्षण कब करेगा?",
    "garhwali_devanagari": "जगदीश केदारनाथ हेलीपैड मा टिकट की जांच कब करलो?",
    "garhwali_roman": "jagadīsh kedāranāth helīpaiḍ mā ṭikaṭ kī jāñch kab karalo?",
    "pronunciation": "jag-dish ke-dar-nath he-li-pad ma ti-kat ki janch kab kar-lo",
    "gloss": "जगदीश=जगदीश | केदारनाथ=केदारनाथ | हेलीपैड=हेलीपैड | मा=पर | टिकट=टिकट व्यवस्था | की=की | जांच=निरीक्षण | कब=कब | करलो=करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00060",
    "hindi_devanagari": "नेगी जी का भाई हरीश जल संस्थान के कार्यालय में कब जाएगा?",
    "garhwali_devanagari": "नेगी कु भाई हरीश जल संस्थान का दफ्तर मा कब जौलो?",
    "garhwali_roman": "negī ku bhāī harīsh jal saṃsthān kā daphtar mā kab jaulo?",
    "pronunciation": "ne-gi ku bha-i ha-rish jal san-sthan ka daf-tar ma kab jau-lo",
    "gloss": "नेगी=नेगी | कु=का | भाई=भाई | हरीश=हरीश | जल संस्थान=जल संस्थान | का=के | दफ्तर=कार्यालय | मा=में | कब=कब | जौलो=जाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00061",
    "hindi_devanagari": "क्या विनोद गाँव के पुराने जलस्रोत की सफाई का प्रस्ताव रखेगा?",
    "garhwali_devanagari": "क्य विनोद गौं का पुराणा पंदेरु की सफाई कु परस्ताव धरलो?",
    "garhwali_roman": "kya vinod gau~ kā purāṇā paṃderu kī saphāī ku parastāv dharalo?",
    "pronunciation": "kya vi-nod gaun ka pu-ra-na pan-de-ru ki sa-pha-i ku par-stav dhar-lo",
    "gloss": "क्य=क्या | विनोद=विनोद | गौं=गाँव | का=के | पुराणा=पुराने | पंदेरु=जलस्रोत | की=की | सफाई=सफाई | कु=का | परस्ताव=प्रस्ताव | धरलो=रखेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00062",
    "hindi_devanagari": "भाई प्रकाश कृषि विज्ञान केंद्र में नया प्रशिक्षण कब लेगा?",
    "garhwali_devanagari": "भाई प्रकाश कृषि केंद्र मा नौ ट्रेनिंग कब ल्हेलो?",
    "garhwali_roman": "bhāī prakāsh kṛṣhi kendra mā nau ṭreniṅg kab lhailo?",
    "pronunciation": "bha-i pra-kash kri-shi ken-dra ma nau trai-ning kab lhai-lo",
    "gloss": "भाई=भाई | प्रकाश=प्रकाश | कृषि केंद्र=कृषि विज्ञान केंद्र | मा=में | नौ=नया | ट्रेनिंग=प्रशिक्षण | कब=कब | ल्हेलो=लेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00063",
    "hindi_devanagari": "क्या दीपक ऋषिकेश नगर पालिका परिषद में दुकान का लाइसेंस नवीनीकृत कराएगा?",
    "garhwali_devanagari": "क्य दीपक ऋषिकेश नगर पालिका मा दुकान कु लाइसेंस सुधरौलो?",
    "garhwali_roman": "kya dīpak ṛṣhīkesh nagar pālikā mā dukān ku lāiseṃs sudharoulo?",
    "pronunciation": "kya di-pak ri-shi-kesh na-gar pa-li-ka ma du-kan ku li-cense sudh-rou-lo",
    "gloss": "क्य=क्या | दीपक=दीपक | ऋषिकेश=ऋषिकेश | नगर पालिका=नगर पालिका परिषद | मा=में | दुकान=दुकान | कु=का | लाइसेंस=लाइसेंस | सुधरौलो=नवीनीकृत कराएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00064",
    "hindi_devanagari": "महेश गंगोत्री राष्ट्रीय राजमार्ग पर भूस्खलन रोकने का कार्य कब शुरू करेगा?",
    "garhwali_devanagari": "महेश गंगोत्री रोड मा पुश्ता बणाणा कु काम कब लगौलो?",
    "garhwali_roman": "mahesh gaṅgotrī roḍ mā pushtā baṇāṇā ku kām kab lagoulo?",
    "pronunciation": "ma-hesh gan-go-tri road ma push-ta ban-a-na ku kam kab la-gou-lo",
    "gloss": "महेश=महेश | गंगोत्री=गंगोत्री | रोड=राष्ट्रीय राजमार्ग | मा=पर | पुश्ता बणाणा=भूस्खलन रोकने | कु=का | काम=कार्य | कब=कब | लगौलो=शुरू करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00065",
    "hindi_devanagari": "क्या जगदीश केदारनाथ आपदा सुरक्षा वाहिनी में भर्ती होने के लिए दौड़ेगा?",
    "garhwali_devanagari": "क्य जगदीश केदारनाथ सुरक्षा दस्ता मा भर्ती हुणा खुणि भागलो?",
    "garhwali_roman": "kya jagadīsh kedāranāth surakṣhā dastā mā bhartī huṇā khuṇi bhāgalo?",
    "pronunciation": "kya jag-dish ke-dar-nath su-rak-sha das-ta ma bhar-ti hu-na khu-ni bhag-lo",
    "gloss": "क्य=क्या | जगदीश=जगदीश | केदारनाथ=केदारनाथ | सुरक्षा दस्ता=आपदा सुरक्षा वाहिनी | मा=में | भर्ती हुणा=भर्ती होने | खुणि=के लिए | भागलो=दौड़ेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00066",
    "hindi_devanagari": "नेगी जी का लड़का हरीश सहकारी बैंक से कृषि ऋण कब चुकाएगा?",
    "garhwali_devanagari": "नेगी कु नौनु हरीश बैंक बटि खेती कु ऋण कब चुकोलो?",
    "garhwali_roman": "negī ku naunu harīsh baiṅk baṭi khetī ku ṛṇ kab chukoulo?",
    "pronunciation": "ne-gi ku nau-nu ha-rish baink ba-ti khe-ti ku rin kab chu-kou-lo",
    "gloss": "नेगी=नेगी | कु=का | नौनु=लड़का | हरीश=हरीश | बैंक=सहकारी बैंक | बटि=से | खेती कु ऋण=कृषि ऋण | कब=कब | चुकोलो=चुकाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00067",
    "hindi_devanagari": "विनोद राजस्व उपनिरीक्षक के कार्यालय में अपनी वरासत कब दर्ज कराएगा?",
    "garhwali_devanagari": "विनोद पटवारी चौकी मा अपणि बरासत कब चढ़ौलो?",
    "garhwali_roman": "vinod paṭavārī chaukī mā apṇi barāsat kab chaṛhoulo?",
    "pronunciation": "vi-nod pat-wa-ri chau-ki ma ap-ni ba-ra-sat kab cha-dhou-lo",
    "gloss": "विनोद=विनोद | पटवारी चौकी=राजस्व उपनिरीक्षक के कार्यालय | मा=में | अपणि=अपनी | बरासत=वरासत | कब=कब | चढ़ौलो=दर्ज कराएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00068",
    "hindi_devanagari": "क्या प्रकाश निर्वाचन केंद्र पर नए मतदाताओं के पहचान पत्र बांटेगा?",
    "garhwali_devanagari": "क्य प्रकाश पोलिंग बूथ मा वोटर कार्ड बाँटलो?",
    "garhwali_roman": "kya prakāsh poliṅg būth mā voṭar kārḍ bā~ṭalo?",
    "pronunciation": "kya pra-kash po-ling booth ma vo-tar kard bant-lo",
    "gloss": "क्य=क्या | प्रकाश=प्रकाश | पोलिंग बूथ=निर्वाचन केंद्र | मा=पर | वोटर कार्ड=पहचान पत्र | बाँटलो=बांटेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00069",
    "hindi_devanagari": "क्या दीपक ऋषिकेश के वन विश्राम गृह में पर्यावरण गोष्ठी का आयोजन करेगा?",
    "garhwali_devanagari": "क्य दीपक ऋषिकेश डाकबंगला मा मीटिंग करलो?",
    "garhwali_roman": "kya dīpak ṛṣhīkesh ḍākabaṅgalā mā mīṭiṅg karalo?",
    "pronunciation": "kya di-pak ri-shi-kesh dak-bang-la ma mee-ting kar-lo",
    "gloss": "क्य=क्या | दीपक=दीपक | ऋषिकेश=ऋषिकेश | डाकबंगला=वन विश्राम गृह | मा=में | मीटिंग करलो=गोष्ठी का आयोजन करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00070",
    "hindi_devanagari": "महेश गंगोत्री मंदिर समिति के आय-व्यय का वार्षिक लेखा कब प्रस्तुत करेगा?",
    "garhwali_devanagari": "महेश गंगोत्री मंदिर कु सालिना हिसाब कब दिखौलो?",
    "garhwali_roman": "mahesh gaṅgotrī maṃdir ku sālinā hisāb kab dikhoulo?",
    "pronunciation": "ma-hesh gan-go-tri man-dir ku sa-li-na hi-sab kab dikh-ou-lo",
    "gloss": "महेश=महेश | गंगोत्री=गंगोत्री | मंदिर=मंदिर | कु=का | सालिना=वार्षिक | हिसाब=लेखा | कब=कब | दिखौलो=प्रस्तुत करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00071",
    "hindi_devanagari": "क्या जगदीश केदारनाथ पैदल मार्ग पर यात्रियों के लिए शेड बनवाएगा?",
    "garhwali_devanagari": "क्य जगदीश केदारनाथ डांडी मा जातरियों खातिर छानी बणौलो?",
    "garhwali_roman": "kya jagadīsh kedāranāth dā~ḍī mā jātariyõ khātir chhānī baṇoulo?",
    "pronunciation": "kya jag-dish ke-dar-nath dan-di ma jat-ri-yon kha-tir chha-ni ban-ou-lo",
    "gloss": "क्य=क्या | जगदीश=जगदीश | केदारनाथ=केदारनाथ | डांडी=पैदल मार्ग | मा=पर | जातरियों=यात्रियों | खातिर=के लिए | छानी=शेड | बणौलो=बनवाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00072",
    "hindi_devanagari": "नेगी परिवार का हरीश समाज कल्याण विभाग से छात्रवृत्ति कब प्राप्त करेगा?",
    "garhwali_devanagari": "नेगी कु हरीश समाज कल्याण बटि बजीफा कब पौलो?",
    "garhwali_roman": "negī ku harīsh samāj kalyāṇ baṭi bajīphā kab paulo?",
    "pronunciation": "ne-gi ku ha-rish sa-maj kal-yan ba-ti ba-ji-pha kab pau-lo",
    "gloss": "नेगी=नेगी | कु=का | हरीश=हरीश | समाज कल्याण=समाज कल्याण विभाग | बटि=से | बजीफा=छात्रवृत्ति | कब=कब | पौलो=प्राप्त करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00073",
    "hindi_devanagari": "विनोद ग्राम पंचायत के सार्वजनिक हैंडपंप की मरम्मत का सामान कब लाएगा?",
    "garhwali_devanagari": "विनोद पंचायत का हैंडपंप कु सामान कब लाळो?",
    "garhwali_roman": "vinod pañchāyat kā haiṃḍapaṃp ku sāmān kab lāḷo?",
    "pronunciation": "vi-nod pan-cha-yat ka hand-pump ku sa-man kab la-lo",
    "gloss": "विनोद=विनोद | पंचायत=ग्राम पंचायत | का=के | हैंडपंप=हैंडपंप | कु=का | सामान=सामान | कब=कब | लाळो=लाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00074",
    "hindi_devanagari": "क्या प्रकाश जिला कलेक्ट्रेट में जिलाधिकारी से जनसमस्याओं पर बात करेगा?",
    "garhwali_devanagari": "क्य प्रकाश डीएम दफ्तर मा जनता की बात करलो?",
    "garhwali_roman": "kya prakāsh ḍīaim daphtar mā janatā kī bāt karalo?",
    "pronunciation": "kya pra-kash dm daf-tar ma jan-ta ki bat kar-lo",
    "gloss": "क्य=क्या | प्रकाश=प्रकाश | डीएम दफ्तर=जिला कलेक्ट्रेट | मा=में | जनता की बात=जनसमस्याओं पर बात | करलो=करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00075",
    "hindi_devanagari": "क्या दीपक ऋषिकेश में योग महोत्सव की व्यवस्था में योगदान देगा?",
    "garhwali_devanagari": "क्य दीपक ऋषिकेश मा योग कौथिग मा हाथ बंटौलो?",
    "garhwali_roman": "kya dīpak ṛṣhīkesh mā yog kauthig mā hāth baṃṭoulo?",
    "pronunciation": "kya di-pak ri-shi-kesh ma yog kau-thig ma hath ban-tou-lo",
    "gloss": "क्य=क्या | दीपक=दीपक | ऋषिकेश=ऋषिकेश | मा=में | योग कौथिग=योग महोत्सव | मा=में | हाथ बंटौलो=योगदान देगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00076",
    "hindi_devanagari": "महेश गंगोत्री इको-विकास समिति का वार्षिक चंदा कब जमा करेगा?",
    "garhwali_devanagari": "महेश गंगोत्री विकास समिति कु चंदो कब भरलो?",
    "garhwali_roman": "mahesh gaṅgotrī vikās samiti ku chaṃdo kab bharalo?",
    "pronunciation": "ma-hesh gan-go-tri vi-kas sa-mi-ti ku chan-do kab bhar-lo",
    "gloss": "महेश=महेश | गंगोत्री=गंगोत्री | विकास समिति=विकास समिति | कु=का | चंदो=चंदा | कब=कब | भरलो=जमा करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00077",
    "hindi_devanagari": "क्या जगदीश केदारनाथ घाटी में प्रदूषण नियंत्रण का निरीक्षण करेगा?",
    "garhwali_devanagari": "क्य जगदीश केदारनाथ घाटी मा प्रदूषण की जांच करलो?",
    "garhwali_roman": "kya jagadīsh kedāranāth ghāṭī mā pradūṣhaṇ kī jāñch karalo?",
    "pronunciation": "kya jag-dish ke-dar-nath gha-ti ma pra-du-shan ki janch kar-lo",
    "gloss": "क्य=क्या | जगदीश=जगदीश | केदारनाथ=केदारनाथ | घाटी=घाटी | मा=में | प्रदूषण की जांच=प्रदूषण नियंत्रण का निरीक्षण | करलो=करेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L",
      "postposition_locative_ma"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00078",
    "hindi_devanagari": "नेगी जी का बेटा हरीश गाँव की सार्वजनिक गौशाला का निर्माण कब कराएगा?",
    "garhwali_devanagari": "नेगी कु बेटु हरीश गौं की गोठ कब बणौलो?",
    "garhwali_roman": "negī ku beṭu harīsh gau~ kī goṭh kab baṇoulo?",
    "pronunciation": "ne-gi ku be-tu ha-rish gaun ki goth kab ban-ou-lo",
    "gloss": "नेगी=नेगी | कु=का | बेटु=बेटा | हरीश=हरीश | गौं=गाँव | की=की | गोठ=सार्वजनिक गौशाला | कब=कब | बणौलो=निर्माण कराएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00079",
    "hindi_devanagari": "विनोद लघु सिंचाई विभाग से कूहल की मरम्मत का बजट कब मांगेगा?",
    "garhwali_devanagari": "विनोद सिंचाई दफ्तर बटि गूल खातिर बजट कब माँगलो?",
    "garhwali_roman": "vinod siñchāī daphtar baṭi gūl khātir bajaṭ kab mā~galo?",
    "pronunciation": "vi-nod sin-cha-i daf-tar ba-ti gul kha-tir ba-jat kab mang-lo",
    "gloss": "विनोद=विनोद | सिंचाई दफ्तर=सिंचाई विभाग | बटि=से | गूल=कूहल | खातिर=के लिए | बजट=बजट | कब=कब | माँगलो=मांगेगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00080",
    "hindi_devanagari": "क्या प्रकाश सार्वजनिक वितरण प्रणाली के अंतर्गत अनाज का कोटा उठाएगा?",
    "garhwali_devanagari": "क्य प्रकाश राशन गोदाम बटि अनाज कु कोटा उठौलो?",
    "garhwali_roman": "kya prakāsh rāshan godām baṭi anāj ku koṭā uṭhoulo?",
    "pronunciation": "kya pra-kash ra-shan go-dam ba-ti a-naj ku ko-ta uth-ou-lo",
    "gloss": "क्य=क्या | प्रकाश=प्रकाश | राशन गोदाम=सार्वजनिक वितरण प्रणाली | बटि=से | अनाज=अनाज | कु=का | कोटा=कोटा | उठौलो=उठाएगा",
    "grammar_tags": [
      "future_tense",
      "future_l_marker",
      "question_words_mapping",
      "MORPH-FUT-L"
    ],
    "domain": "government_public",
    "register": "question",
    "honorific_tier": "none",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "medium_7_14",
    "difficulty": "medium",
    "source_rule": "future_l_marker",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-FUTURE-TENSE-03",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00081",
    "hindi_devanagari": "सुनीता, मंदिर में दीपक जला!",
    "garhwali_devanagari": "सुनीता, मंदिर मा दीयो बाळ!",
    "garhwali_roman": "sunītā, maṃdir mā dīyo bāḷ!",
    "pronunciation": "su-ni-ta, man-dir ma di-yo bal",
    "gloss": "सुनीता=सुनीता | मंदिर=मंदिर | मा=में | दीयो=दीपक | बाळ=जला",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00082",
    "hindi_devanagari": "बबीता, हरेला का पौधा रोप!",
    "garhwali_devanagari": "बबीता, हरेला कु बोट रोप!",
    "garhwali_roman": "babītā, harelā ku boṭ ropa!",
    "pronunciation": "ba-bi-ta, ha-re-la ku bot rop",
    "gloss": "बबीता=बबीता | हरेला=हरेला | कु=का | बोट=पौधा | रोप=रोप",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00083",
    "hindi_devanagari": "ममता, इगास पर मशाल घुमा!",
    "garhwali_devanagari": "ममता, इगास पर भैलो घुमा!",
    "garhwali_roman": "mamatā, igās par bhailo ghumā!",
    "pronunciation": "mam-ta, i-gas par bhai-lo ghu-ma",
    "gloss": "ममता=ममता | इगास=इगास | पर=पर | भैलो=मशाल | घुमा=घुमा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00084",
    "hindi_devanagari": "गीता, गंगोत्री जाकर जल भर!",
    "garhwali_devanagari": "गीता, गंगोत्री जाइक जल भर!",
    "garhwali_roman": "gītā, gaṅgotrī jāik jal bhara!",
    "pronunciation": "gi-ta, gan-go-tri ja-ik jal bhar",
    "gloss": "गीता=गीता | गंगोत्री=गंगोत्री | जाइक=जाकर | जल=जल | भर=भर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00085",
    "hindi_devanagari": "रेखा, केदारनाथ में पूजा कर!",
    "garhwali_devanagari": "रेखा, केदारनाथ मा पूजा कर!",
    "garhwali_roman": "rekhā, kedāranāth mā pūjā kara!",
    "pronunciation": "re-kha, ke-dar-nath ma pu-ja kar",
    "gloss": "रेखा=रेखा | केदारनाथ=केदारनाथ | मा=में | पूजा=पूजा | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00086",
    "hindi_devanagari": "कमला, ऋषिकेश में गंगा नहा!",
    "garhwali_devanagari": "कमला, ऋषिकेश मा गंगा न्हा!",
    "garhwali_roman": "kamalā, ṛṣhīkesh mā gaṅgā nhā!",
    "pronunciation": "kam-la, ri-shi-kesh ma gan-ga nha",
    "gloss": "कमला=कमला | ऋषिकेश=ऋषिकेश | मा=में | गंगा=गंगा | न्हा=नहा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00087",
    "hindi_devanagari": "दीपक, गोठ में धूप दे!",
    "garhwali_devanagari": "दीपक, गोठ मा धूप दे!",
    "garhwali_roman": "dīpak, goṭh mā dhūp de!",
    "pronunciation": "di-pak, goth ma dhup de",
    "gloss": "दीपक=दीपक | गोठ=गोठ | मा=में | धूप=धूप | दे=दे",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00088",
    "hindi_devanagari": "महेश, छाणि में दीया रख!",
    "garhwali_devanagari": "महेश, छाणि मा दीयो धर!",
    "garhwali_roman": "mahesh, chhāṇi mā dīyo dhara!",
    "pronunciation": "ma-hesh, chha-ni ma di-yo dhar",
    "gloss": "महेश=महेश | छाणि=छाणि | मा=में | दीयो=दीया | धर=रख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00089",
    "hindi_devanagari": "जगदीश, जलस्रोत पर हाथ धो!",
    "garhwali_devanagari": "जगदीश, पंदेरु पर हाथ धो!",
    "garhwali_roman": "jagadīsh, paṃderu par hāth dho!",
    "pronunciation": "jag-dish, pan-de-ru par hath dho",
    "gloss": "जगदीश=जगदीश | पंदेरु=जलस्रोत | पर=पर | हाथ=हाथ | धो=धो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00090",
    "hindi_devanagari": "हरीश, धारा से गंगाजल ला!",
    "garhwali_devanagari": "हरीश, धारा बटि गंगाजल ला!",
    "garhwali_roman": "harīsh, dhārā baṭi gaṅgājal lā!",
    "pronunciation": "ha-rish, dha-ra ba-ti gan-ga-jal la",
    "gloss": "हरीश=हरीश | धारा=धारा | बटि=से | गंगाजल=गंगाजल | ला=ला",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00091",
    "hindi_devanagari": "विनोद, त्योहार में हँस और गा!",
    "garhwali_devanagari": "विनोद, कौथिग मा हँस अर गा!",
    "garhwali_roman": "vinod, kauthig mā ha~sa ar gā!",
    "pronunciation": "vi-nod, kau-thig ma hans ar ga",
    "gloss": "विनोद=विनोद | कौथिग=त्योहार | मा=में | हँस=हँस | अर=और | गा=गा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00092",
    "hindi_devanagari": "प्रकाश, पूजा में मत रो!",
    "garhwali_devanagari": "प्रकाश, पूजा मा मत रौ!",
    "garhwali_roman": "prakāsh, pūjā mā mat rau!",
    "pronunciation": "pra-kash, pu-ja ma mat rau",
    "gloss": "प्रकाश=प्रकाश | पूजा=पूजा | मा=में | मत=मत | रौ=रो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00093",
    "hindi_devanagari": "सुनीता, पूजा की थाली सजा!",
    "garhwali_devanagari": "सुनीता, पूजा की थाळी सजा!",
    "garhwali_roman": "sunītā, pūjā kī thāḷī sajā!",
    "pronunciation": "su-ni-ta, pu-ja ki tha-li sa-ja",
    "gloss": "सुनीता=सुनीता | पूजा=पूजा | की=की | थाळी=थाली | सजा=सजा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00094",
    "hindi_devanagari": "बबीता, मंदिर में प्रसाद बना!",
    "garhwali_devanagari": "बबीता, मंदिर मा प्रसाद बणा!",
    "garhwali_roman": "babītā, maṃdir mā prasād baṇā!",
    "pronunciation": "ba-bi-ta, man-dir ma pra-sad ba-na",
    "gloss": "बबीता=बबीता | मंदिर=मंदिर | मा=में | प्रसाद=प्रसाद | बणा=बना",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00095",
    "hindi_devanagari": "ममता, पंडित जी से मिल!",
    "garhwali_devanagari": "ममता, पंडित जी दगड़ि मिल!",
    "garhwali_roman": "mamatā, paṇḍit jī dagaṛi mila!",
    "pronunciation": "mam-ta, pan-dit ji dag-di mil",
    "gloss": "ममता=ममता | पंडित=पंडित | जी=जी | दगड़ि=से | मिल=मिल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00096",
    "hindi_devanagari": "गीता, धार्मिक पुस्तक ध्यान से पढ़!",
    "garhwali_devanagari": "गीता, धरम पोथी धियान से पढ़!",
    "garhwali_roman": "gītā, dharam pothī dhiyān se paṛha!",
    "pronunciation": "gi-ta, dha-ram po-thi dhi-yan se padh",
    "gloss": "गीता=गीता | धरम=धार्मिक | पोथी=पुस्तक | धियान से=ध्यान से | पढ़=पढ़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00097",
    "hindi_devanagari": "रेखा, मंदिर की दीवार पर लिख!",
    "garhwali_devanagari": "रेखा, मंदिर की भींत पर लेख!",
    "garhwali_roman": "rekhā, maṃdir kī bhīnt par lekha!",
    "pronunciation": "re-kha, man-dir ki bhint par lekh",
    "gloss": "रेखा=रेखा | मंदिर=मंदिर | की=की | भींत=दीवार | पर=पर | लेख=लिख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00098",
    "hindi_devanagari": "कमला, देवता के आगे सिर झुका!",
    "garhwali_devanagari": "कमला, देवता सामणि मूंड झुका!",
    "garhwali_roman": "kamalā, devatā sāmaṇi mūṇḍ jhukā!",
    "pronunciation": "kam-la, dev-ta sam-ni mund jhu-ka",
    "gloss": "कमला=कमला | देवता=देवता | सामणि=के आगे | मूंड=सिर | झुका=झुका",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00099",
    "hindi_devanagari": "दीपक, आरती के समय शंख बजा!",
    "garhwali_devanagari": "दीपक, आरती का बखत शंख बजा!",
    "garhwali_roman": "dīpak, āratī kā bakhat śaṅkh bajā!",
    "pronunciation": "di-pak, ar-ti ka ba-khat shankh ba-ja",
    "gloss": "दीपक=दीपक | आरती=आरती | का बखत=के समय | शंख=शंख | बजा=बजा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00100",
    "hindi_devanagari": "महेश, धूप और अगरबत्ती जला!",
    "garhwali_devanagari": "महेश, धूप अर अगरबत्ती बाळ!",
    "garhwali_roman": "mahesh, dhūp ar agarabattī bāḷ!",
    "pronunciation": "ma-hesh, dhup ar ag-ar-bat-ti bal",
    "gloss": "महेश=महेश | धूप=धूप | अर=और | अगरबत्ती=अगरबत्ती | बाळ=जला",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00101",
    "hindi_devanagari": "जगदीश, मंदिर का घंटा बजा!",
    "garhwali_devanagari": "जगदीश, मंदिर की घंटी बजा!",
    "garhwali_roman": "jagadīsh, maṃdir kī ghaṇṭī bajā!",
    "pronunciation": "jag-dish, man-dir ki ghan-ti ba-ja",
    "gloss": "जगदीश=जगदीश | मंदिर=मंदिर | की=का | घंटी=घंटा | बजा=बजा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00102",
    "hindi_devanagari": "हरीश, प्रसाद में पंजीरी बाँट!",
    "garhwali_devanagari": "हरीश, प्रसाद मा पंजीरी बाँट!",
    "garhwali_roman": "harīsh, prasād mā pañjīrī bā~ṭa!",
    "pronunciation": "ha-rish, pra-sad ma pan-ji-ri bant",
    "gloss": "हरीश=हरीश | प्रसाद=प्रसाद | मा=में | पंजीरी=पंजीरी | बाँट=बाँट",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00103",
    "hindi_devanagari": "विनोद, हरेला सिर पर रख!",
    "garhwali_devanagari": "विनोद, हरेला मूंड पर धर!",
    "garhwali_roman": "vinod, harelā mūṇḍ par dhara!",
    "pronunciation": "vi-nod, ha-re-la mund par dhar",
    "gloss": "विनोद=विनोद | हरेला=हरेला | मूंड=सिर | पर=पर | धर=रख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00104",
    "hindi_devanagari": "प्रकाश, इगास की रात जाग!",
    "garhwali_devanagari": "प्रकाश, इगास की रति जाग!",
    "garhwali_roman": "prakāsh, igās kī rati jāga!",
    "pronunciation": "pra-kash, i-gas ki ra-ti jag",
    "gloss": "प्रकाश=प्रकाश | इगास=इगास | की=की | रति=रात | जाग=जाग",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00105",
    "hindi_devanagari": "सुनीता, पवित्र धारा में नहा!",
    "garhwali_devanagari": "सुनीता, पबित्तर धारा मा न्हा!",
    "garhwali_roman": "sunītā, pabittar dhārā mā nhā!",
    "pronunciation": "su-ni-ta, pa-bit-tar dha-ra ma nha",
    "gloss": "सुनीता=सुनीता | पबित्तर=पवित्र | धारा=धारा | मा=में | न्हा=नहा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00106",
    "hindi_devanagari": "बबीता, पूजा के बर्तन धो!",
    "garhwali_devanagari": "बबीता, पूजा का भाँडा धो!",
    "garhwali_roman": "babītā, pūjā kā bhā~ḍā dho!",
    "pronunciation": "ba-bi-ta, pu-ja ka bhan-da dho",
    "gloss": "बबीता=बबीता | पूजा=पूजा | का=के | भाँडा=बर्तन | धो=धो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00107",
    "hindi_devanagari": "ममता, गोठ पर रोली लगा!",
    "garhwali_devanagari": "ममता, गोठ पर टीको लगा!",
    "garhwali_roman": "mamatā, goṭh par ṭīko lagā!",
    "pronunciation": "mam-ta, goth par ti-ko la-ga",
    "gloss": "ममता=ममता | गोठ=गोठ | पर=पर | टीको=रोली | लगा=लगा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00108",
    "hindi_devanagari": "गीता, छाणि में गाय पूज!",
    "garhwali_devanagari": "गीता, छाणि मा गोरु पूज!",
    "garhwali_roman": "gītā, chhāṇi mā goru pūja!",
    "pronunciation": "gi-ta, chha-ni ma go-ru puj",
    "gloss": "गीता=गीता | छाणि=छाणि | मा=में | गोरु=गाय | पूज=पूज",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00109",
    "hindi_devanagari": "रेखा, ऋषिकेश में साधु सेवा कर!",
    "garhwali_devanagari": "रेखा, ऋषिकेश मा साधु सेवा कर!",
    "garhwali_roman": "rekhā, ṛṣhīkesh mā sādhu sevā kara!",
    "pronunciation": "re-kha, ri-shi-kesh ma sa-dhu se-va kar",
    "gloss": "रेखा=रेखा | ऋषिकेश=ऋषिकेश | मा=में | साधु सेवा=साधु सेवा | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00110",
    "hindi_devanagari": "कमला, केदारनाथ धाम में दान दे!",
    "garhwali_devanagari": "कमला, केदारनाथ मा दान दे!",
    "garhwali_roman": "kamalā, kedāranāth mā dān de!",
    "pronunciation": "kam-la, ke-dar-nath ma dan de",
    "gloss": "कमला=कमला | केदारनाथ=केदारनाथ | मा=में | दान=दान | दे=दे",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "केदारनाथ",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00111",
    "hindi_devanagari": "दीपक, गंगोत्री में दीप प्रवाहित कर!",
    "garhwali_devanagari": "दीपक, गंगोत्री मा दीयो तरा!",
    "garhwali_roman": "dīpak, gaṅgotrī mā dīyo tarā!",
    "pronunciation": "di-pak, gan-go-tri ma di-yo ta-ra",
    "gloss": "दीपक=दीपक | गंगोत्री=गंगोत्री | मा=में | दीयो=दीप | तरा=प्रवाहित कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गंगोत्री",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00112",
    "hindi_devanagari": "महेश, जागरण में बैठकर ताली बजा!",
    "garhwali_devanagari": "महेश, जागर मा बैठिक ताळी बजा!",
    "garhwali_roman": "mahesh, jāgar mā baiṭhik tāḷī bajā!",
    "pronunciation": "ma-hesh, ja-gar ma bai-thik ta-li ba-ja",
    "gloss": "महेश=महेश | जागर=जागरण | मा=में | बैठिक=बैठकर | ताळी=ताली | बजा=बजा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00113",
    "hindi_devanagari": "जगदीश, त्योहार के दिन मत रो!",
    "garhwali_devanagari": "जगदीश, त्योहार का दिन मत रौ!",
    "garhwali_roman": "jagadīsh, tyohār kā din mat rau!",
    "pronunciation": "jag-dish, tyo-har ka din mat rau",
    "gloss": "जगदीश=जगदीश | त्योहार=त्योहार | का दिन=के दिन | मत=मत | रौ=रो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00114",
    "hindi_devanagari": "हरीश, भक्तों से प्रेम से मिल!",
    "garhwali_devanagari": "हरीश, भग्तों दगड़ि प्यार से मिल!",
    "garhwali_roman": "harīsh, bhagtõ dagaṛi pyār se mila!",
    "pronunciation": "ha-rish, bhag-ton dag-di pyar se mil",
    "gloss": "हरीश=हरीश | भग्तों=भक्तों | दगड़ि=से | प्यार से=प्रेम से | मिल=मिल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00115",
    "hindi_devanagari": "विनोद, देव स्तुति सुंदर लिख!",
    "garhwali_devanagari": "विनोद, देव स्तुति सुघड़ लेख!",
    "garhwali_roman": "vinod, dev stuti sughaṛ lekha!",
    "pronunciation": "vi-nod, dev stu-ti su-ghad lekh",
    "gloss": "विनोद=विनोद | देव स्तुति=देव स्तुति | सुघड़=सुंदर | लेख=लिख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00116",
    "hindi_devanagari": "प्रकाश, रामायण का सुंदर दोहा पढ़!",
    "garhwali_devanagari": "प्रकाश, रामायण कु सुघड़ दोहा पढ़!",
    "garhwali_roman": "prakāsh, rāmāyaṇ ku sughaṛ dohā paṛha!",
    "pronunciation": "pra-kash, ram-a-yan ku su-ghad do-ha padh",
    "gloss": "प्रकाश=प्रकाश | रामायण=रामायण | कु=का | सुघड़=सुंदर | दोहा=दोहा | पढ़=पढ़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00117",
    "hindi_devanagari": "सुनीता, मंदिर का भोग जल्दी बना!",
    "garhwali_devanagari": "सुनीता, मंदिर कु भोग छिटो बणा!",
    "garhwali_roman": "sunītā, maṃdir ku bhog chhiṭo baṇā!",
    "pronunciation": "su-ni-ta, man-dir ku bhog chhi-to ba-na",
    "gloss": "सुनीता=सुनीता | मंदिर=मंदिर | कु=का | भोग=भोग | छिटो=जल्दी | बणा=बना",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00118",
    "hindi_devanagari": "बबीता, शुभ अवसर पर खुलकर हँस!",
    "garhwali_devanagari": "बबीता, सुभ समै पर खुलिक हँस!",
    "garhwali_roman": "babītā, subh samai par khulik ha~sa!",
    "pronunciation": "ba-bi-ta, subh sa-mai par khu-lik hans",
    "gloss": "बबीता=बबीता | सुभ समै पर=शुभ अवसर पर | खुलिक=खुलकर | हँस=हँस",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00119",
    "hindi_devanagari": "ममता, भगवान पर फूल चढ़ा!",
    "garhwali_devanagari": "ममता, देवता पर फूल चढ़ा!",
    "garhwali_roman": "mamatā, devatā par phūl chaṛhā!",
    "pronunciation": "mam-ta, dev-ta par phul cha-dha",
    "gloss": "ममता=ममता | देवता=भगवान | पर=पर | फूल=फूल | चढ़ा=चढ़ा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00120",
    "hindi_devanagari": "गीता, हवन कुंड में लकड़ी डाल!",
    "garhwali_devanagari": "गीता, हवन कुंड मा लकड़ी डाल!",
    "garhwali_roman": "gītā, havan kuṇḍ mā lakaṛī ḍāla!",
    "pronunciation": "gi-ta, ha-van kund ma lak-di dal",
    "gloss": "गीता=गीता | हवन कुंड=हवन कुंड | मा=में | लकड़ी=लकड़ी | डाल=डाल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00121",
    "hindi_devanagari": "रेखा, माथे पर तिलक लगा!",
    "garhwali_devanagari": "रेखा, माथा पर टीको लगा!",
    "garhwali_roman": "rekhā, māthā par ṭīko lagā!",
    "pronunciation": "re-kha, ma-tha par ti-ko la-ga",
    "gloss": "रेखा=रेखा | माथा=माथे | पर=पर | टीको=तिलक | लगा=लगा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00122",
    "hindi_devanagari": "कमला, अखंड दीये की बाती बढ़ा!",
    "garhwali_devanagari": "कमला, अखंड ज्योति की लौ बढ़ा!",
    "garhwali_roman": "kamalā, akhaṇḍ jyoti kī lau baṛhā!",
    "pronunciation": "kam-la, a-khand jyo-ti ki lau ba-dha",
    "gloss": "कमला=कमला | अखंड ज्योति=अखंड दीये | की=की | लौ=बाती | बढ़ा=बढ़ा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00123",
    "hindi_devanagari": "दीपक, मंदिर में आसन बिछा!",
    "garhwali_devanagari": "दीपक, मंदिर मा आसन बिछा!",
    "garhwali_roman": "dīpak, maṃdir mā āsan bichhā!",
    "pronunciation": "di-pak, man-dir ma a-san bi-chha",
    "gloss": "दीपक=दीपक | मंदिर=मंदिर | मा=में | आसन=आसन | बिछा=बिछा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00124",
    "hindi_devanagari": "हरीश, कीर्तन में ढोलक बजा!",
    "garhwali_devanagari": "हरीश, कीर्तन मा ढोलक बजा!",
    "garhwali_roman": "harīsh, kīrtan mā ḍholak bajā!",
    "pronunciation": "ha-rish, kir-tan ma dho-lak ba-ja",
    "gloss": "हरीश=हरीश | कीर्तन=कीर्तन | मा=में | ढोलक=ढोलक | बजा=बजा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00125",
    "hindi_devanagari": "प्रकाश, भगवान का पावन स्मरण कर!",
    "garhwali_devanagari": "प्रकाश, भगवान कु सुमिराण कर!",
    "garhwali_roman": "prakāsh, bhagavān ku sumirāṇ kara!",
    "pronunciation": "pra-kash, bha-ga-van ku su-mi-ran kar",
    "gloss": "प्रकाश=प्रकाश | भगवान=भगवान | कु=का | सुमिराण=पावन स्मरण | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "festivals_religion",
    "register": "command",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-01",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00126",
    "hindi_devanagari": "नाति, शहर जाकर मन लगाकर पढ़!",
    "garhwali_devanagari": "नाति, शहर जाइक मन लगैक पढ़!",
    "garhwali_roman": "nāti, śahar jāik man lagaik paṛha!",
    "pronunciation": "na-ti, sha-har ja-ik man la-gaik padh",
    "gloss": "नाति=नाति | शहर=शहर | जाइक=जाकर | मन लगैक=मन लगाकर | पढ़=पढ़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00127",
    "hindi_devanagari": "बेटा दीपक, शहर में काम कर!",
    "garhwali_devanagari": "बेटु दीपक, शहर मा काम कर!",
    "garhwali_roman": "beṭu dīpak, śahar mā kām kara!",
    "pronunciation": "be-tu di-pak, sha-har ma kam kar",
    "gloss": "बेटु=बेटा | दीपक=दीपक | शहर=शहर | मा=में | काम कर=काम कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00128",
    "hindi_devanagari": "बच्ची सुनीता, गाँव की चिट्ठी लिख!",
    "garhwali_devanagari": "नौनि सुनीता, गौं की चिट्ठी लेख!",
    "garhwali_roman": "nauni sunītā, gau~ kī chiṭṭhī lekha!",
    "pronunciation": "nau-ni su-ni-ta, gaun ki chit-thi lekh",
    "gloss": "नौनि=बच्ची | सुनीता=सुनीता | गौं=गाँव | की=की | चिट्ठी=चिट्ठी | लेख=लिख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00129",
    "hindi_devanagari": "महेश, परदेस में रहकर मत रो!",
    "garhwali_devanagari": "महेश, परदेस मा रैक मत रौ!",
    "garhwali_roman": "mahesh, parades mā raik mat rau!",
    "pronunciation": "ma-hesh, par-des ma raik mat rau",
    "gloss": "महेश=महेश | परदेस=परदेस | मा=में | रैक=रहकर | मत=मत | रौ=रो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00130",
    "hindi_devanagari": "बबीता, नई सहेलियों के साथ हँस!",
    "garhwali_devanagari": "बबीता, नौ संग्याणियों दगड़ि हँस!",
    "garhwali_roman": "babītā, nau saṅgyāṇiyõ dagaṛi ha~sa!",
    "pronunciation": "ba-bi-ta, nau san-gyan-i-yon dag-di hans",
    "gloss": "बबीता=बबीता | नौ=नई | संग्याणियों=सहेलियों | दगड़ि=के साथ | हँस=हँस",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00131",
    "hindi_devanagari": "जगदीश, ऋषिकेश जाकर नौकरी ढूंढ!",
    "garhwali_devanagari": "जगदीश, ऋषिकेश जाइक नौकरी खोज!",
    "garhwali_roman": "jagadīsh, ṛṣhīkesh jāik naukarī khoja!",
    "pronunciation": "jag-dish, ri-shi-kesh ja-ik nau-kri khoj",
    "gloss": "जगदीश=जगदीश | ऋषिकेश=ऋषिकेश | जाइक=जाकर | नौकरी=नौकरी | खोज=ढूंढ",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ऋषिकेश",
        "type": "place",
        "copied_verbatim": true
      },
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00132",
    "hindi_devanagari": "ममता, कमरे में खाना बना!",
    "garhwali_devanagari": "ममता, कमरा मा खाणु बणा!",
    "garhwali_roman": "mamatā, kamarā mā khāṇu baṇā!",
    "pronunciation": "mam-ta, kam-ra ma kha-nu ba-na",
    "gloss": "ममता=ममता | कमरा=कमरे | मा=में | खाणु=खाना | बणा=बना",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00133",
    "hindi_devanagari": "हरीश, शाम को अपने कपड़े धो!",
    "garhwali_devanagari": "हरीश, संज्याळ अपणा लुगड़ा धो!",
    "garhwali_roman": "harīsh, sañjyāḷ apṇā lugaṛā dho!",
    "pronunciation": "ha-rish, san-jyal ap-na lug-da dho",
    "gloss": "हरीश=हरीश | संज्याळ=शाम को | अपणा=अपने | लुगड़ा=कपड़े | धो=धो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00134",
    "hindi_devanagari": "गीता, गाँव के रिश्तेदारों से मिल!",
    "garhwali_devanagari": "गीता, गौं का रिस्तेदारों दगड़ि मिल!",
    "garhwali_roman": "gītā, gau~ kā ristedārõ dagaṛi mila!",
    "pronunciation": "gi-ta, gaun ka ris-te-da-ron dag-di mil",
    "gloss": "गीता=गीता | गौं=गाँव | का=के | रिस्तेदारों=रिश्तेदारों | दगड़ि=से | मिल=मिल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00135",
    "hindi_devanagari": "विनोद, गाँव की सारि मत भूल!",
    "garhwali_devanagari": "विनोद, गौं की सारि मत भूल!",
    "garhwali_roman": "vinod, gau~ kī sāri mat bhūla!",
    "pronunciation": "vi-nod, gaun ki sa-ri mat bhul",
    "gloss": "विनोद=विनोद | गौं=गाँव | की=की | सारि=सारि/खेत | मत=मत | भूल=भूल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00136",
    "hindi_devanagari": "ज्वाँई, शहर में संभलकर रह!",
    "garhwali_devanagari": "ज्वाँई, शहर मा संभळिक रौ!",
    "garhwali_roman": "jwā~ī, śahar mā saṃbhaḷik rau!",
    "pronunciation": "jwan-i, sha-har ma sam-bha-lik rau",
    "gloss": "ज्वाँई=ज्वाँई | शहर=शहर | मा=में | संभळिक=संभलकर | रौ=रह",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00137",
    "hindi_devanagari": "रेखा, नेगी जी के घर जा!",
    "garhwali_devanagari": "रेखा, नेगी जी का घौर जा!",
    "garhwali_roman": "rekhā, negī jī kā ghaur jā!",
    "pronunciation": "re-kha, ne-gi ji ka ghaur ja",
    "gloss": "रेखा=रेखा | नेगी=नेगी | जी=जी | का=के | घौर=घर | जा=जा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "नेगी",
        "type": "person",
        "copied_verbatim": true
      },
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00138",
    "hindi_devanagari": "प्रकाश, दिल्ली जाने वाली बस पकड़!",
    "garhwali_devanagari": "प्रकाश, दिल्ली वळि बस पकड़!",
    "garhwali_roman": "prakāsh, dillī vaḷi bas pakaṛa!",
    "pronunciation": "pra-kash, dil-li va-li bas pak-ad",
    "gloss": "प्रकाश=प्रकाश | दिल्ली=दिल्ली | वळि=वाली | बस=बस | पकड़=पकड़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00139",
    "hindi_devanagari": "कमला, रेलवे स्टेशन पर टिकट खरीद!",
    "garhwali_devanagari": "कमला, स्टेशन पर टिकट खरीद!",
    "garhwali_roman": "kamalā, sṭeśan par ṭikaṭ kharīda!",
    "pronunciation": "kam-la, ste-shan par ti-kat kha-rid",
    "gloss": "कमला=कमला | स्टेशन=रेलवे स्टेशन | पर=पर | टिकट=टिकट | खरीद=खरीद",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00140",
    "hindi_devanagari": "दीपक, सड़क संभलकर पार कर!",
    "garhwali_devanagari": "दीपक, सड़क संभळिक पार कर!",
    "garhwali_roman": "dīpak, saṛak saṃbhaḷik pār kara!",
    "pronunciation": "di-pak, sa-dak sam-bha-lik par kar",
    "gloss": "दीपक=दीपक | सड़क=सड़क | संभळिक=संभलकर | पार कर=पार कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00141",
    "hindi_devanagari": "सुनीता, शाम को छात्रावास लौट आ!",
    "garhwali_devanagari": "सुनीता, संज्याळ हास्टल लौटिक ऐ!",
    "garhwali_roman": "sunītā, sañjyāḷ hāsṭal lauṭik ai!",
    "pronunciation": "su-ni-ta, san-jyal has-tal lau-tik ai",
    "gloss": "सुनीता=सुनीता | संज्याळ=शाम को | हास्टल=छात्रावास | लौटिक=लौट | ऐ=आ",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00142",
    "hindi_devanagari": "महेश, बड़े शहर में सावधान रह!",
    "garhwali_devanagari": "महेश, बडा शहर मा चेत रौ!",
    "garhwali_roman": "mahesh, baḍā śahar mā chet rau!",
    "pronunciation": "ma-hesh, ba-da sha-har ma chet rau",
    "gloss": "महेश=महेश | बडा=बड़े | शहर=शहर | मा=में | चेत रौ=सावधान रह",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00143",
    "hindi_devanagari": "बबीता, पढ़ाई पर पूरा ध्यान दे!",
    "garhwali_devanagari": "बबीता, पढ़ाई पर पूरो धियान दे!",
    "garhwali_roman": "babītā, paṛhāī par pūro dhiyān de!",
    "pronunciation": "ba-bi-ta, padh-a-i par pu-ro dhi-yan de",
    "gloss": "बबीता=बबीता | पढ़ाई=पढ़ाई | पर=पर | पूरो=पूरा | धियान=ध्यान | दे=दे",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00144",
    "hindi_devanagari": "जगदीश, मेट्रो रेल में जल्दी बैठ!",
    "garhwali_devanagari": "जगदीश, मेट्रो मा छिटो बैठ!",
    "garhwali_roman": "jagadīsh, meṭro mā chhiṭo baiṭha!",
    "pronunciation": "jag-dish, met-ro ma chhi-to baith",
    "gloss": "जगदीश=जगदीश | मेट्रो=मेट्रो रेल | मा=में | छिटो=जल्दी | बैठ=बैठ",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00145",
    "hindi_devanagari": "ममता, अपनी बोली कभी मत भूल!",
    "garhwali_devanagari": "ममता, अपणि बोली कबै मत भूल!",
    "garhwali_roman": "mamatā, apṇi bolī kabai mat bhūla!",
    "pronunciation": "mam-ta, ap-ni bo-li ka-bai mat bhul",
    "gloss": "ममता=ममता | अपणि=अपनी | बोली=बोली | कबै मत=कभी मत | भूल=भूल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00146",
    "hindi_devanagari": "हरीश, दफ्तर समय पर हमेशा पहुँच!",
    "garhwali_devanagari": "हरीश, दफ्तर समै पर सदनी पुँच!",
    "garhwali_roman": "harīsh, daphtar samai par sadanī puñcha!",
    "pronunciation": "ha-rish, daf-tar sa-mai par sad-ni punch",
    "gloss": "हरीश=हरीश | दफ्तर=दफ्तर | समै पर=समय पर | सदनी=हमेशा | पुँच=पहुँच",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00147",
    "hindi_devanagari": "गीता, रात को दरवाजा बंद कर!",
    "garhwali_devanagari": "गीता, रति मा द्वारी बन्द कर!",
    "garhwali_roman": "gītā, rati mā dwārī band kara!",
    "pronunciation": "gi-ta, ra-ti ma dwa-ri band kar",
    "gloss": "गीता=गीता | रति=रात | मा=को | द्वारी=दरवाजा | बन्द कर=बंद कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00148",
    "hindi_devanagari": "विनोद, किराए के कमरे की सफाई कर!",
    "garhwali_devanagari": "विनोद, कमरा की सफाई कर!",
    "garhwali_roman": "vinod, kamarā kī saphāī kara!",
    "pronunciation": "vi-nod, kam-ra ki sa-pha-i kar",
    "gloss": "विनोद=विनोद | कमरा=कमरे | की=की | सफाई=सफाई | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00149",
    "hindi_devanagari": "रेखा, अनजान व्यक्ति से बात मत कर!",
    "garhwali_devanagari": "रेखा, अनजाण मनखि दगड़ि बात मत कर!",
    "garhwali_roman": "rekhā, anajāṇ manakhi dagaṛi bāt mat kara!",
    "pronunciation": "re-kha, an-jan man-khi dag-di bat mat kar",
    "gloss": "रेखा=रेखा | अनजाण=अनजान | मनखि=व्यक्ति | दगड़ि=से | बात=बात | मत=मत | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00150",
    "hindi_devanagari": "प्रकाश, जेब में कुछ पैसे रख!",
    "garhwali_devanagari": "प्रकाश, खिस्या मा रुप्या धर!",
    "garhwali_roman": "prakāsh, khisyā mā rupyā dhara!",
    "pronunciation": "pra-kash, khi-sya ma rup-ya dhar",
    "gloss": "प्रकाश=प्रकाश | खिस्या=जेब | मा=में | रुप्या=पैसे | धर=रख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00151",
    "hindi_devanagari": "कमला, शहर में गर्म चाय पी!",
    "garhwali_devanagari": "कमला, शहर मा ताती चा पी!",
    "garhwali_roman": "kamalā, śahar mā tātī chā pī!",
    "pronunciation": "kam-la, sha-har ma ta-ti cha pi",
    "gloss": "कमला=कमला | शहर=शहर | मा=में | ताती=गर्म | चा=चाय | पी=पी",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00152",
    "hindi_devanagari": "दीपक, गाँव की याद में मत रो!",
    "garhwali_devanagari": "दीपक, गौं की याद मा मत रौ!",
    "garhwali_roman": "dīpak, gau~ kī yād mā mat rau!",
    "pronunciation": "di-pak, gaun ki yad ma mat rau",
    "gloss": "दीपक=दीपक | गौं=गाँव | की=की | याद=याद | मा=में | मत=मत | रौ=रो",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00153",
    "hindi_devanagari": "सुनीता, माँ से रोज बात कर!",
    "garhwali_devanagari": "सुनीता, ब्वै दगड़ि रोज बात कर!",
    "garhwali_roman": "sunītā, bwai dagaṛi roj bāt kara!",
    "pronunciation": "su-ni-ta, bwai dag-di roj bat kar",
    "gloss": "सुनीता=सुनीता | ब्वै=माँ | दगड़ि=से | रोज=रोज | बात=बात | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00154",
    "hindi_devanagari": "महेश, शहर के भारी प्रदूषण से बच!",
    "garhwali_devanagari": "महेश, शहर का धूँवा बटि बच!",
    "garhwali_roman": "mahesh, śahar kā dhū~vā baṭi bacha!",
    "pronunciation": "ma-hesh, sha-har ka dhun-wa ba-ti bach",
    "gloss": "महेश=महेश | शहर=शहर | का=के | धूँवा=प्रदूषण | बटि=से | बच=बच",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00155",
    "hindi_devanagari": "बबीता, सुबह जल्दी उठकर व्यायाम कर!",
    "garhwali_devanagari": "बबीता, फजिर उठिक ब्यायाम कर!",
    "garhwali_roman": "babītā, phajir uṭhik byāyām kara!",
    "pronunciation": "ba-bi-ta, pha-jir uth-ik bya-yam kar",
    "gloss": "बबीता=बबीता | फजिर=सुबह | उठिक=उठकर | ब्यायाम=व्यायाम | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00156",
    "hindi_devanagari": "जगदीश, शहर की दुकान से सामान ला!",
    "garhwali_devanagari": "जगदीश, दुकान बटि सामान ला!",
    "garhwali_roman": "jagadīsh, dukān baṭi sāmān lā!",
    "pronunciation": "jag-dish, du-kan ba-ti sa-man la",
    "gloss": "जगदीश=जगदीश | दुकान=दुकान | बटि=से | सामान=सामान | ला=ला",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00157",
    "hindi_devanagari": "ममता, छुट्टी में पहाड़ घूमने आ!",
    "garhwali_devanagari": "ममता, छुट्टी मा पहाड़ घुमणा ऐ!",
    "garhwali_roman": "mamatā, chhuṭṭī mā pahāṛ ghumaṇā ai!",
    "pronunciation": "mam-ta, chhut-ti ma pa-had ghum-na ai",
    "gloss": "ममता=ममता | छुट्टी=छुट्टी | मा=में | पहाड़ घुमणा=पहाड़ घूमने | ऐ=आ",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00158",
    "hindi_devanagari": "हरीश, परीक्षा में कठिन परिश्रम कर!",
    "garhwali_devanagari": "हरीश, परीक्षा मा खूब मेहनत कर!",
    "garhwali_roman": "harīsh, parīkṣhā mā khūb mehanat kara!",
    "pronunciation": "ha-rish, pa-rik-sha ma khub meh-nat kar",
    "gloss": "हरीश=हरीश | परीक्षा=परीक्षा | मा=में | खूब मेहनत=कठिन परिश्रम | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00159",
    "hindi_devanagari": "गीता, पहाड़ी दाल का प्रचार कर!",
    "garhwali_devanagari": "गीता, पहाड़ी दाळ कु परचार कर!",
    "garhwali_roman": "gītā, pahāṛī dāḷ ku parachār kara!",
    "pronunciation": "gi-ta, pa-ha-di dal ku par-char kar",
    "gloss": "गीता=गीता | पहाड़ी=पहाड़ी | दाळ=दाल | कु=का | परचार=प्रचार | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "गीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00160",
    "hindi_devanagari": "विनोद, भीड़ में हाथ मत छोड़!",
    "garhwali_devanagari": "विनोद, भीड़ मा हाथ मत छोड़!",
    "garhwali_roman": "vinod, bhīṛ mā hāth mat chhoṛa!",
    "pronunciation": "vi-nod, bhid ma hath mat chhod",
    "gloss": "विनोद=विनोद | भीड़=भीड़ | मा=में | हाथ=हाथ | मत=मत | छोड़=छोड़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "विनोद",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00161",
    "hindi_devanagari": "रेखा, अपने सहकर्मियों की मदद कर!",
    "garhwali_devanagari": "रेखा, अपणा साथ्यों की मदद कर!",
    "garhwali_roman": "rekhā, apṇā sāthyõ kī madad kara!",
    "pronunciation": "re-kha, ap-na sath-yon ki ma-dad kar",
    "gloss": "रेखा=रेखा | अपणा साथ्यों=सहकर्मियों | की=की | मदद=मदद | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "रेखा",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00162",
    "hindi_devanagari": "प्रकाश, शाम को पार्क में टहल!",
    "garhwali_devanagari": "प्रकाश, संज्याळ पार्क मा हिंड!",
    "garhwali_roman": "prakāsh, sañjyāḷ pārk mā hiṇḍa!",
    "pronunciation": "pra-kash, san-jyal park ma hind",
    "gloss": "प्रकाश=प्रकाश | संज्याळ=शाम को | पार्क=पार्क | मा=में | हिंड=टहल",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "प्रकाश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00163",
    "hindi_devanagari": "कमला, अपनी संस्कृति हमेशा याद रख!",
    "garhwali_devanagari": "कमला, अपणि संस्कृति सदनी याद धर!",
    "garhwali_roman": "kamalā, apṇi saṃskṛti sadanī yād dhara!",
    "pronunciation": "kam-la, ap-ni san-skri-ti sad-ni yad dhar",
    "gloss": "कमला=कमला | अपणि=अपनी | संस्कृति=संस्कृति | सदनी=हमेशा | याद धर=याद रख",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "कमला",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00164",
    "hindi_devanagari": "दीपक, बस की कतार में खड़ा रह!",
    "garhwali_devanagari": "दीपक, बस की लाइन मा ठाड़ो रौ!",
    "garhwali_roman": "dīpak, bas kī lāin mā ṭhāṛo rau!",
    "pronunciation": "di-pak, bas ki line ma tha-do rau",
    "gloss": "दीपक=दीपक | बस=बस | की=की | लाइन=कतार | मा=में | ठाड़ो रौ=खड़ा रह",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "दीपक",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00165",
    "hindi_devanagari": "सुनीता, अस्पताल में मास्क पहनकर जा!",
    "garhwali_devanagari": "सुनीता, अस्पताल मा मास्क पैरिक जा!",
    "garhwali_roman": "sunītā, aspatāl mā māsk pairik jā!",
    "pronunciation": "su-ni-ta, as-pa-tal ma mask pai-rik ja",
    "gloss": "सुनीता=सुनीता | अस्पताल=अस्पताल | मा=में | मास्क=मास्क | पैरिक=पहनकर | जा=जा",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "सुनीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00166",
    "hindi_devanagari": "महेश, शहर में अपना खर्च कम कर!",
    "garhwali_devanagari": "महेश, शहर मा अपणो खर्ची कम कर!",
    "garhwali_roman": "mahesh, śahar mā apṇo kharchī kam kara!",
    "pronunciation": "ma-hesh, sha-har ma ap-no khar-chi kam kar",
    "gloss": "महेश=महेश | शहर=शहर | मा=में | अपणो=अपना | खर्ची=खर्च | कम कर=कम कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU",
      "postposition_locative_ma"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "महेश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00167",
    "hindi_devanagari": "बबीता, बैंक का फॉर्म सावधानी से भर!",
    "garhwali_devanagari": "बबीता, बैंक कु फार्म होस से भर!",
    "garhwali_roman": "babītā, baiṅk ku phārm hos se bhara!",
    "pronunciation": "ba-bi-ta, baink ku farm hos se bhar",
    "gloss": "बबीता=बबीता | बैंक=बैंक | कु=का | फार्म=फॉर्म | होस से=सावधानी से | भर=भर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "बबीता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00168",
    "hindi_devanagari": "जगदीश, कमरे की खिड़की खुली मत छोड़!",
    "garhwali_devanagari": "जगदीश, कमरा की मोरी खुळी मत छोड़!",
    "garhwali_roman": "jagadīsh, kamarā kī morī khuḷī mat chhoṛa!",
    "pronunciation": "jag-dish, kam-ra ki mo-ri khu-li mat chhod",
    "gloss": "जगदीश=जगदीश | कमरा=कमरे | की=की | मोरी=खिड़की | खुळी=खुली | मत=मत | छोड़=छोड़",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "जगदीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00169",
    "hindi_devanagari": "ममता, शाम को दूध ला!",
    "garhwali_devanagari": "ममता, संज्याळ दूध ला!",
    "garhwali_roman": "mamatā, sañjyāḷ dūdh lā!",
    "pronunciation": "mam-ta, san-jyal dudh la",
    "gloss": "ममता=ममता | संज्याळ=शाम को | दूध=दूध | ला=ला",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "ममता",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  },
  {
    "id": "V3-B12-00170",
    "hindi_devanagari": "हरीश, छोटे भाई की अच्छी देखभाल कर!",
    "garhwali_devanagari": "हरीश, ल्हुका भाई की भली सम्हाळ कर!",
    "garhwali_roman": "harīsh, lhukā bhāī kī bhalī samhāḷ kara!",
    "pronunciation": "ha-rish, lhu-ka bha-i ki bha-li sam-hal kar",
    "gloss": "हरीश=हरीश | ल्हुका=छोटे | भाई=भाई | की=की | भली सम्हाळ=अच्छी देखभाल | कर=कर",
    "grammar_tags": [
      "imperative_mood",
      "imperative_tu",
      "MORPH-IMP-TU"
    ],
    "domain": "migration_city",
    "register": "child_directed",
    "honorific_tier": "tu",
    "dialect": "srinagariya_central",
    "dialect_variant_note": null,
    "entities": [
      {
        "surface": "हरीश",
        "type": "person",
        "copied_verbatim": true
      }
    ],
    "length_bucket": "short_3_6",
    "difficulty": "easy",
    "source_rule": "imperative_mood",
    "confidence": "high",
    "needs_native_review": false,
    "code_mixed": false,
    "cell_id": "C-IMPERATIVE-TU-02",
    "batch_id": "B-12",
    "provenance_type": "synthetic_grammar_constrained_v3",
    "human_verified": false,
    "training_ready_gold": false
  }
]

def build_batch_12():
    out_path = Path('data/staging/v3_candidates/B-12.raw.json')
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(RECORDS, f, ensure_ascii=False, indent=2)
    print(f'Wrote {len(RECORDS)} records to {out_path}')

if __name__ == '__main__':
    build_batch_12()
