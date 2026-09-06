#!/usr/bin/env python3
from pathlib import Path

def main():
    c2_path = Path("scripts/b32_c2.py")
    c2_text = c2_path.read_text(encoding="utf-8")

    # 1. Restore माँ to bring fem ratio into 40%-60%
    c2_text = c2_text.replace(
        '(\n        "पिता जी ने रास्ते के लिए बीस रोटियां तैयार कीं।",\n        "बुबा न बाटा खातिर बीस रोटियां त्यार करिन।",\n        "bubā na bāṭā khātir bīs roṭiyāṃ tyār karin.",\n        "bu-ba na ba-ta kha-tir bis rot-i-yan tyar ka-rin",\n        "बुबा न=पिता जी ने | बाटा खातिर=रास्ते हेतु | रोटियां त्यार करिन=रोटियां तैयार कीं",\n        []\n    ),',
        '(\n        "माँ ने रास्ते के लिए बीस रोटियां तैयार कीं।",\n        "ब्वै न बाटा खातिर बीस रोटियां त्यार करिन।",\n        "bwai na bāṭā khātir bīs roṭiyāṃ tyār karin.",\n        "bwai na ba-ta kha-tir bis rot-i-yan tyar ka-rin",\n        "ब्वै न=माँ ने | बाटा खातिर=रास्ते हेतु | रोटियां त्यार करिन=रोटियां तैयार कीं",\n        []\n    ),'
    )

    # 2. Replace repeated travel terms with varied locations and transport modes in C2
    # Check what we can vary in C2:
    replacements_c2 = [
        # Replace some Haridwar / Badrinath / bus repetitions
        (
            '(\n        "दीपक और महेश ने दस किलोमीटर की पैदल यात्रा पूरी की।",\n        "दीपक अर महेश न दस किलोमीटर कि पैंदल जात्रा पूरी करि।",\n        "dīpak ar maheś na das kilomīṭar ki paiṃdal jātrā pūrī kari.",\n        "di-pak ar ma-hesh na das ki-lo-mi-tar ki pain-dal jat-ra pu-ri ka-ri",\n        "दीपक अर महेश न=दीपक और महेश ने | दस किलोमीटर कि जात्रा=दस किलोमीटर की यात्रा | पूरी करि=पूरी की",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "महेश", "type": "person", "copied_verbatim": True}]\n    ),',
            '(\n        "दीपक और महेश ने दस कोस की कठिन चढ़ाई नापी।",\n        "दीपक अर महेश न दस कोस कि खरि चढ़ाई नापि।",\n        "dīpak ar maheś na das kos ki khari chaṛhāī nāpi.",\n        "di-pak ar ma-hesh na das kos ki kha-ri chad-ha-i na-pi",\n        "दीपक अर महेश न=दीपक और महेश ने | दस कोस=दस कोस | खरि चढ़ाई नापि=कठिन चढ़ाई नापी",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "महेश", "type": "person", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "श्रीनगर से रुद्रप्रयाग तक पैंतीस किलोमीटर दूरी है।",\n        "श्रीनगर बटि रुद्रप्रयाग तकि पैंतीस किलोमीटर दूरि च।",\n        "śrīnagar baṭi rudraprayāg taki paiṃtīs kilomīṭar dūri ch.",\n        "shri-na-gar ba-ti rud-ra-pra-yag ta-ki pain-tis ki-lo-mi-tar du-ri ch",\n        "श्रीनगर बटि=श्रीनगर से | रुद्रप्रयाग तकि=रुद्रप्रयाग तक | दूरि च=दूरी है",\n        [{"surface": "श्रीनगर", "type": "place", "copied_verbatim": True}, {"surface": "रुद्रप्रयाग", "type": "place", "copied_verbatim": True}]\n    ),',
            '(\n        "श्रीनगर से देवप्रयाग तक बारह मील का फासला है।",\n        "श्रीनगर बटि देवप्रयाग तकि बार मील कु फासलो च।",\n        "śrīnagar baṭi devaprayāg taki bāra mīl ku phāsalo ch.",\n        "shri-na-gar ba-ti de-va-pra-yag ta-ki bar mil ku fas-lo ch",\n        "श्रीनगर बटि=श्रीनगर से | देवप्रयाग तकि=देवप्रयाग तक | बार मील=बारह मील | फासलो च=फासला है",\n        [{"surface": "श्रीनगर", "type": "place", "copied_verbatim": True}, {"surface": "देवप्रयाग", "type": "place", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "काका ने जीप चालक को अस्सी रुपये दिए।",\n        "काका न जीप ड्राइवर तैं अस्सी रुप्या दीन।",\n        "kākā na jīp ḍrāīvar taiṃ assī rupyā dīn.",\n        "ka-ka na jip drai-var tain as-si rup-ya din",\n        "काका न=काका ने | ड्राइवर तैं=चालक को | अस्सी रुप्या दीन=अस्सी रुपये दिए",\n        []\n    ),',
            '(\n        "काका ने खच्चर वाले को अस्सी सिक्के थमाए।",\n        "काका न खच्चर वाळा तैं अस्सी टँका थमैन।",\n        "kākā na khachchar vāḷā taiṃ assī ṭaṃkā thamain.",\n        "ka-ka na khach-char va-la tain as-si tan-ka tha-main",\n        "काका न=काका ने | खच्चर वाळा तैं=खच्चर वाले को | अस्सी टँका थमैन=अस्सी सिक्के थमाए",\n        []\n    ),'
        ),
        (
            '(\n        "चाचा ने स्टेशन पर माल चढ़ाने वाले को बीस रुपये दिए।",\n        "चाचा न कुली तैं सामान चढ़ौण कु बीस रुप्या दीन।",\n        "chāchā na kulī taiṃ sāmān chaṛhauṇ ku bīs rupyā dīn.",\n        "cha-cha na ku-li tain sa-man chad-haun ku bis rup-ya din",\n        "चाचा न=चाचा ने | कुली तैं=कुली को | बीस रुप्या दीन=बीस रुपये दिए",\n        []\n    ),',
            '(\n        "चाचा ने पालकी ढोने वालों को बीस पैसे इनाम दिया।",\n        "काका न डंडी वाळों तैं बीस पैसा इनाम दीन।",\n        "kākā na ḍaṃḍī vāḷoṃ taiṃ bīs paisā inām dīn.",\n        "ka-ka na dan-di va-lon tain bis pai-sa i-nam din",\n        "काका न=चाचा ने | डंडी वाळों तैं=पालकी वालों को | बीस पैसा इनाम दीन=बीस पैसे इनाम दिया",\n        []\n    ),'
        ),
        (
            '(\n        "दीदी ने हरिद्वार में दो रात विश्राम किया।",\n        "दिदी न हरिद्वार मा दुई रात आराम करि।",\n        "didī na haridvār mā duī rāt ārām kari.",\n        "di-di na ha-rid-war ma du-i rat a-ram ka-ri",\n        "दिदी न=दीदी ने | हरिद्वार मा=हरिद्वार में | दुई रात आराम करि=दो रात विश्राम किया",\n        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]\n    ),',
            '(\n        "दीदी ने कर्णप्रयाग की धर्मशाला में दो पहर विश्राम किया।",\n        "दिदी न कर्णप्रयाग कि धरमशाळा मा दुई पहर बिसराम करि।",\n        "didī na karṇaprayāg ki dharamśāḷā mā duī pahar bisarām kari.",\n        "di-di na kar-na-pra-yag ki dha-ram-sha-la ma du-i pa-har bis-ram ka-ri",\n        "दिदी न=दीदी ने | कर्णप्रयाग कि धरमशाळा मा=कर्णप्रयाग की धर्मशाला में | दुई पहर बिसराम करि=दो पहर विश्राम किया",\n        [{"surface": "कर्णप्रयाग", "type": "place", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "लड़की ने हरिद्वार के बाजार में दो घंटे खरीदारी की।",\n        "नौनि न हरिद्वार का बजार मा दुई घंटा खरीदारी करि।",\n        "naunī na haridvār kā bajār mā duī ghaṃṭā kharīdārī kari.",\n        "nau-ni na ha-rid-war ka ba-jar ma du-i ghan-ta kha-ri-da-ri ka-ri",\n        "नौनि न=लड़की ने | हरिद्वार का बजार मा=हरिद्वार के बाजार में | खरीदारी करि=खरीदारी की",\n        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]\n    ),',
            '(\n        "लड़की ने गोपेश्वर के मेले में दो घड़ी सैर की।",\n        "नौनि न गोपेश्वर का कौथिक मा दुई घड़ी सैर करि।",\n        "naunī na gopeśvar kā kauthik mā duī ghaṛī sair kari.",\n        "nau-ni na go-pesh-war ka kau-thik ma du-i gha-di sair ka-ri",\n        "नौनि न=लड़की ने | गोपेश्वर का कौथिक मा=गोपेश्वर के मेले में | दुई घड़ी सैर करि=दो घड़ी सैर की",\n        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "महिला ने ऑटो वाले को चालीस रुपये दिए।",\n        "महिला न ऑटो ड्राइवर तैं चालीस रुप्या दीन।",\n        "mahilā na ôṭo ḍrāīvar taiṃ chālīs rupyā dīn.",\n        "ma-hi-la na o-to drai-var tain cha-lis rup-ya din",\n        "महिला न=महिला ने | ड्राइवर तैं=चालक को | चालीस रुप्या दीन=चालीस रुपये दिए",\n        []\n    ),',
            '(\n        "महिला ने नाव खेने वाले को चालीस तांबे के पैसे दिए।",\n        "महिला न मल्लाह तैं चालीस तामा का पैसा दीन।",\n        "mahilā na mallāh taiṃ chālīs tāmā kā paisā dīn.",\n        "ma-hi-la na mal-lah tain cha-lis ta-ma ka pai-sa din",\n        "महिला न=महिला ने | मल्लाह तैं=नाव खेने वाले को | तामा का पैसा दीन=तांबे के पैसे दिए",\n        []\n    ),'
        ),
        (
            '(\n        "दीपक ने गाड़ी में आठ सौ रुपये का डीजल डलवाया।",\n        "दीपक न गाड़ी मा आठ सौ रुप्या कु तेल भरै।",\n        "dīpak na gāṛī mā āṭh sau rupyā ku tel bharai.",\n        "di-pak na ga-di ma ath sau rup-ya ku tel bha-rai",\n        "दीपक न=दीपक ने | गाड़ी मा=गाड़ी में | तेल भरै=डीजल डलवाया",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]\n    ),',
            '(\n        "दीपक ने वाहन की टंकी में आठ लीटर तेल भरवाया।",\n        "दीपक न गाड़ी कि टंकी मा आठ लीटर तेल भरै।",\n        "dīpak na gāṛī ki ṭaṃkī mā āṭh līṭar tel bharai.",\n        "di-pak na ga-di ki tan-ki ma ath li-tar tel bha-rai",\n        "दीपक न=दीपक ने | टंकी मा=टंकी में | आठ लीटर तेल भरै=आठ लीटर तेल भरवाया",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]\n    ),'
        ),
    ]

    for old, new in replacements_c2:
        if old in c2_text:
            c2_text = c2_text.replace(old, new)
        else:
            print("Target not found in C2:", old[:40])
    c2_path.write_text(c2_text, encoding="utf-8")
    print("Updated C2 round 2.")

    # In C1, also introduce a couple more unique words:
    c1_path = Path("scripts/b32_c1.py")
    c1_text = c1_path.read_text(encoding="utf-8")
    replacements_c1 = [
        (
            '(\n        "हरीश ने चालीस रुपये का तेल लिया।",\n        "हरीश न चालीस रुप्या कु तेल ली।",\n        "harīś na chālīs rupyā ku tel lī.",\n        "ha-rish na cha-lis rup-ya ku tel li",\n        "हरीश न=हरीश ने | चालीस रुप्या कु=चालीस रुपये का | तेल ली=तेल लिया",\n        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]\n    ),',
            '(\n        "हरीश ने चालीस तोले शुद्ध मोम खरीदा।",\n        "हरीश न चालीस तोळा चोखो मैण बिसै।",\n        "harīś na chālīs toḷā chokho maiṇ bisai.",\n        "ha-rish na cha-lis to-la cho-kho main bi-sai",\n        "हरीश न=हरीश ने | चालीस तोळा=चालीस तोले | चोखो मैण बिसै=शुद्ध मोम खरीदा",\n        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "जगदीश ने तीन सौ का घी लिया।",\n        "जगदीश न तीन सौ कु घीउ ली।",\n        "jagadīś na tīn sau ku ghīu lī.",\n        "jag-dish na tin sau ku ghi-u li",\n        "जगदीश न=जगदीश ने | तीन सौ कु=तीन सौ का | घीउ ली=घी लिया",\n        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]\n    ),',
            '(\n        "जगदीश ने तीन सेर ताजा माखन लिया।",\n        "जगदीश न तीन सेर तजो नौणी ली।",\n        "jagadīś na tīn ser tajo nauṇī lī.",\n        "jag-dish na tin ser ta-jo nau-ni li",\n        "जगदीश न=जगदीश ने | तीन सेर=तीन सेर | तजो नौणी ली=ताजा माखन लिया",\n        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]\n    ),'
        ),
        (
            '(\n        "जगदीश ने सात रुपये का पान खाया।",\n        "जगदीश न सात रुप्या कु पान खै।",\n        "jagadīś na sāt rupyā ku pān khai.",\n        "jag-dish na sat rup-ya ku pan khai",\n        "जगदीश न=जगदीश ने | सात रुप्या कु=सात रुपये का | पान खै=पान खाया",\n        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]\n    ),',
            '(\n        "जगदीश ने मीठा सुपारी का बीड़ा चबाया।",\n        "जगदीश न मीठु सुपाड़ी कु बीड़ो चाब्यो।",\n        "jagadīś na mīṭhu supāṛī ku bīṛo chābyo.",\n        "jag-dish na mi-thu su-pa-di ku bi-do chab-yo",\n        "जगदीश न=जगदीश ने | मीठु बीड़ो चाब्यो=मीठा बीड़ा चबाया",\n        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]\n    ),'
        ),
    ]
    for old, new in replacements_c1:
        if old in c1_text:
            c1_text = c1_text.replace(old, new)
        else:
            print("Target not found in C1:", old[:40])
    c1_path.write_text(c1_text, encoding="utf-8")
    print("Updated C1 round 2.")

if __name__ == "__main__":
    main()
