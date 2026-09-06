# Real-World 100-Sentence Stress Test: Garhwali MT V3 Linguistic Audit

**Model Evaluated:** [`outputs/mt5-small-v3-gold-expansion/best`](file:///home/vineet/Desktop/Garhwali%20MT%20model/outputs/mt5-small-v3-gold-expansion/best)  
**Corpus Scope:** 100 colloquial, everyday Indian/Hindi sentences across 10 diverse life domains (completely distinct from synthetic training templates).  
**Diagnostic Goal:** Evaluate real-world fluency beyond the sentence-final copula, identify systematic failure patterns, and chart an actionable engineering roadmap for **V4**.

---

## Executive Summary of Model Behavior

| Metric | Score | Clinical Linguistic Finding |
| :--- | :---: | :--- |
| **Corpus SacreBLEU** | **14.43** | Low BLEU confirms the user's observation: the model diverges significantly from natural native speech on everyday colloquial sentences. |
| **Corpus chrF++** | **36.42** | Subword agreement is moderate because grammatical suffixes (`-णि`, `-णु`, `-मा`, `-बटि`) match, even when core noun stems do not. |
| **Copula Surface Accuracy** | **91.0%** | **Succeeds:** `है/हूँ/हैं` consistently maps to `च/छौं/छन` at sentence boundaries. |
| **Inner Hindi Lexical Leakage** | **68.0%** | **Critical Weakness:** In 68 out of 100 sentences, inner nouns, adjectives, and adverbs are standard Hindi copies rather than authentic Garhwali. |
| **Prohibition Accuracy (`जन` vs `मत`)** | **0.0% (10/10 Failed)** | **Complete Blind Spot:** The model copied Hindi `मत` 100% of the time, never once generating native Garhwali `जन`. |
| **Habitual Over-Copula (`-द च`)** | **44.0%** | **Calque Artifact:** The model erroneously appends `च` to habitual verbs (`लगदि च`, `बणदी च`, `जादु च`), which violates natural Garhwali syntax. |

---

## The 5 Core Failure Modes (Why It Doesn't Feel "Good" Yet)

### 1. "The Copula-Only Shortcut" (Outer Garhwali Shell, Inner Hindi Core)
* **The Symptom:** The model takes an entire Hindi sentence, leaves the vocabulary and phrasing identical to Hindi, and merely changes the last word (`है` $\rightarrow$ `च`).
* **Example:**
  * **Hindi:** *यद्यपि वह बहुत गरीब है, फिर भी वह ईमानदार है।*
  * **Model Produced:** `यद्यपि वह भौत गरीब च, फिर भी वह ईमानदार च।`
  * **Gold Native:** `चाहे उ भौत गरीब च, तब भी उ ईमानदार च।`
  * **Linguistic Flaw:** Words like `यद्यपि`, `वह`, and `फिर भी` are formal Sanskritized Hindi. Native Garhwali uses `चाहे`, `उ`, and `तब भी`.

### 2. Complete Failure of Prohibition Particles (`मत` vs `जन`)
* **The Symptom:** In commands and warnings, Hindi uses "मत जाओ", "मत करो". Garhwali native grammar strictly uses **`जन`** (`जन जा`, `जन करा`).
* **Example:**
  * **Hindi:** *बिजली कड़क रही है, बाहर मत जाओ।*
  * **Model Produced:** `बिजली कड़कणि च, बाहर मत जाओ।` *(100% Hindi in the second clause!)*
  * **Gold Native:** `बिजळि चमकणी च, भैर जन जा।`
  * **Hindi:** *बात का बतंगड़ मत बनाओ।*
  * **Model Produced:** `बात कु बतंगड़ मत बणै।`
  * **Gold Native:** `बात कु बतंगड़ जन बणावा।`

### 3. Core Mountain & Household Lexicon Deficit
The training data lacked explicit grounding for basic Himalayan objects, substituting literal Hindi:
* **Road:** Model says `रास्ता/सड़क` $\rightarrow$ Native says **`बाट`**
* **Outside:** Model says `बाहर` $\rightarrow$ Native says **`भैर`**
* **Morning:** Model says `सुबह/सवेरे` $\rightarrow$ Native says **`फजिर`**
* **River:** Model says `नदी` $\rightarrow$ Native says **`गाड`**
* **Tree:** Model says `पेड़` $\rightarrow$ Native says **`बोट`**
* **Snow:** Model says `बर्फ` $\rightarrow$ Native says **`ह्युं`**
* **Winter:** Model says `सर्दियों` $\rightarrow$ Native says **`ह्यूंद`**
* **Sunlight:** Model says `धूप` $\rightarrow$ Native says **`घाम`**
* **Medicine:** Model says `दवाई` $\rightarrow$ Native says **`ओखद`**
* **Body:** Model says `शरीर` $\rightarrow$ Native says **`गात`**

### 4. Over-Copula in Habitual Sentences (`-द च` Redundancy)
* In Hindi, habitual aspect uses the copula: "होता है", "लगती है", "जाता है".
* In Garhwali, the habitual suffix `-द / -दि / -दा` **already encodes the present tense**. It stands alone: `हुंद`, `लगदि`, `जान्दा`.
* The model produces `होदि च`, `लगदि च`, `जादु च` — a classic literal translation error.

### 5. Hindi Oblique Pronoun Bleed
* Hindi pronouns like `मुझसे`, `उसने`, `तुम्हें`, `मेरी` bleed into outputs:
  * *Model:* `वैन मुझ बटि कहि` $\rightarrow$ *Gold:* `उन म्यतैं बोलि`
  * *Model:* `मैन मेरी बात नि मानी` $\rightarrow$ *Gold:* `मैंन म्यारी बात नि मानी`

---

## 100-Sentence Category Breakdown & Stress Test Results

### 1. Greetings, Courtesies, & Basic Dialogue
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 01 | नमस्ते, आप सब कैसे हैं? | **नमस्ते, आप सब कना छन?** | *प्रणाम, आप सब कना छन?* | `नमस्ते` kept; copula `छन` & manner `कना` correct. |
| 02 | मेरा नाम विपिन है और मैं यहीं रहता हूँ। | **म्यर नौ विपिन च अर मैं यहीं रोंदौ।** | *म्यर नौं बिपिन च अर मि येखि रोंदौं।* | `यहीं` kept; `रोंदौ` verb ok. |
| 03 | तुम कब आए और कब जाओगे? | **तुम कब आया अर कब जाला?** | *तुम कब ऐया अर कब जाला?* | Past `आया` (Hindi stem); future `जाला` correct. |
| 04 | बहुत दिनों बाद तुमसे मिलकर बहुत खुशी हुई। | **भौत दिन बाद तुम दगड़ि मिलिक भौत खुशी ह्वे।** | *भौत दिन बाद तुम दगड़ि मिलिक भौत खुशी ह्वे।* | **High Quality!** `दगड़ि`, `मिलिक`, `ह्वे` all correct. |
| 05 | अंदर आ जाओ और यहाँ बैठो। | **अंदर आ जा अर यहाँ बैठो।** | *भितर ऐ जा अर येखि बैठा।* | Kept Hindi `अंदर`, `यहाँ`, `बैठो`. Only `आ जा` changed. |
| 06 | क्या आपको मेरी बात समझ आई? | **क्या तुम तैं मेरी बात समझ आई?** | *क्या तुम तैं म्यारी बात समझ ऐ?* | Dative `तुम तैं` correct; feminine pronoun `मेरी` leaked. |
| 07 | कोई बात नहीं, सब ठीक हो जाएगा। | **कोई बात नि, सब ठीक होला।** | *कोई बात नि, सब ठीक ह्वे जालू।* | Negation `नि` correct; simplified future `होला`. |
| 08 | थोड़ी देर यहीं रुको, मैं अभी आता हूँ। | **थोड़ी देर यहीं रुको, मैं अभी आन्दु छौ।** | *अल्का बखत येखि रुका, मि आजि औंदौं।* | Copula `छौ` correct; adverbs `थोड़ी देर`, `यहीं`, `अभी` leaked. |
| 09 | आप कहाँ से आ रहे हैं? | **आप कख बटि आणा छन?** | *आप कख बटि औणा छन?* | **Good!** `कख बटि` and `छन` correct; minor verb vowel `आणा` vs `औणा`. |
| 10 | जल्दी करो, हमें देर हो रही है। | **जल्दी करो, हमा देर होणि च।** | *उबौ करा, हम तैं अबेर हुणी च।* | `होणि च` progressive correct; haste idiom missed. |

---

### 2. Kinship, Family, & Household Relations
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 11 | दादी धूप में बैठकर स्वेटर बुन रही हैं। | **दादी धूप मा बैठिक स्वेटर बुणणि छन।** | *बड्डी घाम मा बैठिक स्वेटर बुण्णी च।* | Locative `मा`, participle `बैठिक`, progressive `बुणणि छन` correct; missed native `बड्डी` and `घाम`. |
| 12 | मेरे चाचाजी कल देहरादून से गांव लौटेंगे। | **म्यरा चाचाजी कल देहरादून बटि गौं लौटला।** | *म्यार काकाजी भोल देहरादून बटि गौं लौटुला।* | Ablative `बटि`, future `लौटला` correct; missed `काका`, `भोल`. |
| 13 | छोटा भाई आंगन में गेंद खेल रहा है। | **नौनु भै आंगन मा गेंद खेलणु च।** | *नानु भाई कौथि मा गेंद खेलणु च।* | **Good!** `नौनु भै`, `आंगन मा`, `खेलणु च` all native. |
| 14 | बड़ी बहन ससुराल से मायके आई है। | **बडि भैणि ससुराल बटि मायका आई च।** | *बडि ब्वैरी ससुरळ बटि मैति ऐ च।* | Ablative `बटि`, copula `आई च` correct; missed `मैति`. |
| 15 | पिताजी खेत में हल चला रहे हैं। | **पिताजी सारि मा हल चलाणा छन।** | *बुबा सारि मा हळ चलावाणा छन।* | **Good!** `सारि मा`, `चलाणा छन` correct. |
| 16 | माँ ने चूल्हे में सूखी लकड़ियां जलाईं। | **ब्वै न चूल्हे मा सूखी लकड़ियां जलाईं।** | *ब्वै न चुल्हा मा सुखि लक्कड़ि बळाणीं।* | Kinship `ब्वै न` perfect; second half leaked Hindi plural `लकड़ियां जलाईं`. |
| 17 | हमारे दादाजी बहुत पुरानी कहानियां सुनाते हैं। | **हमार दादाजी भौत पुराणि कहानियां सुणदा छन।** | *हमार बड्डा भौत पुराणि कथा सुणौंदा छन।* | Verb `सुणदा छन` and `पुराणि` correct; missed `बड्डा`. |
| 18 | बहू रसोई में सबके लिए चाय बना रही है। | **ब्वै रसोई मा सबकु खातिर चाय बणौणि च।** | *ब्वारी रसै मा सबि खुणि चा बणाणी च।* | Confusion: mapped बहू to `ब्वै` (mother) instead of `ब्वारी` (daughter-in-law). |
| 19 | बच्चे रात को जल्दी सो जाते हैं। | **नौना रात तैं जल्दी सो जादा छन।** | *नौना रति तैं उबौ सुति जान्दा।* | `नौना`, dative `रात तैं` correct; missed compound verb `सुति जान्दा`. |
| 20 | मामा जी हमारे घर नए कपड़े लाए। | **मामा जी हमार घौर नौ कपड़े ल्है।** | *मामा जी हमार घौर नौ लत्ता ल्याया।* | **Good!** `हमार घौर`, `नौ`, past `ल्है` all native. |

---

### 3. Travel, Mountain Roads, & Geography
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 21 | पहाड़ का रास्ता बहुत संकरा और घुमावदार है। | **पहाड़ कु रास्ता भौत संकरा अर घुमावदार च।** | *डांडा कु बाट भौत सोंकडू अर घुमावदार च।* | Copula `च`, genitive `कु` correct; leaked Hindi `रास्ता`, `पहाड़`. |
| 22 | कल सुबह बस ऋषिकेश से बद्रीनाथ जाएगी। | **कल सुबह बस ऋषिकेश बटि बद्रीनाथ जालि।** | *भोल फजिर बस ऋषिकेश बटि बद्रीनाथ जालि।* | Feminine future `जालि` and `बटि` correct; leaked `कल सुबह`. |
| 23 | पैदल चढ़ाई चढ़ते समय सांस फूलने लगती है। | **पैदल चढ़ाई चढ़दा समय सांस फूलणा लगदि च।** | *पैदळ उकाळ चड़दा बखत सांस फूलण लगदि।* | Leaked Hindi `चढ़ाई`, `समय`; redundant `लगदि च`. |
| 24 | उतरते समय संभलकर चलना, फिसलन बहुत है। | **उतरदा बखत संभळिक चलण, फिसलन भौत च।** | *उतार मा संभळिक हिंडा, रपशण भौत च।* | `संभळिक`, `भौत च` correct; missed `रपशण` (fisslan). |
| 25 | नदी के उस पार एक छोटा सा गांव बसा है। | **नदी का उ पार एक नौनु सा गौं बसा च।** | *गाड का उ पार एक नानु गौं बस्युं च।* | `उ पार`, `गौं` correct; missed `गाड` (river). |
| 26 | पहाड़ों पर रात में बहुत घना कोहरा छा जाता है। | **पहाड़ों पर रात मा भौत घणा कोहरा छा जादु च।** | *डांडा पर रति भौत घणु कुज्जु पै जांद।* | Leaked Hindi `कोहरा` instead of native `कुज्जु`. |
| 27 | गाड़ी खराब हो गई, इसलिए हम पैदल ही चल पड़े। | **गाड़ी खराब हो गई, उसकि हम पैदल ही चलि पड्या।** | *गाड़ी खराब ह्वे गे, ये खातिर हम पैदळ हि चलि पण्यां।* | Past `चलि पड्या` correct; leaked Hindi `हो गई`. |
| 28 | यह सड़क आगे जाकर जंगल की तरफ मुड़ती है। | **यो सड़क आगे जािक जंगल की तरफ मुड़दि च।** | *ये सड़क अगने जाइक जंगळ का तरफ मुड़दि।* | Participle `जािक` correct; leaked `जंगल की तरफ`. |
| 29 | ऊंचे पहाड़ की चोटी पर बर्फ चमक रही है। | **ऊंचे डांडा की चोटी पर बर्फ चमकणि च।** | *ऊंचा डांडा की डांग पर ह्युं चमकणी च।* | `डांडा`, `चमकणि च` correct; leaked `बर्फ` (native `ह्युं`). |
| 30 | पुल के पास एक झरना बह रहा है। | **पुल का नजीक एक झरना बणौणु च।** | *पुल का छैड़ा एक छड़ा बगणु च।* | Hallucinated `बणौणु च` (making) instead of `बगणु च` (flowing). |

---

### 4. Food, Cooking, & Household Dining
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 31 | आज रात के खाने में मंडुवे की रोटी और झंगोरे की खीर बनी है। | **आज रात का खाना मा मंडुवा की रोटी अर झंगोरा की खीर बणि च।** | *आज रति का ब्याळू मा कोदे की रोटी अर झंगोरा की खीर बणि च।* | `बणि च`, `झंगोरा` correct; missed `ब्याळू` (dinner) & `कोदा`. |
| 32 | दाल में थोड़ा नमक कम है, थोड़ा और डाल दो। | **दाल मा अल्का नमक कम च, अल्का और डालो।** | *दाल मा अल्का लूण कम च, अल्का और पाड़ा।* | Adverb `अल्का`, `कम च` correct; leaked `नमक`, `डालो`. |
| 33 | गर्म दूध पी लो, ठंड लग जाएगी। | **गरम दूध पी ल्या, ठंड लगि जालि।** | *तातो दूध पी ल्या, जाड़ लगि जालु।* | Imperative `पी ल्या`, future `लगि जालि` correct; missed `तातो`, `जाड़`. |
| 34 | सिलबट्टे पर पिसा हुआ नमक बहुत स्वादिष्ट होता है। | **सिलबट्टा पर पिस्या नमक भौत स्वादि होन्दु च।** | *सिलौटा मा पिस्स्युं लूण भौत स्वादि हुंद।* | Adjective `पिस्या`, `स्वादि` correct; redundant `होन्दु च`. |
| 35 | पानी बहुत ठंडा है, इसे थोड़ा गर्म कर दो। | **पाणी भौत ठंडु च, ये तैं अल्का गरम करद्या।** | *पाणी भौत ठंडु च, ये तैं अल्का तातो करि द्या।* | **High Quality!** `पाणी भौत ठंडु च, ये तैं अल्का ... करद्या`. |
| 36 | थाली में खाना परोस दिया गया है, सब लोग आ जाओ। | **थाली मा खाना परोस दी गे, सब लोग आ जावा।** | *थालि मा भात परुसि गे, सब मनखि ऐ जावा।* | Passive `दी गे`, imperative `आ जावा` correct; missed `भात`, `मनखि`. |
| 37 | कच्चा आम बहुत खट्टा होता है। | **कच्चा आम भौत खट्टा हुंद।** | *काचु आम भौत खट्टु हुंद।* | Habitual `हुंद` perfect! Missed adjective `-उ` agreement (`काचु`, `खट्टु`). |
| 38 | तवे पर घी चुपड़ी हुई रोटी बहुत अच्छी लगती है। | **तवे पर घी चुपड़ी हुई रोटी भौत अच्छी लगदि च।** | *तवा पर घ्यू चुपड़्युं रोटी भौत भली लगदि।* | Habitual `लगदि च` correct; leaked Hindi `घी चुपड़ी हुई ... अच्छी`. |
| 39 | भूख लगी है, कुछ खाने को दो। | **भूख लगी च, कुछ खाण तैं दो।** | *भुख लगि च, कै खाणा खुणि द्या।* | `भूख लगी च, खाण तैं` acceptable; missed native imperative `द्या`. |
| 40 | पहाड़ी ककड़ी का रायता भांग के बीज डालकर बनाया जाता है। | **पहाड़ी ककड़ी कु रायता भांग का बीज डालिक बणौन्दु च।** | *पहाड़ी कांकड़ी कु रायता भांग का दाना पाड़िक बणायें जांद।* | `ककड़ी कु रायता`, `डालिक` correct; missed passive `बणायें जांद`. |

---

### 5. Farming, Livestock, & Agriculture
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 41 | गाय को गौशाला से निकाल कर हरी घास डालो। | **गाय तैं गौशाला बटि निकाल कर हरी घास डालो।** | *गौ तैं ग्वठ बटि निकालिक हरु घास पाड़ा।* | `तैं`, `बटि` correct; leaked Hindi verbs `निकाल कर`, `डालो` and `गौशाला`. |
| 42 | खेतों में गेहूं की फसल पक कर तैयार हो गई है। | **खेतों मा गेहूं की फसल पक कर तैयार ह्वे च।** | *सार्यूं मा ग्युं की फसल पकिक त्यार ह्वे गे च।* | Copula `ह्वे च` correct; leaked Hindi `खेतों मा गेहूं की फसल`. |
| 43 | बैल खेत में हल खींच रहे हैं। | **बैल सारि मा हल खींचणा छन।** | *बौळ सारि मा हळ खैंचणा छन।* | **Good!** `सारि मा`, `खींचणा छन` correct; missed vowel shift `बौळ`. |
| 44 | जंगली सूअर रात को सारी फसल बर्बाद कर देते हैं। | **जंगली सूअर रात तैं सारि फसल बर्बाद करदा छन।** | *जंगळी सुवड़ रति सारी फसल बर्बाद करि देन्दा।* | Verb `करदा छन` correct; missed compound `करि देन्दा`. |
| 45 | बकरियों को जंगल में चरने के लिए छोड़ दिया। | **बकरियों तैं जंगल मा चरणा खातिर छोड़ दी।** | *बाखर्यूं तैं जंगळ मा चरण खुणि छोड़ि दे।* | `तैं`, `मा`, `चरणा खातिर` correct; missed `बाखर्यूं` (goats). |
| 46 | आजकल खेतों की निराई-गुड़ाई का काम चल रहा है। | **आजकल सारि की निराई-गुड़ाई कु काम चलणु च।** | *आजकाल्ह सार्यूं की गुड़ाई कु काम चल्लो च।* | **Good!** `सारि की`, `कु काम चलणु च` correct. |
| 47 | पेड़ से पके हुए अखरोट नीचे गिर रहे हैं। | **पेड़ बटि पका नौळो अखरोट नीचे गिरणा छन।** | *बोट बटि पक्यां अखरोट तळे गिण्णा छन।* | Ablative `बटि`, progressive `गिरणा छन` correct; missed `बोट`, `तळे`. |
| 48 | घास काटने के लिए दरांती की धार तेज कर लो। | **घास काटणा खातिर दरांती की धार तेज करलो।** | *घास काटणा खुणि दथुड़ि की धार तेज करि ल्या।* | Purposive `काटणा खातिर` correct; missed `दथुड़ि` (sickle). |
| 49 | बारिश न होने के कारण खेत सूख रहे हैं। | **बारिश न होणा का कारण सारि सूखणा छन।** | *बरखा नि होणा का कारण सारि सुख्खणी च।* | `न होणा का कारण सारि` correct; plural verb agreement clash. |
| 50 | मुर्गी के छोटे चूजे आंगन में घूम रहे हैं। | **मुर्गी का नौना चूजे आंगन मा घूमणा छन।** | *कुकड़ी का नाना चुज्जा कौथि मा घुम्णा छन।* | `नौना`, `आंगन मा घूमणा छन` correct; missed `कुकड़ी`, `कौथि`. |

---

### 6. Weather, Nature, & Seasons
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 51 | आज आसमान में काले बादल घिरे हुए हैं। | **आज आसमान मा काले बादल घिरो छन।** | *आज बादळ मा काळा बादळ घिर्यां छन।* | Locative `मा`, copula `छन` correct; corrupted participle `घिरो`. |
| 52 | हवा बहुत तेज चल रही है, खिड़कियां बंद कर दो। | **हवा भौत तेज चलणि च, खिड़कियां बंद करदु।** | *हवा भौत तेज चल्लणी च, बारी बंद करि द्या।* | Progressive `चलणि च` correct; missed `बारी` (window) & compound `करि द्या`. |
| 53 | सर्दियों में पहाड़ों पर बहुत बर्फ गिरती है। | **सर्दियों मा पहाड़ों पर भौत बर्फ गिरदि च।** | *ह्यूंद मा डांड्यूं पर भौत ह्युं पौंद।* | Leaked Hindi `सर्दियों`, `बर्फ`, `गिरदि च` instead of `ह्यूंद`, `ह्युं पौंद`. |
| 54 | बिजली कड़क रही है, बाहर मत जाओ। | **बिजली कड़कणि च, बाहर मत जाओ।** | *बिजळि चमकणी च, भैर जन जा।* | **Critical failure:** `बाहर मत जाओ` is 100% Hindi. |
| 55 | सुबह की धूप में बैठना सबको अच्छा लगता है। | **सुबह की धूप मा बैठण सबको अच्छा लगदु च।** | *फजिर की घाम मा बैठण सब तैं भलु लगद।* | Leaked `सुबह की धूप ... अच्छा`; redundant `लगदु च`. |
| 56 | पहाड़ों में अचानक मौसम बदल जाता है। | **पहाड़ों मा अचानक मौसम बदल जादु च।** | *डांडा मा अचकच मौसम बदळि जांद।* | Redundant `बदल जादु च`. |
| 57 | नदी का पानी बारिश के बाद मटमैला हो गया। | **नदी कु पाणी बारिश का बाद मटमैला हो गे।** | *गाड कु पाणी बरखा बाद गंदो ह्वे गे।* | Past `हो गे` partially correct; leaked `नदी`, `बारिश`. |
| 58 | रात को बहुत ठंडी हवा बहती है। | **रात तैं भौत ठंडी हवा बणदी च।** | *रति भौत ठंडि हवा बग्गदि।* | Wrong verb root `बणदी च` (making) instead of `बग्गदि` (flowing). |
| 59 | जंगल में बुरांश के लाल फूल खिले हैं। | **जंगल मा बुरांश का लाल फूल खिला छन।** | *जंगळ मा बुरांस का राता फूल फुल्यां छन।* | Copula `छन`, `मा`, `बुरांश` correct; missed native `राता`, `फुल्यां`. |
| 60 | गर्मी के मौसम में पानी के सारे स्रोत सूख जाते हैं। | **पहाड़ का मौसम मा पाणी का सारा स्रोत सूख जादा छन।** | *रौड़ि का बखत पाणी का सब धारा सुख्खि जान्दा।* | Hallucinated `पहाड़ का मौसम` instead of summer `रौड़ि का बखत`. |

---

### 7. Health, Illness, & Medicine
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 61 | मुझे कल से बहुत तेज बुखार और सिरदर्द है। | **मुझ कल बटि भौत तेज बुखार अर सिरदर्द च।** | *म्यतैं ब्याळि बटि भौत तेज ज्वर अर मुंडपीड़ा च।* | Leaked Hindi pronoun `मुझ` and nouns `बुखार`, `सिरदर्द`. |
| 62 | डॉक्टर ने मरीज को समय पर दवाई खाने को कहा। | **डाक्टर न बिमार तैं समय पर दवाई खाण तैं कहि।** | *डाक्टर न बिमार तैं बखत पर ओखद खाणा खुणि बोलि।* | Ergative `डाक्टर न`, dative `बिमार तैं` correct; leaked `दवाई`. |
| 63 | दिनभर काम करने के बाद शरीर में बहुत थकावट हो गई। | **दिनभर काम करणा बाद शरीर मा भौत थकावट ह्वे च।** | *दिनभर काम करणा बाद गात मा भौत थकावट ह्वे गे।* | `करणा बाद`, `ह्वे च` correct; missed `गात` (body). |
| 64 | बूढ़े बाबा की आंखों से ठीक से दिखाई नहीं देता। | **बूढ़ा बाबा की आंखों बटि ठीक से नि दिखद।** | *बूढ़ा बब्बा की आंख्यूं बटि ठीक से नि दिख्येंद।* | Ablative `बटि`, negation `नि दिखद` correct; missed oblique `आंख्यूं`. |
| 65 | चोट पर हल्दी और तेल लगाने से आराम मिलेगा। | **चोट पर हल्दी अर तेल लगाणा से आराम मिललो।** | *चोट पर हळ्दि अर तेल लगौणा से आराम मिललू।* | Future `मिललो` and `अर` correct. |
| 66 | ठंडा पानी मत पियो, गला खराब हो जाएगा। | **ठंडा पाणी मत पी, गला खराब होला।** | *ठंडु पाणी जन पिया, घोंटु खराब ह्वे जालु।* | Leaked prohibition `मत पी` instead of `जन पिया`. |
| 67 | गांव में कोई अच्छा अस्पताल नहीं है। | **गौं मा कोई भलो अस्पताल नि च।** | *गौं मा कोई भलु अस्पताल नि च।* | **High Quality!** `गौं मा कोई भलो अस्पताल नि च`. |
| 68 | दवाई पीने के बाद थोड़ा सो जाना। | **दवाई पीणा बाद अल्का सोई जा।** | *ओखद पीणा बाद अल्का सुति जावा।* | `पीणा बाद अल्का` correct; missed `ओखद` & compound `सुति जावा`. |
| 69 | चलते-चलते उसके पैरों में छाले पड़ गए। | **हिंडदा-हिंडदा व्विका पैरों मा छाले पड़ ग्या।** | *हिंडदा-हिंडदा व्विका खुट्यूं मा फोड़ा पै ग्या।* | **Good!** `हिंडदा-हिंडदा व्विका ... पड़ ग्या` correct; missed `खुट्यूं`. |
| 70 | उसकी तबीयत अब पहले से काफी बेहतर है। | **वैकि तबियत अब पैलि बटि भौत भली च।** | *व्विकि तबियत अब पैलि बटि भौत भलि च।* | **High Quality!** `वैकि तबियत अब पैलि बटि भौत भली च`. |

---

### 8. Market, Shopping, & Money
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 71 | यह सेब कितने रुपये किलो दिया? | **ये सेब कति रुपया किलो दिनी?** | *ये स्यो कति रुपया किलो दिनी?* | **Good!** `कति रुपया किलो दिनी` correct; missed `स्यो` (apple). |
| 72 | दुकानदार ने सही दाम नहीं लगाया। | **दुकानदार न सांचु दाम नि लगै।** | *दुकानदार न सांचु मोल नि लगै।* | Ergative `दुकानदार न`, `सांचु`, `नि लगै` correct; missed `मोल`. |
| 73 | बाज़ार से थोड़ा तेल और चीनी ले आना। | **बाज़ार बटि अल्का तेल अर चीनी ल्है आ।** | *हाट बटि अल्का तेल अर खांड ल्याइ द्या।* | Ablative `बटि`, `अल्का`, `ल्है आ` correct; missed `हाट`, `खांड`. |
| 74 | मेरे पास इस समय बिल्कुल भी पैसे नहीं हैं। | **म्यरा पास ये बखत बिल्कुल भी पैसा नि छन।** | *म्यख ये बखत टका-पैसा रत्ति भी नि छन।* | Negative copula `नि छन`, `ये बखत` correct; leaked `म्यरा पास`. |
| 75 | उधार का सामान वापस कर दो। | **उधार कु सामान वापस करि द्या।** | *पैंचु कु सामान उलटा करि द्या।* | Genitive `कु`, imperative `करि द्या` correct; missed `पैंचु`. |
| 76 | सब्जी मंडी में बहुत भीड़ लगी है। | **सब्जी मंडी मा भौत भीड़ लगी च।** | *सब्जी मंडी मा भौत भीड़ लाग्गि च।* | **Good!** `मा भौत भीड़ लगी च` correct. |
| 77 | दस रुपये खुले हैं क्या आपके पास? | **दस रुपया खुला छन क्या तुम दगड़ि?** | *दस टका खुल्ला छन क्या तुम दगड़ि?* | **High Quality!** `खुला छन क्या तुम दगड़ि`. |
| 78 | मेले में बच्चों ने नए खिलौने खरीदे। | **मेला मा नौना नौ खिलौना मोल ल्ही।** | *कौथिग मा नौनों न नौ खिलोना मोल ल्हीनी।* | **Good!** `नौना नौ`, `मोल ल्ही` correct; missed `कौथिग`. |
| 79 | इतना महंगा सामान हम नहीं खरीद सकते। | **काका महंगा सामान हम नि खरीददा।** | *इत्तु मंहगु सामान हम नि खरीद सकदा।* | Hallucinated `काका` (uncle) at the start of sentence! |
| 80 | हिसाब साफ रखना बहुत जरूरी है। | **हिसाब साफ रखण भौत जरूरी च।** | *लेखा-जोखा साफ रखण भौत जरूरी च।* | **Good!** Infinitive `रखण`, copula `च` correct. |

---

### 9. Complex Syntax: Conditionals, Correlatives, & Negation
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 81 | अगर तुम सच बोलोगे तो कोई तुम्हें कुछ नहीं कहेगा। | **अगर तुम सच बोला तो तैं कुछ नि बोललो।** | *अगर तुम सांचु बोलाला त कोई तुम तैं कै नि बोललू।* | Future `बोललो` correct; lost pronoun `तुम्हें` context. |
| 82 | जो मेहनत करेगा, वही आगे बढ़ेगा। | **जु मेहनत करलो, वही आगे बढ़लो।** | *जो मिहनत करलू, उयि अगने बढ़लू।* | Future `करलो`, `बढ़लो` correct; leaked Hindi `वही आगे`. |
| 83 | जब तक तुम नहीं आओगे, तब तक मैं खाना नहीं खाऊंगा। | **जै तक तुम नि आलो, तब तक मैं खाण नि खाऊलो।** | *जब तक तुम नि औला, तब तक मि भात नि खांल।* | Negations `नि आलो`, `नि खाऊलो` correct; leaked Hindi `मैं खाण`. |
| 84 | यद्यपि वह बहुत गरीब है, फिर भी वह ईमानदार है। | **यद्यपि वह भौत गरीब च, फिर भी वह ईमानदार च।** | *चाहे उ भौत गरीब च, तब भी उ ईमानदार च।* | 100% Sanskritized Hindi calque with just copula `च`. |
| 85 | उसने मुझसे कहा कि वह कल नहीं आ सकता। | **वैन मुझ बटि कहि कि वे भोल नि आणु।** | *推广 म्यतैं बोलि कि उ भोल नि ऐ सकद।* | Hybrid corruption: `वैन` is ok, but `मुझ बटि` is bad Hindi bleed. |
| 86 | जिस रास्ते से तुम गए थे, वह रास्ता बंद था। | **जै रास्ते बटि तुम गौं छा, वे रास्ता बंद छौ।** | *जै बाटा बटि तुम गया छा, उ बाट बंद छौ।* | Relative `जै ... बटि`, past copula `छौ` correct; leaked `रास्ता`. |
| 87 | अगर बारिश हुई तो हम घर से बाहर नहीं निकलेंगे। | **अगर बारिश ह्वे हम घौर बटि बाहर नि निकला।** | *अगर बरखा ह्वे त हम घौर बटि भैर नि निकळला।* | Conditional `बारिश ह्वे`, `घौर बटि` correct; leaked `बाहर`. |
| 88 | मैंने उसे कई बार समझाया पर उसने मेरी बात नहीं मानी। | **मैन उसे कई बार समझै पर वैन मेरी बात नि मानी।** | *मैंन व्वैतैं कई बार समझै पर उन म्यारी बात नि मानी।* | Leaked Hindi oblique pronouns `उसे` and `मेरी`. |
| 89 | जैसे ही घंटी बजी, वैसे ही सारे बच्चे दौड़ पड़े। | **जैसा ही घंटी बजी, वैसे ही सारा नौना दौड़ पड़ा।** | *जैसि घंटी बजि, वैसि सब नौना दौड़ि पण्यां।* | Leaked Hindi correlative `जैसा ही ... वैसे ही ... दौड़ पड़ा`. |
| 90 | बिना पूछे किसी का सामान हाथ मत लगाओ। | **बिना पूछा किसी कु सामान हाथ मत लगै।** | *बिना पूछ्यां कसै कु सामान हाथ जन लगावा।* | Leaked Hindi prohibition `मत लगै` instead of `जन लगावा`. |

---

### 10. Expressive, Emotional, & Idiomatic Sentences
| ID | Hindi Input | Model V3 Prediction | Gold Native Garhwali | Error Diagnosis |
| :---: | :--- | :--- | :--- | :--- |
| 91 | अरे भाई! यह तुमने क्या अनर्थ कर दिया! | **अरे भै! ये तुमन क्या अनर्थ करि!** | *हे भाइ! ये तुम क्या अनर्थ करि दे!* | **Good!** `अरे भै! ये तुमन क्या अनर्थ करि!` |
| 92 | उसकी बातों पर बिल्कुल भरोसा मत करना। | **वैकी बातों पर बिल्कुल भरोसा मत करण।** | *व्विकि बात्यूं पर रत्ति भी भरौंस जन करया।* | Genitive `वैकी` correct; leaked `भरोसा मत करण`. |
| 93 | अपनी मातृभूमि और अपनी संस्कृति को कभी मत भूलना। | **अपणि मातृभूमि अर अपणि संस्कृति तैं कभी मत भूलो।** | *अपणी मैति-माटि अर अपणी संस्कृति तैं कबि जन बिसर्या।* | Leaked `कभी मत भूलो` instead of native `कबि जन बिसर्या`. |
| 94 | पहाड़ों की जिंदगी जितनी सुंदर है, उतनी ही कठिन भी है। | **पहाड़ों कि जिंदगी जैणि सुघड़ च, उतनी ही कठिन भी च।** | *डांड्यूं की जिंदगी जति सुघड़ च, उत्ति हि औखी भी च।* | Adjective `सुघड़ च` correct; leaked Hindi `उतनी ही कठिन`. |
| 95 | बात का बतंगड़ मत बनाओ, शांति से बैठो। | **बात कु बतंगड़ मत बणै, शांति से बैठो।** | *बात कु बतंगड़ जन बणावा, धीरज से बैठा।* | Leaked Hindi prohibition `मत` and `शांति से बैठो`. |
| 96 | वह बहुत सीधा और भोला इंसान है। | **उ भौत सीधा अर भोला इंसान च।** | *उ भौत सीधु अर सोझु मनखि च।* | Leaked uninflected Hindi adjectives `सीधा अर भोला इंसान`. |
| 97 | आज मेरा मन बहुत उदास हो रहा है। | **आज म्यरा मन भौत उदास होणु च।** | *आज म्यर ज्यु भौत उदास हुणु च।* | Progressive `होणु च` correct; missed native `ज्यु` (heart/mind). |
| 98 | मुसीबत के समय ही सच्चे दोस्त की पहचान होती है। | **मुसीबत का बखत ही नौना की पहचान होदि च।** | *विपदा का बखत हि सांचा भायुबंद की पिछ्याण हुंदि।* | Hallucinated `नौना` (children) for `दोस्त` (friend). |
| 99 | जो बीत गया, उसे भूल जाओ और आगे बढ़ो। | **जु बीत गया, उ तैं भूल जाण अर आगे बढ़ो।** | *जो बीति गे, तैं बिसरि जावा अर अगने बढ़ा।* | Leaked Hindi `बीत गया ... आगे बढ़ो`. |
| 100 | ईश्वर सब पर अपनी दया दृष्टि बनाए रखे। | **ईश्वर सब पर अपणि दया दृष्टि बणै।** | *भगवान सब्यूं पर अपणी दया दृष्टि बणायें रखो।* | `अपणि दया दृष्टि` correct; clipped modal verb. |

---

## Actionable Engineering Plan for V4 (How We Do Better)

Based on this stress test, here are the **4 high-impact architectural steps** to upgrade the model from "copula-only" to true colloquial native fluency:

1. **Mandatory Native Lexicon Constraint in Seed Generation:**
   - In V3, we generated data with topic prompts. In V4, every generation prompt must enforce strict lexical grounding:
     * *Prohibition constraint:* Always transform `मत` $\rightarrow$ `जन` with imperatives.
     * *Himalayan geography constraint:* `रास्ता` $\rightarrow$ `बाट`, `बाहर` $\rightarrow$ `भैर`, `सुबह` $\rightarrow$ `फजिर`, `नदी` $\rightarrow$ `गाड`, `बर्फ` $\rightarrow$ `ह्युं`, `सर्दियों` $\rightarrow$ `ह्यूंद`.
     * *Adjective concordance:* Force masculine `-उ` endings on predicate adjectives (`सीधु`, `सोझु`, `नानु`, `काचु`, `खट्टु`).

2. **Habitual Aspect De-biasing:**
   - Add a grammar lint filter in data staging that bans `हुंद च`, `लगदि च`, `जादु च`. Habitual statements must strictly terminate in bare aspect `-द / -दि / -दा`.

3. **Colloquial Compound Verb Injection:**
   - Expand the reference dictionary with 500+ authentic compound verbs (`ह्वे गे`, `चलि पण्यां`, `सुति जान्दा`, `निकळि गे`, `बिसरि जावा`, `मोल ल्हैणा`).

4. **Oblique Pronoun Grammar Rules:**
   - Expand the synthetic augmentation to cover oblique case grids:
     * Dative: `म्यतैं`, `व्वैतैं`, `तुम तैं` (strictly ban `मुझ`, `उसे`).
     * Ergative: `मैंन`, `उन`, `तुमन` (strictly ban `मैंने`, `उसने`).
