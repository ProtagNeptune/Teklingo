"""Dúdlik Frysk, the written West Frisian taught in Fryslân.

See rules/DUDLIK-FRYSK.md. Fryske Akademy's Paadwizer describes spelling and
apostrophes. The edition adopts number and quotation conventions from the
regional writing references in the hand-off. Word and style checks warn.

MIT licence, like the rest of Teklingo.
"""

import re

CODE = "fy"
RULES_FILENAME = "DUDLIK-FRYSK"

LEGAL_REVIEW = (
    ("beskuldige fan", "feroardiele foar", "skuldich oan"),
    "Kontrolearje de boarne, de reaksje en de stân fan de saak.",
)

MONTHS = (
    "jannewaris|febrewaris|maart|april|maaie|juny|july|augustus|"
    "septimber|oktober|novimber|desimber"
)

WORDS = [
    ("4", r"nei['’]t sein wurdt|der wurdt sein\s*,?\s+dat",
     "sjoch oft it in geroft is. Neam de boarne of lit it fuort"),
    ("6", r"beweare|beweart|bewearde(?:n)?|joech ta|jouwe ta|ta(?:jûn|jaan)|pronk(?:je|et|e|en) mei|mislear(?:je|ret|re|ren)",
     "sjoch oft it tiidwurd in oardiel jout. Brûk bygelyks “sei” of “helle it doel net”"),
    ("7", r"leagen(?:s)?|ferried|ferrie|skandaal|skandalen|skande|saneamd(?:e)?|einlings|nettsjinsteande"
          r"|(?<!,\s)mar(?=\s+\d)",
     "sjoch oft it wurd in oardiel jout. Jou it sifer of it feit"),
    ("8", r"oangeande|tige (?:wichtich|wichtige)",
     "kies in gewoan wurd of lit it fuort as it neat tafoeget"),
    ("15", r"(?:hat|hawwe)(?:\s+[\w’]+){0,7}\s+(?:op\s+\d{4}-\d{2}-\d{2}|yn\s+\d{4})\s+"
           r"(?:goedkard|iepene|publisearre|besletten)",
     "sjoch oft de doetiid past by dit barren op in neamd stuit"),
    ("17", r"do|dû|dyn|dysels",
     "brûk “jo” as jo de lêzer oansprekke"),
]

ABBREVIATIONS = r"[bB]gl\.|[eE]nsfh\."

DATES = [
    r"\b\d{1,2}([/.-])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "puntkomma. Skriuw twa sinnen",
    "streekje as lêsteken. Skriuw twa sinnen",
    "skriuw de ôfkoarting folút, bygelyks “bygelyks” of “ensafuorthinne”",
    "brûk JJJJ-MM-DD foar in folsleine datum",
)
RANGE_MESSAGE = "skriuw it tiidrek folút, bygelyks “fan 2020 oant 2024”"
ITALIC_NOTE = " (negearje it as dit in titel is)"
SENTENCE_MESSAGE = "{count} wurden. Diel de sin op, útsein as de krektens it net talit"  # rule 13
SUMMARY_MESSAGE = "Flaters: {errors}. Warskôgings: {warnings}. In telling is gjin oardiel."

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "brûk bûgde oanhellingstekens om in sitaat hinne, lykas yn “Klear”",
    "quote_space_message": "helje de spaasje binnen de oanhellingstekens fuort",
    "decimal_message": "brûk in komma yn in desimaal getal (1,9)",
    "group_message": "kontrolearje oft it in hoemannichte is. Skriuw bygelyks 40\u00a0000",
    "four_digits_message": "lit fjouwer sifers byinoar, bygelyks 5000",
    "percent_message": "skriuw “prosint” yn in sin en set in fêste spaasje foar % yn in tabel",
    "reference": r"alinea(?:’s)?|diel(?:en)?|figuer(?:en)?|haadstik(?:ken)?|kêst(?:en)?|les(?:sen)?|nûmer(?:s)?"
                 r"|paragraaf|punt(?:en)?|regel(?:s)?|side(?:n)?|tabel(?:len)?|taheakke(?:n)?|ferzje(?:s)?|§",
    "list_join": r"en|of",  # a reference word covers a list: 2.1 en 2.2
    "quantity": r"euro(?:’s)?|liter|meter|kilometer|kilo|ton|miljoen|miljard|prosint|persintaazje",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_after": r"oere(?:n)?",
    "time_from": r"fan|tusken",
    "time_to": r"oant|ta|en",
}

QUOTE_PAIRS = {"“": "”"}

STRAIGHT_APOSTROPHE = re.compile(r"(?<=\w)'(?=\w)|(?<!\w)'(?=(?:e|k|m|t)\b)", re.I)
# Compound labels such as 5km-rûte do not follow the standalone quantity rule.
ATTACHED_UNIT = re.compile(r"(?<![\w.,/-])\d+(?:[,.]\d+)?(?:mm|cm|km|mg|kg|ha)(?![\w’'-])")
# Paadwizer Ch. 4 omits diacritics on capitals by default, so check lowercase diacritics only.
MISSING_DIACRITIC = re.compile(r"(?<![\w-])(?:[dD]udlik(?:e|ens)?|utlis|[pP]oezy)(?![\w’'])")


