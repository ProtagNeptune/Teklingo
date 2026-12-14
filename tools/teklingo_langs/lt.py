"""Aiški lietuvių kalba (lt), standard written Lithuanian.

The word checks follow rules/AISKI-LIETUVIU-KALBA.md and the clear-writing
guide of the European Commission. Typography follows Lietuvių kalbos rašyba
and the university and municipal guidance recorded in .handoff/lt.md.
"""

import re

CODE = "lt"
RULES_FILENAME = "AISKI-LIETUVIU-KALBA"

LEGAL_REVIEW = (
    ("kaltinamas", "kaltinama", "nuteistas", "nuteista"),
    "Patikrinkite šaltinį, atsakymą ir proceso etapą.",
)

WORDS = [
    ("4", r"esą|neva|girdėti,?\s+kad|kalbama,?\s+kad",
     "patikrinkite teiginį ir nurodykite šaltinį"),
    ("6", r"prisipažin(?:o|au|ai)|prisipažįsta|pasigyr(?:ė|iau|ei)|giriasi|patyrė\s+fiasko",
     "patikrinkite, ar tinka neutralus veiksmažodis, pavyzdžiui, „pasakė“"),
    ("7", r"skandal\w*|gėding\w*|vadinam(?:asis|oji|ojo|osios|ieji|uosius|ąją)"
          r"|pagaliau|rekord\w*|(?:vos|tik)(?=\s+\d)|nepaisant",
     "patikrinkite, ar žodis nurodo faktą, ribą arba šaltinyje nurodytą ryšį"),
    ("8", r"pažymėtina,?\s+kad|atlikti\s+patikrinimą|vykdyti\s+stebėseną|iniciju\w*"
          r"|ženkl(?:i(?:ai|os|ų|ą|us|as|am|a)?|aus)"
          r"|ženkl(?:us|ų)\s+(?:padidėjim|sumažėjim|augim|nuosmuk|pokyt|skirtum)\w*",
     "jei prasmė lieka ta pati, vartokite įprastesnį žodį arba pateikite skaičių"),
    ("17", r"tu|tau|tave|tavo|pareiškėjas\s+privalo"
           r"|(?<=[a-ząčęėįšųūž,]\s)(?-i:Jūs|Jūsų|Jums|Jus|Jumis)",
     "jei kreipiatės į skaitytoją, rinkitės mandagią formą „jūs“ arba veiksmažodį be įvardžio"),
]

ABBREVIATIONS = r"[pP][vV][zZ]\.|[tT]\.\s*y\.|[iI][rR]\s+(?:[kK][tT]|[pP][aA][nN])\.|[tT]\.\s*t\."

MONTHS = (
    "sausio|vasario|kovo|balandžio|gegužės|birželio|liepos|rugpjūčio|"
    "rugsėjo|spalio|lapkričio|gruodžio"
)
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    r"\b\d{4}([./ ])\d{2}\1\d{2}\b",
    r"\b\d{4}(?:\s+(?:m\.|metų|metais))?\s+(?:" + MONTHS + r")\s+\d{1,2}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "kabliataškį pakeiskite tašku arba tinkamu jungtuku",
    "skyrybos brūkšnį pakeiskite tašku arba tinkamu jungtuku",
    "santrumpą pakeiskite visu žodžiu arba visu junginiu",
    "tikslią datą rašykite ISO formatu (YYYY-MM-DD)",
)
RANGE_MESSAGE = "ribas rašykite žodžiais, pavyzdžiui, „nuo 2022 iki 2025 metų“"
ITALIC_NOTE = " (jei tai pavadinimas, išlaikykite jo rašybą)"
SENTENCE_MESSAGE = "žodžių sakinyje: {count}. Skaidykite sakinį, nebent to reikalauja tikslumas"  # rule 13
SUMMARY_MESSAGE = "Klaidų: {errors}. Įspėjimų: {warnings}. Skaičius nėra nuosprendis."

