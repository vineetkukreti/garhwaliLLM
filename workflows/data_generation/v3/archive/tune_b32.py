#!/usr/bin/env python3
import re
import json
from pathlib import Path

def main():
    c1_path = Path("scripts/b32_c1.py")
    c1_text = c1_path.read_text(encoding="utf-8")

    replacements_c1 = [
        (
            '(\n        "आलू बीस रुपये किलो है।",\n        "आलू बीस रुप्या किलो च।",\n        "ālū bīs rupyā kilo ch.",\n        "a-lu bis rup-ya ki-lo ch",\n        "आलू=आलू | बीस रुप्या=बीस रुपये | किलो च=किलो है",\n        []\n    ),',
            '(\n        "यह तांबे का लोटा बहुत पुराना है।",\n        "यो तामा कु लोटो खूब पुरोणु च।",\n        "yo tāmā ku loṭo khūb puroṇu ch.",\n        "yo ta-ma ku lo-to khub pu-ro-nu ch",\n        "यो तामा कु लोटो=यह तांबे का लोटा | खूब पुरोणु च=बहुत पुराना है",\n        []\n    ),'
        ),
        (
            '(\n        "चना पचास रुपये किलो है।",\n        "चणा पचास रुप्या किलो च।",\n        "chaṇā pachās rupyā kilo ch.",\n        "cha-na pa-chas rup-ya ki-lo ch",\n        "चणा=चना | पचास रुप्या=पचास रुपये | किलो च=किलो है",\n        []\n    ),',
            '(\n        "तराजू में दो पीतल के पलड़े हैं।",\n        "तराजु मा दुई पीतळ का पळड़ा छन।",\n        "tarāju mā duī pītaḷ kā paḷaṛā chhan.",\n        "ta-ra-ju ma du-i pi-tal ka pal-da chhan",\n        "तराजु मा=तराजू में | दुई पीतळ का पळड़ा=दो पीतल के पलड़े | छन=हैं",\n        []\n    ),'
        ),
        (
            '(\n        "एक लीटर दूध साठ रुपये का है।",\n        "एक लीटर दूध साठ रुप्या कु च।",\n        "ek līṭar dūdh sāṭh rupyā ku ch.",\n        "ek li-tar dudh sath rup-ya ku ch",\n        "एक लीटर दूध=एक लीटर दूध | साठ रुप्या कु च=साठ रुपये का है",\n        []\n    ),',
            '(\n        "दुकानदार ने नया बहीखाता खोला।",\n        "दुकानदार न नयु खातो खोलि।",\n        "dukānadār na nayu khāto kholi.",\n        "du-kan-dar na na-yu kha-to kho-li",\n        "दुकानदार न=दुकानदार ने | नयु खातो=नया बहीखाता | खोलि=खोला",\n        []\n    ),'
        ),
        (
            '(\n        "यह ककड़ी दस रुपये की है।",\n        "यो कांकड़ि दस रुप्या कि च।",\n        "yo kāṃkaṛi das rupyā ki ch.",\n        "yo kan-kdi das rup-ya ki ch",\n        "यो कांकड़ि=यह ककड़ी | दस रुप्या कि च=दस रुपये की है",\n        []\n    ),',
            '(\n        "हाट में तीखी लाल मिर्च बिकती है।",\n        "हाट मा तिखि राति खुराणी बिकेन्दी।",\n        "hāṭ mā tikhi rāti khurāṇī bikendī.",\n        "hat ma tik-hi ra-ti khu-ra-ni bi-ken-di",\n        "हाट मा=हाट में | तिखि राति खुराणी=तीखी लाल मिर्च | बिकेन्दी=बिकती है",\n        []\n    ),'
        ),
        (
            '(\n        "मिट्टी का घड़ा सौ रुपये का है।",\n        "माटि कु घड़ो सौ रुप्या कु च।",\n        "māṭi ku ghaṛo sau rupyā ku ch.",\n        "ma-ti ku gha-do sau rup-ya ku ch",\n        "माटि कु घड़ो=मिट्टी का घड़ा | सौ रुप्या कु च=सौ रुपये का है",\n        []\n    ),',
            '(\n        "व्यापारी ने सारा हिसाब जांचा।",\n        "ब्योपारी न सप्पै लेका-जोका जांची।",\n        "byopārī na sappai lekā-jokā jāṃchī.",\n        "byo-pa-ri na sap-pai le-ka-jo-ka jan-chi",\n        "ब्योपारी न=व्यापारी ने | सप्पै लेका-जोका=सारा हिसाब | जांची=जांचा",\n        []\n    ),'
        ),
        (
            '(\n        "दुकान में चार मीटर कपड़ा बचा है।",\n        "दुकान मा चार मीटर कपड़ो बच्यूं च।",\n        "dukān mā chār mīṭar kapaṛo bachyūṃ ch.",\n        "du-kan ma char mi-tar kap-do bach-yun ch",\n        "दुकान मा=दुकान में | चार मीटर कपड़ो=चार मीटर कपड़ा | बच्यूं च=बचा है",\n        []\n    ),',
            '(\n        "हलवाई ने शुद्ध घी की जलेबी बनाई।",\n        "हळवै न चोखो घ्यू कि जलेबी बणै।",\n        "haḷvai na chokho ghyū ki jalebī baṇai.",\n        "hal-vai na cho-kho ghyu ki ja-le-bi ba-nai",\n        "हळवै न=हलवाई ने | चोखो घ्यू कि जलेबी=शुद्ध घी की जलेबी | बणै=बनाई",\n        []\n    ),'
        ),
        (
            '(\n        "माँ ने दो पाथा मंडुवा खरीदा।",\n        "ब्वै न दुई पाथा मंडुवा बिसै।",\n        "bwai na duī pāthā maṇḍuvā bisai.",\n        "bwai na du-i pa-tha man-du-va bi-sai",\n        "ब्वै न=माँ ने | दुई पाथा=दो पाथा | मंडुवा बिसै=मंडुवा खरीदा",\n        []\n    ),',
            '(\n        "पिता जी ने दो पाथा मंडुवा खरीदा।",\n        "बुबा न दुई पाथा मंडुवा बिसै।",\n        "bubā na duī pāthā maṇḍuvā bisai.",\n        "bu-ba na du-i pa-tha man-du-va bi-sai",\n        "बुबा न=पिता जी ने | दुई पाथा=दो पाथा | मंडुवा बिसै=मंडुवा खरीदा",\n        []\n    ),'
        ),
        (
            '(\n        "दादी ने पाँच रुपये का धनिया लिया।",\n        "दादी न पांच रुप्या कु धनियाँ ली।",\n        "dādī na pāṃch rupyā ku dhaniyām̐ lī.",\n        "da-di na panch rup-ya ku dha-ni-yan li",\n        "दादी न=दादी ने | पांच रुप्या कु=पाँच रुपये का | धनियाँ ली=धनिया लिया",\n        []\n    ),',
            '(\n        "दादा जी ने पांच तोले अदरक खरीदा।",\n        "दादा जी न पांच तोळा आदि बिसै।",\n        "dādā jī na pāṃch toḷā ādi bisai.",\n        "da-da ji na panch to-la a-di bi-sai",\n        "दादा जी न=दादा जी ने | पांच तोळा आदि=पांच तोले अदरक | बिसै=खरीदा",\n        []\n    ),'
        ),
        (
            '(\n        "दीदी ने आठ मीटर कपड़ा खरीदा।",\n        "दिदी न आठ मीटर कपड़ो बिसै।",\n        "didī na āṭh mīṭar kapaṛo bisai.",\n        "di-di na ath mi-tar kap-do bi-sai",\n        "दिदी न=दीदी ने | आठ मीटर=आठ मीटर | कपड़ो बिसै=कपड़ा खरीदा",\n        []\n    ),',
            '(\n        "बड़े भाई ने आठ गज लट्ठा खरीदा।",\n        "दाजु न आठ गज लठ्ठा बिसै।",\n        "dāju na āṭh gaj laṭhṭhā bisai.",\n        "da-ju na ath gaj lath-tha bi-sai",\n        "दाजु न=बड़े भाई ने | आठ गज लठ्ठा=आठ गज लट्ठा | बिसै=खरीदा",\n        []\n    ),'
        ),
        (
            '(\n        "बहन ने तीन सौ रुपये बचाए।",\n        "भुली न तीन सौ रुप्या बचैन।",\n        "bhulī na tīn sau rupyā bachain.",\n        "bhu-li na tin sau rup-ya ba-chain",\n        "भुली न=बहन ने | तीन सौ रुप्या=तीन सौ रुपये | बचैन=बचाए",\n        []\n    ),',
            '(\n        "छोटे भाई ने तीन सौ रुपये बचाए।",\n        "भै न तीन सौ रुप्या बचैन।",\n        "bhai na tīn sau rupyā bachain.",\n        "bhai na tin sau rup-ya ba-chain",\n        "भै न=छोटे भाई ने | तीन सौ रुप्या=तीन सौ रुपये | बचैन=बचाए",\n        []\n    ),'
        ),
        (
            '(\n        "चाची ने दस किलो प्याज खरीदा।",\n        "काकी न दस किलो प्याज बिसै।",\n        "kākī na das kilo pyāj bisai.",\n        "ka-ki na das ki-lo pyaj bi-sai",\n        "काकी न=चाची ने | दस किलो=दस किलो | प्याज बिसै=प्याज खरीदा",\n        []\n    ),',
            '(\n        "चाचा ने दस धड़ी आलू खरीदा।",\n        "काका न दस धड़ी आलू बिसै।",\n        "kākā na das dhaṛī ālū bisai.",\n        "ka-ka na das dha-di a-lu bi-sai",\n        "काका न=चाचा ने | दस धड़ी आलू=दस धड़ी आलू | बिसै=खरीदा",\n        []\n    ),'
        ),
        (
            '(\n        "लड़की ने दो रुपये का माचिस लिया।",\n        "नौनि न दुई रुप्या कि दियासलाई ली।",\n        "naunī na duī rupyā ki diyāsalāī lī.",\n        "nau-ni na du-i rup-ya ki di-ya-sa-la-i li",\n        "नौनि न=लड़की ने | दुई रुप्या कि=दो रुपये की | दियासलाई ली=माचिस ली",\n        []\n    ),',
            '(\n        "लड़के ने दो आने की माचिस ली।",\n        "नौनु न दुई आना कि दियासलाई ली।",\n        "naunu na duī ānā ki diyāsalāī lī.",\n        "nau-nu na du-i a-na ki di-ya-sa-la-i li",\n        "नौनु न=लड़के ने | दुई आना कि=दो आने की | दियासलाई ली=माचिस ली",\n        []\n    ),'
        ),
        (
            '(\n        "महिला ने पाँच मीटर ऊन खरीदी।",\n        "महिला न पांच मीटर ऊन बिसै।",\n        "mahilā na pāṃch mīṭar ūn bisai.",\n        "ma-hi-la na panch mi-tar un bi-sai",\n        "महिला न=महिला ने | पांच मीटर=पाँच मीटर | ऊन बिसै=ऊन खरीदी",\n        []\n    ),',
            '(\n        "आदमी ने मजबूत सन की रस्सी खरीदी।",\n        "आदमी न हिकमदार सण कि जेवड़ि बिसै।",\n        "ādamī na hikamadār saṇ ki jevaṛi bisai.",\n        "ad-mi na hik-ma-dar san ki jev-di bi-sai",\n        "आदमी न=आदमी ने | सण कि जेवड़ि=सन की रस्सी | बिसै=खरीदी",\n        []\n    ),'
        ),
        (
            '(\n        "नानी ने तीन पाथा झंगोरा दिया।",\n        "नानी न तीन पाथा झंगोरो दी।",\n        "nānī na tīn pāthā jhaṃgoro dī.",\n        "na-ni na tin pa-tha jhan-go-ro di",\n        "नानी न=नानी ने | तीन पाथा=तीन पाथा | झंगोरो दी=झंगोरा दिया",\n        []\n    ),',
            '(\n        "नाना ने तीन पाथा कोदा दिया।",\n        "नाना न तीन पाथा कोदो दी।",\n        "nānā na tīn pāthā kodo dī.",\n        "na-na na tin pa-tha ko-do di",\n        "नाना न=नाना ने | तीन पाथा कोदो=तीन पाथा कोदा | दी=दिया",\n        []\n    ),'
        ),
        (
            '(\n        "मौसी ने दो जोड़ी मोजे खरीदे।",\n        "मौसी न दुई जोड़ी जुराब बिसैन।",\n        "mausī na duī joṛī jurāb bisain.",\n        "mau-si na du-i jo-di ju-rab bi-sain",\n        "मौसी न=मौसी ने | दुई जोड़ी जुराब=दो जोड़ी मोजे | बिसैन=खरीदे",\n        []\n    ),',
            '(\n        "चाचा ने दो जोड़ी मोजे खरीदे।",\n        "काका न दुई जोड़ी जुराब बिसैन।",\n        "kākā na duī joṛī jurāb bisain.",\n        "ka-ka na du-i jo-di ju-rab bi-sain",\n        "काका न=चाचा ने | दुई जोड़ी जुराब=दो जोड़ी मोजे | बिसैन=खरीदे",\n        []\n    ),'
        ),
        (
            '(\n        "बहन ने सात रुपये का धागा लिया।",\n        "भुली न सात रुप्या कु धागो ली।",\n        "bhulī na sāt rupyā ku dhāgo lī.",\n        "bhu-li na sat rup-ya ku dha-go li",\n        "भुली न=बहन ने | सात रुप्या कु=सात रुपये का | धागो ली=धागा लिया",\n        []\n    ),',
            '(\n        "भाई ने सात आने का धागा लिया।",\n        "भै न सात आना कु धागो ली।",\n        "bhai na sāt ānā ku dhāgo lī.",\n        "bhai na sat a-na ku dha-go li",\n        "भै न=भाई ने | सात आना कु=सात आने का | धागो ली=धागा लिया",\n        []\n    ),'
        ),
        (
            '(\n        "बेटी ने दस रुपये का कद्दू खरीदा।",\n        "नौनि न दस रुप्या कु कद्दू बिसै।",\n        "naunī na das rupyā ku kaddū bisai.",\n        "nau-ni na das rup-ya ku kad-du bi-sai",\n        "नौनि न=बेटी ने | दस रुप्या कु=दस रुपये का | कद्दू बिसै=कद्दू खरीदा",\n        []\n    ),',
            '(\n        "लड़के ने दस आने का कद्दू खरीदा।",\n        "नौनु न दस आना कु कद्दू बिसै।",\n        "naunu na das ānā ku kaddū bisai.",\n        "nau-nu na das a-na ku kad-du bi-sai",\n        "नौनु न=लड़के ने | दस आना कु=दस आने का | कद्दू बिसै=कद्दू खरीदा",\n        []\n    ),'
        ),
        (
            '(\n        "माता जी ने पचास पैसे दान दिए।",\n        "माता जी न पचास पैसा पुन दीन।",\n        "mātā jī na pachās paisā pun dīn.",\n        "ma-ta ji na pa-chas pai-sa pun din",\n        "माता जी न=माता जी ने | पचास पैसा=पचास पैसे | पुन दीन=दान दिए",\n        []\n    )',
            '(\n        "पिता जी ने पचास पैसे दान दिए।",\n        "बुबा न पचास पैसा पुन दीन।",\n        "bubā na pachās paisā pun dīn.",\n        "bu-ba na pa-chas pai-sa pun din",\n        "बुबा न=पिता जी ने | पचास पैसा=पचास पैसे | पुन दीन=दान दिए",\n        []\n    )'
        ),
    ]

    for old, new in replacements_c1:
        if old not in c1_text:
            print(f"WARNING: target chunk not found in c1:\n{old[:50]}...")
        else:
            c1_text = c1_text.replace(old, new)
    c1_path.write_text(c1_text, encoding="utf-8")
    print("Updated c1.")

    c2_path = Path("scripts/b32_c2.py")
    c2_text = c2_path.read_text(encoding="utf-8")

    replacements_c2 = [
        (
            '(\n        "दादी ने हरिद्वार जाने के लिए सुबह चार बजे स्नान किया।",\n        "दादी न हरिद्वार जाण खातिर सबेर चार बजे न्है।",\n        "dādī na haridvār jāṇ khātir saber chār baje nhai.",\n        "da-di na ha-rid-war jan kha-tir sa-ber char ba-je nhai",\n        "दादी न=दादी ने | हरिद्वार जाण खातिर=हरिद्वार जाने हेतु | सबेर चार बजे न्है=सुबह चार बजे स्नान किया",\n        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]\n    ),',
            '(\n        "दादा ने हरिद्वार जाने के लिए सुबह चार बजे स्नान किया।",\n        "दादा न हरिद्वार जाण खातिर सबेर चार बजे न्है।",\n        "dādā na haridvār jāṇ khātir saber chār baje nhai.",\n        "da-da na ha-rid-war jan kha-tir sa-ber char ba-je nhai",\n        "दादा न=दादा ने | हरिद्वार जाण खातिर=हरिद्वार जाने हेतु | सबेर चार बजे न्है=सुबह चार बजे स्नान किया",\n        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "माँ ने रास्ते के लिए बीस रोटियां तैयार कीं।",\n        "ब्वै न बाटा खातिर बीस रोटियां त्यार करिन।",\n        "bwai na bāṭā khātir bīs roṭiyāṃ tyār karin.",\n        "bwai na ba-ta kha-tir bis rot-i-yan tyar ka-rin",\n        "ब्वै न=माँ ने | बाटा खातिर=रास्ते हेतु | रोटियां त्यार करिन=रोटियां तैयार कीं",\n        []\n    ),',
            '(\n        "पिता जी ने रास्ते के लिए बीस रोटियां तैयार कीं।",\n        "बुबा न बाटा खातिर बीस रोटियां त्यार करिन।",\n        "bubā na bāṭā khātir bīs roṭiyāṃ tyār karin.",\n        "bu-ba na ba-ta kha-tir bis rot-i-yan tyar ka-rin",\n        "बुबा न=पिता जी ने | बाटा खातिर=रास्ते हेतु | रोटियां त्यार करिन=रोटियां तैयार कीं",\n        []\n    ),'
        ),
        (
            '(\n        "बहन ने पचास रुपये की पानी की बोतल खरीदी।",\n        "भुली न पचास रुप्या कि पाणी कि बोतल बिसै।",\n        "bhulī na pachās rupyā ki pāṇī ki botal bisai.",\n        "bhu-li na pa-chas rup-ya ki pa-ni ki bo-tal bi-sai",\n        "भुली न=बहन ने | पचास रुप्या कि=पचास रुपये की | बोतल बिसै=बोतल खरीदी",\n        []\n    ),',
            '(\n        "भाई ने पचास रुपये की पानी की बोतल खरीदी।",\n        "भै न पचास रुप्या कि पाणी कि बोतल बिसै।",\n        "bhai na pachās rupyā ki pāṇī ki botal bisai.",\n        "bhai na pa-chas rup-ya ki pa-ni ki bo-tal bi-sai",\n        "भै न=भाई ने | पचास रुप्या कि=पचास रुपये की | बोतल बिसै=बोतल खरीदी",\n        []\n    ),'
        ),
        (
            '(\n        "चाची ने बस में तीन घंटे तक भजन गाए।",\n        "काकी न बस मा तीन घंटा तकि भजन गैन।",\n        "kākī na bas mā tīn ghaṃṭā taki bhajan gain.",\n        "ka-ki na bas ma tin ghan-ta ta-ki bha-jan gain",\n        "काकी न=चाची ने | बस मा=बस में | तीन घंटा भजन गैन=तीन घंटे भजन गाए",\n        []\n    ),',
            '(\n        "चाचा ने बस में तीन घंटे तक भजन गाए।",\n        "काका न बस मा तीन घंटा तकि भजन गैन।",\n        "kākā na bas mā tīn ghaṃṭā taki bhajan gain.",\n        "ka-ka na bas ma tin ghan-ta ta-ki bha-jan gain",\n        "काका न=चाचा ने | बस मा=बस में | तीन घंटा भजन गैन=तीन घंटे भजन गाए",\n        []\n    ),'
        ),
    ]

    for old, new in replacements_c2:
        if old not in c2_text:
            print(f"WARNING: target chunk not found in c2:\n{old[:50]}...")
        else:
            c2_text = c2_text.replace(old, new)
    c2_path.write_text(c2_text, encoding="utf-8")
    print("Updated c2.")

if __name__ == "__main__":
    main()
