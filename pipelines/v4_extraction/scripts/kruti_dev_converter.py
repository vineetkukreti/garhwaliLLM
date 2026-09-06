#!/usr/bin/env python3
"""
Robust Kruti Dev 010 to Unicode Devanagari Converter
Specifically tuned for Central Pahari (Garhwali) and UOU CGL books (CGL-101 to CGL-104).
"""

import re
import sys

# Sentinels for intermediate representation (using Unicode Private Use Area)
MATRA_I = '\uE001'   # chhoti i matra: ि
REPH_R  = '\uE002'   # ra-reph: र्
DOT_SENTINEL = '\uE003' # Abbreviation dot .

def kruti_to_unicode(text: str) -> str:
    if not text:
        return ""

    s = text

    # Phase 1: UOU / MS Word specific composite character replacements
    uou_pairs = [
        ('osQ', 'के'),
        ('osaQ', 'कें'),
        ('oSQ', 'कै'),
        ('oqQ', 'कु'),
        ('oqqQ', 'कु'),
        ('owQ', 'कू'),
        ('oowQ', 'कू'),
        ('oZQ', 'र्क'),
        ('oaqQ', 'कुं'),
        ('oqaQ', 'कुं'),
        ('oaQ', 'कं'),
        ('oQ', 'क'),
        ('iwoZiQ', 'पूर्वफ'),
        ('èofuiQ', 'ध्वनिफ'),
        ('LokniQ', 'स्वादफ'),
        ('MkWú', 'डॉ' + DOT_SENTINEL),
        ('MkW', 'डॉ'),
        ('ú', DOT_SENTINEL),
        ('¹', '['),
        ('º', ']'),
        ('µ', ' - '),
        ('¼', 'द्ध'),
        ('½', 'ऋ'),
        ('¿', 'ऽ'),
        ('Ä', 'ङ'),
        ('Å', 'ऊ'),
        ('É', 'ह्न'),
        ('Ñ', 'कृ'),
        ('Ùk', 'त्त'),
        ('Ù', 'त्त्'),
        ('Ük', 'श'),
        ('Ü', 'श'),
        ('Ý', 'फ्र'),
        ('Þ', 'ह्व'),
        ('ß', 'ह्र'),
        ('â', 'हृ'),
        ('ç', 'प्र'),
        ('ú', '.'),
        ('Õ', 'य्य'),
        ('Ú', 'द्र'),
        ('Û', 'द्र'),
        ('ñ', ''),
        ('\uf0b7', '•'),
    ]
    for k, v in uou_pairs:
        s = s.replace(k, v)

    # Phase 2: Move 'f' (chhoti i matra) after the following consonant cluster
    half_c = r'(?:[D\[XPTRFèICHEYO\'"L\.U\{=J]|.\~)'
    full_c = r'(?:\[k|\?k|\.k|Fk|Hk|\'k|\"k|iQ|x<\+|M\+|<\+|×k|\{k|=k|Ùk|Ù|\}|#|त्त|द्ध|हृ|ह्व|क्र|प्र|फ्र|[dxpNt>VBM<rnuièce;jyGolgKJØçÝâÞ])'
    cluster = rf'(?:{half_c}*{full_c})'
    
    # Replace 'f' + cluster with cluster + MATRA_I
    pattern_f = re.compile(r'f(' + cluster + r')')
    while pattern_f.search(s):
        s = pattern_f.sub(r'\1' + MATRA_I, s)

    # Phase 3: Move 'Z' (reph) before the preceding consonant cluster
    matras_k = r'[khsSqwa¡`\+W' + MATRA_I + r']*'
    pattern_z = re.compile(r'(' + cluster + r')(' + matras_k + r')Z')
    while pattern_z.search(s):
        s = pattern_z.sub(REPH_R + r'\1\2', s)

    # Standalone 'Z' after already converted Hindi characters
    pattern_z_hi = re.compile(r'([\u0900-\u097F]+)Z')
    s = pattern_z_hi.sub(r'र्\1', s)

    # Phase 4: Replace all Kruti Dev characters with Unicode Devanagari
    # IMPORTANT: 
    # Multi-character consonant stems with 'o', 'au', 'e', 'ai' matras MUST be mapped first:
    # e.g., 'Hks' -> 'भे', 'Hkks' -> 'भो', 'Hk' -> 'भ'
    mapping_table = [
        # Vowels
        ('vkS', 'औ'),
        ('vks', 'ओ'),
        ('vk', 'आ'),
        ('v', 'अ'),
        ('bZ', 'ई'),
        ('b', 'इ'),
        ('m', 'उ'),
        (',s', 'ऐ'),
        (',', 'ए'),
        # Stem consonants + matras (avoiding false splitting into halant + aa + e)
        # भ (Hk)
        ('Hkks', 'भो'), ('HkkS', 'भौ'), ('Hks', 'भे'), ('HkS', 'भै'), ('Hkk', 'भा'), ('Hk', 'भ'), ('H', 'भ्'),
        # ख ([k)
        ('[kks', 'खो'), ('[kkS', 'खौ'), ('[ks', 'खे'), ('[kS', 'खै'), ('[kk', 'खा'), ('[k', 'ख'), ('[', 'ख्'),
        # घ (?k)
        ('?kks', 'घो'), ('?kkS', 'घौ'), ('?ks', 'घे'), ('?kS', 'घै'), ('?kk', 'घा'), ('?k', 'घ'), ('?', 'घ्'),
        # ण (.k)
        ('.kks', 'णो'), ('.kkS', 'णौ'), ('.ks', 'णे'), ('.kS', 'णै'), ('.kk', 'णा'), ('.k', 'ण'), ('.', 'ण्'),
        # थ (Fk)
        ('Fkks', 'थो'), ('FkkS', 'थौ'), ('Fks', 'थे'), ('FkS', 'थै'), ('Fkk', 'था'), ('Fk', 'थ'), ('F', 'थ्'),
        # ध (èk)
        ('èkks', 'धो'), ('èkkS', 'धौ'), ('èks', 'धे'), ('èkS', 'धै'), ('èkk', 'धा'), ('èk', 'ध'), ('è', 'ध्'),
        # श ('k)
        ("'kks", 'शो'), ("'kkS", 'शौ'), ("'ks", 'शे'), ("'kS", 'शै'), ("'kk", 'शा'), ("'k", 'श'), ("'", 'श्'),
        # ष ("k)
        ('"kks', 'षो'), ('"kkS', 'षौ'), ('"ks', 'षे'), ('"kS', 'षै'), ('"kk', 'षा'), ('"k', 'ष'), ('"', 'ष्'),
        # ञ (×k)
        ('×ks', 'ञे'), ('×k', 'ञ'), ('×', 'ञ्'),
        # Special Pahari / Indic conjuncts
        ('x<+', 'गढ़'),
        ('M+', 'ड़'),
        ('<+', 'ढ़'),
        ('iQ', 'फ'),
        ('T;', 'ज्य'),
        ('D;', 'क्य'),
        ('xz', 'ग्र'),
        ('iz', 'प्र'),
        ('ç', 'प्र'),
        ('Ø', 'क्र'),
        ('nz', 'द्र'),
        ('K', 'ज्ञ'),
        ('{k', 'क्ष'), ('{', 'क्ष्'),
        ('=k', 'त्र'), ('=', 'त्र्'),
        ('J', 'श्र'),
        ('}', 'द्व'),
        ('#', 'रू'),
        # General compound matras
        ('kS', 'ौ'),
        ('ks', 'ो'),
        # Single Matras & signs
        ('S', 'ै'),
        ('s', 'े'),
        ('q', 'ु'),
        ('w', 'ू'),
        ('k', 'ा'),
        ('h', 'ी'),
        ('a', 'ं'),
        ('¡', 'ँ'),
        ('`', 'ृ'),
        ('~', '्'),
        ('+', '़'),
        ('W', 'ॅ'),
        ('A', '।'),
        # Single consonants and half consonants
        ('d', 'क'), ('D', 'क्'),
        ('x', 'ग'), ('X', 'ग्'),
        ('p', 'च'), ('P', 'च्'),
        ('N', 'छ'),
        ('t', 'ज'), ('T', 'ज्'),
        ('>', 'झ'),
        ('V', 'ट'),
        ('B', 'ठ'),
        ('M', 'ड'),
        ('<', 'ढ'),
        ('r', 'त'), ('R', 'त्'),
        ('n', 'द'),
        ('u', 'न'), ('U', 'न्'),
        ('i', 'प'), ('I', 'प्'),
        ('c', 'ब'), ('C', 'ब्'),
        ('e', 'म'), ('E', 'म्'),
        (';', 'य'),
        ('j', 'र'),
        ('y', 'ल'), ('Y', 'ल्'),
        ('G', 'ळ'),  # Central Pahari / Garhwali retroflex L
        ('o', 'व'), ('O', 'व्'),
        ('l', 'स'), ('L', 'स्'),
        ('g', 'ह'),
        ('«', '्र'),
        ('z', '्र'),
        ('Q', 'फ'),
    ]

    for k, v in mapping_table:
        s = s.replace(k, v)

    # Phase 5: Resolve sentinels
    s = s.replace(MATRA_I, 'ि')
    s = s.replace(REPH_R, 'र्')
    s = s.replace(DOT_SENTINEL, '.')

    # Phase 6: Post-processing fixes
    # 1. Matra / vowel cleanup:
    s = s.replace('ाे', 'ो')
    s = s.replace('ाै', 'ौ')
    # 2. Fix ordering of anusvara with chhoti i matra:
    s = re.sub(r'([ंँ])ि', r'ि\1', s)
    # 3. Clean up double virama:
    s = s.replace('््', '्')

    return s