# Lithuanian references also commonly put the number before the noun (2.4 skyrius).
REFERENCES = (
    r"skyr(?:ius|iaus|iui|ių|iuje|iumi|iai|iams|iais|iuose)|punkt\w*|papunkt\w*"
    r"|dal(?:is|ies|į|yje|imi|ys|ių|ims|imis|yse)"
    r"|lentel\w*|paveiksl\w*|pav\.|taisyk\w*|pamok\w*|pried\w*|straipsn\w*|str\."
    r"|versij\w*|kod\w*|numer\w*|nr\.|§"
)
TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "vartokite lietuviškas kabutes „…“",
    "quote_space_message": "tarp kabučių ir jomis išskirto teksto tarpo nereikia",
    "decimal_message": "dešimtainę dalį skirkite kableliu, pavyzdžiui, 2,75",
    "group_message": "skaitmenis grupuokite po tris su nepertraukiamuoju tarpu, pavyzdžiui, 24\u00a0000",
    "percent_message": "prieš % rašykite nepertraukiamąjį tarpą",
    "spelling": [
        (r"[^\W\d_]+'[^\W\d_]+", "kai reikia apostrofo, vartokite ženklą (’)"),
    ],
    "reference": REFERENCES,
    "not_decimal_after": REFERENCES,  # section words after the number
    # Clock times: 7.30 val., 7.30–16.30 val., nuo 8.00 iki 17.00.
    "time_after": r"val\.?",
    "time_from": r"nuo",
    "time_to": r"iki",
    "list_join": r"ir|arba",  # a reference word covers a list: 2.1 ir 2.2
    "quantity": r"eur\w*|milijon\w*|milijard\w*|tūkstan\w*|mln|mlrd|tūkst|procent\w*|proc",
}
QUOTE_PAIRS = {"„": "“”"}

UNIT_SPACE = re.compile(r"(?<=\d)[ \u2009\t]*(?:km|cm|mm|kg|mg|g|ha|°C|Eur|€)(?![\w’-])")
PLURAL_AFTER_NUMBER = re.compile(
    r"(?<![\w.,:/-])(?P<number>\d+(?:[ \u00a0\u202f]\d{3})*)[ \u00a0\u202f]+"
    r"(?:eurai|eurus|prašymai|prašymus)\b", re.I
)
PLURAL_ONLY_NOUN = re.compile(r"\b(?:du metus|tris metus|du metai|trys metai|dvi durys|dvi duris)\b", re.I)