def extra_checks(line, prose, add):
    for match in STRAIGHT_APOSTROPHE.finditer(prose):
        add("warning", "20", "brûk de bûgde apostrof (’)", prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "set in spaasje tusken it getal en de ienheid", prose, match)
    for match in MISSING_DIACRITIC.finditer(prose):
        add("warning", "20", "kontrolearje it aksint of dielteken, lykas yn “dúdlik”, “útlis” en “poëzy”", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'It kantoar is iepen fan 9.30 oant 12.00 oere.',
        "De ried karde it plan goed op 2024-03-12. De regeling jildt foar hierders. Jo hawwe in pas nedich.",
        "De brêge is tichtgien. It fabryk hat sûnt 2024 gjin wetter brûkt.",
        "Neffens it rapport kin it plan mear kostje. It buro sei dat de priis heger wêze soe as de bou langer duorre.",
        "De boarne seit dat de priis op syn minst 4,5 miljoen euro is. De sleat is 3,5 km lang. De fracht waacht 6\u00a0kg.",
        "Yn 2025 wie it 5000 liter. De ried joech 40\u00a0000 euro út. De tabel jout 7,5\u00a0%.",
        "Sjoch paragraaf 4.2, tabel 12005 en ferzje 2.4. De seal giet om 17.00 oere iepen.",
        "Wêr’t it paad by ’t hûs komt, steane âlde beammen. Sa’n bêd stiet yn ’e keamer. Utlis stiet yn it rapport. It stik is dúdlik. Lês poëzy.",
        "De skoalle bleau iepen, mar 14 learlingen bleaune thús.",
        "Yn it nije plan stiet in 5km-rûte. It label “Yn behanneling” stiet by twa nije plannen.",
        "De foarsitter sei “Do beweardest dat it in skandaal wie, mar ik jou allinnich de sifers.”",
        "Yn it ferslach stiet “Der wurdt sein dat it in skandaal is\nen dat de ried de útkomst einlings bekend makke.”",
        "De boarne skreau “It wurd ‘skandaal’ komt fan immen dy’t by ’t hûs stie.”",
        "Wêr is it rapport? Sjoch út!",
    ],
    "bad": [
        ("De wethâlder is, nei’t sein wurdt, fuort.", [("warning", "4")]),
        ("Der wurdt sein dat it rapport klear is.", [("warning", "4")]),
        ("De foarsitter joech ta dat de priis feroare wie.", [("warning", "6")]),
        ("De ried makke it plan einlings bekend.", [("warning", "7")]),
        ("Dat wie ferried. Der kamen mar 12 besikers.", [("warning", "7")]),
        ("De ried stelde oangeande de dyk in plan op.", [("warning", "8")]),
        ("De skoalle hat de kursus op 2025-02-14 iepene.", [("warning", "15")]),
        ("Do moatst de rekken meistjoere.", [("warning", "17")]),
        ("It is klear; de ried sil it lêze.", [("error", "16")]),
        ("It is klear — de ried sil it lêze.", [("error", "16")]),
        ("Dat jildt Bgl. foar de seal.", [("error", "16")]),
        ("Dat jildt foar de seal ensfh.", [("error", "16")]),
        ("It projekt rûn fan 2020–2024.", [("warning", "16")]),
        ("It jildt fan 3/04/2025 ôf.", [("warning", "18")]),
        ("It jildt fan 03-04-2025 ôf.", [("warning", "18")]),
        ("It jildt fan 3 april 2025 ôf.", [("warning", "18")]),
        ("De ôfstân is 3.5 km.", [("error", "20")]),
        ("De wearde is 1.9.", [("warning", "20")]),
        ("De ôfstân is 3,5km.", [("warning", "20")]),
        ("De kosten binne 40000 euro.", [("warning", "20")]),
        ("De kosten binne 40 000 euro.", [("warning", "20")]),
        ("De kosten binne 40.000 euro.", [("warning", "20")]),
        ("It giet om 5.000 euro.", [("warning", "20")]),
        ("It oandiel is 7,5%.", [("warning", "20")]),
        ('De status is "Klear".', [("warning", "20")]),
        ("De status is “ Klear”.", [("warning", "20")]),
        ("De status is “Klear ”.", [("warning", "20")]),
        ("It plan dat jo yn 'e kast fine.", [("warning", "20")]),
        ("Wêr't it stik leit.", [("warning", "20")]),
        ("Lês de utlis.", [("warning", "20")]),
        ("De ried sei “De bou is klear.” Dat wie in skandaal.", [("warning", "7")]),
        (" ".join(["wurd"] * 26) + ".", [("warning", "13")]),
    ],
}