if __name__ == '__main__':
    test_cases = [
        "x<+okyh Hkk\"kk dk O;kdj.k",
        "lhth,y&103",
        "orZeku x<+okyh",
        "fØ;k osQ Hksn",
        "laKk loZuke fo'ks\"k.k",
        "cqckS dksV èkjR;w nq[k",
        "NkfG nkG NkGh¿ nkG",
        "Hkfy ukSfu Hkyh¿ ukSfu",
        "oqQowQj oqQtxk oqQf[k",
        "i[kk.kk gfcM+k",
        "ok [kk.kkS [kSd ckS.k pfyxsA",
        "fljuxj~;k vkSj lyk.kh",
        "dk;kZy; esa dke djus dh Hkk\"kk",
        "MkWú ;'koUr flag dBksp",
        "deZ osQ vkèkkj ij",
        "fLFkfr foospu",
        "ukSuku fdrkc ck¡pfy",
        "Cos ukSuk rSa cqF;kS.kh p",
        "feu nkFkqfyu ?kkl dkfV",
        "MkGk fcfV vke >M+~.kk",
        "Hkk\"kkS bR;kl] nknh¿ [kqP;fy",
        "vk.kk@Hoha.kk",
    ]
    print(f"{'INPUT':35} -> {'OUTPUT'}")
    print("-" * 75)
    for tc in test_cases:
        print(f"{tc:35} -> {kruti_to_unicode(tc)}")