def extra_checks(line, prose, add):
    for match in UNIT_SPACE.finditer(prose):
        add("warning", "20", "tarp skaičiaus ir vieneto žymens rinkitės nepertraukiamąjį tarpą", prose, match)
    for match in PLURAL_AFTER_NUMBER.finditer(prose):
        last_two = int(match["number"][-2:])
        if last_two % 10 == 0 or 11 <= last_two <= 19:
            add("warning", "19", "patikrinkite daugiskaitos kilmininką po skaičiaus", prose, match)
        elif last_two % 10 == 1:
            add("warning", "19", "patikrinkite vienaskaitą po skaičiaus, kuris baigiasi žodžiu „vienas“", prose, match)
    for match in PLURAL_ONLY_NOUN.finditer(prose):
        add("warning", "19", "rinkitės dauginį skaitvardį, pavyzdžiui, „dveji metai“ arba „dvejos durys“", prose, match)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Darbo laikas nuo 8.00 iki 17.00. Žr. skyrius 2.1 ir 2.2.',
        "Taryba patvirtino planą 2025-03-12. Planas galioja iki metų pabaigos. Pateikite prašymą.",
        "Ką nurodo ataskaita? Perskaitykite pirmą pastraipą.",
        "Taryba rinkdavosi pirmadieniais. Patikrinkite, ar jūsų paraiška gauta.",
        # Quotations preserve their wording and punctuation, including across lines.
        "Ministerija pakartojo žodžius „Esą tai skandalas; gauti tik 4%“.",
        "Pranešime rašoma „Esą tai įvyko.\nKalbama, kad tai skandalas“. Ataskaita paskelbta gegužę.",
        # Sourced uncertainty and quantities qualify the fact.
        "Ataskaitoje nurodyta, kad darbai gali pabrangti, jei teks keisti pamatus.",
        f"Tarnybos duomenimis, kainos padidėjo apie 4{NB}%. Reikės bent 20 prašymų.",
        f"Kelias yra 2,75{NB}km ilgio. Maišas sveria 12{NB}kg. Remontas kainavo 15{NB}Eur.",
        f"Parama siekė 24{NB}000 eurų. Ji kainavo 4000 eurų. Liko 4{NB}000 eurų.",
        "Gautas 21 prašymas. Gavome 22 prašymus ir 12 paraiškų. Praėjo treji metai.",
        "Liko 12 eurų. Atgavome 21 eurą. Reikia 22 eurų. Kaina 2,50 euro.",
        "2025 metais įrašytas kodas 4000 ir numeris 12345. Posėdis prasideda 14.30 val.",
        "Žiūrėkite 2.4 skyrių ir 3.2 lentelę. Skyriaus 2.4 pabaigoje yra nuoroda. Tai versija 2.0.",
        "Remiantis 2.4 skyriumi, 2.24 str. ir 3.1 pav., duomenys pateikti lentelėje.",
        "Savivaldybė įrengė 14 naujų kelio ženklų ir pakeitė senus kelio ženklus.",
        "Autorė T. Y. Kazlauskaitė parašė pranešimą apie 2025 metų biudžetą.",
        "Rytą čia žąsys ėda žirnius ir geria iš šaltinio. Žyma ĄČĘĖĮŠŲŪŽ.",
        "Užklausoje minima išgalvota pavardė „Lerave“. Patikrinome Lerave’o prašymą.",
    ],
    "bad": [
        ("Ministrė esą perskaitė išvadas.", [("warning", "4")]),
        ("Atstovas pasigyrė rezultatu.", [("warning", "6")]),
        ("Taryba pagaliau paskelbė protokolą.", [("warning", "7")]),
        ("Atėjo tik 12 žmonių.", [("warning", "7")]),
        ("Pažymėtina, kad taryba paskelbė protokolą.", [("warning", "8")]),
        ("Kainos ženkliai padidėjo.", [("warning", "8")]),
        ("Ataskaitoje minimas ženklus padidėjimas.", [("warning", "8")]),
        ("Pareiškėjas privalo pateikti prašymą.", [("warning", "17")]),
        ("Tu gali pateikti prašymą.", [("warning", "17")]),
        ("Patikrinkite, ar Jūsų paraiška gauta.", [("warning", "17")]),
        ("Kurso metu, pvz., galite skaityti ataskaitas.", [("error", "16")]),
        ("Rašte vartojama forma t.y.", [("error", "16")]),
        ("Rašte minimos mokyklos ir kt.", [("error", "16")]),
        ("Rašte minimos mokyklos ir pan.", [("error", "16")]),
        ("Rašte minimos mokyklos ir t. t.", [("error", "16")]),
        ("Planas parengtas; taryba jį svarsto.", [("error", "16")]),
        ("Taryba — kaip rašoma ataskaitoje — skyrė lėšų.", [("error", "16")]),
        ("Programa apima 2022–2025 metus.", [("warning", "16")]),
        ("Taryba posėdžiavo 2025 m. kovo 12 d.", [("warning", "18")]),
        ("Taryba posėdžiavo 2025 03 12.", [("warning", "18")]),
        ("Taryba posėdžiavo 12/03/2025.", [("warning", "18")]),
        ("Taryba posėdžiavo 12 kovo 2025.", [("warning", "18")]),
        ("Liko 12 eurai.", [("warning", "19")]),
        ("Gavome 30 prašymus.", [("warning", "19")]),
        ("Gauti 21 prašymai.", [("warning", "19")]),
        ("Garantija galioja tris metus.", [("warning", "19")]),
        ('Sistemoje rodoma "Gautas".', [("warning", "20")]),
        ("Sistemoje rodoma „Gautas”.", [("warning", "20")]),
        ("Sistemoje rodoma „ Gautas “.", [("warning", "20")]),
        (f"Kelias yra 2.75{NB}km ilgio.", [("error", "20")]),
        ("Nuoma pabrango 6%.", [("warning", "20")]),
        ("Remontas kainavo 24.000 eurų.", [("warning", "20")]),
        ("Remontas kainavo 24 000 eurų.", [("warning", "20")]),
        ("Remontas kainavo 24000 eurų.", [("warning", "20")]),
        ("Maišas sveria 12kg.", [("warning", "20")]),
        ("Maišas sveria 12 kg.", [("warning", "20")]),
        ("Patikrinome Lerave'o prašymą.", [("warning", "20")]),
    ],
}
