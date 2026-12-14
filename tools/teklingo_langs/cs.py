"""Srozumitelná čeština (cs): standard written Czech for a general audience.

The word checks follow rules/SROZUMITELNA-CESTINA.md. The government content
guide, Czech Language Institute references and CzechEncy are listed in
.handoff/cs.md.
"""

import re

CODE = "cs"
RULES_FILENAME = "SROZUMITELNA-CESTINA"

LEGAL_REVIEW = (
    ("obviněn", "obviněna", "obžalován", "obžalována", "odsouzen", "odsouzena"),
    "Ověřte zdroj, vyjádření a fázi řízení.",
)

WORDS = [
    ("4", r"prý|údajně|říká se, že|proslýchá se|podle zákulisních informací",
     "Ověřte zprávu a uveďte její zdroj."),
    ("6", r"tvrd(?:í|il[aiy]?|it)(?=,?\s+že)|přizna(?:l[aiy]?|t)(?=,?\s+že)"
          r"|chlubil[aiy]?\s+se|se\s+chlubil[aiy]?|selha(?:t|l[aiy]?)|otočil[aiy]?\s+o\s+180\s+stupňů",
     "Ověřte, zda sloveso hodnotí. Podle významu použijte třeba „uvedl“ nebo „nedosáhl cíle“."),
    ("7", r"skandál\w*|ostud\w*|zrad\w*|katastrof\w*|takzvan\w*|konečně|pouh\w*"
          r"|(?:jen|pouze)(?=\s+\d)|navzdory|dramatick\w*|obrovsk\w*|masivn\w*|rekord\w*",
     "Ověřte, zda slovo hodnotí. Uveďte číslo nebo fakt a jeho zdroj."),
    ("8", r"aplikova\w*|přibližně|následně|prov[ée](?:st|dl[aiy]?|de|dou)\s+kontrolu"
          r"|za účelem|je třeba zdůraznit|zásadní\w*",
     "Zvažte běžné slovo nebo kratší obrat."),
    # A specific date can also locate a real process. Warn without inferring completion.
    ("15", r"(?:schvalova|podepisova|zveřejňova)l[aiy]?(?=[^.!?]{0,48}\b\d{4}-\d{2}-\d{2}\b)",
     "Ověřte vid slovesa. Pro ukončený děj použijte třeba „schválila“ nebo „podepsala“."),
    ("17", r"žadatel(?:ka)?\s+je\s+povin(?:en|na)|je nutné\s+vyplnit|je třeba\s+předložit",
     "Pokud píšete návod, obraťte se přímo na čtenáře."),
    ("17", r"(?<=[^\s.!?]\s)(?-i:Vy|Vás|Vám|Vámi|Váš|Vaše|Vaši|Vaší|Vašich|Vašeho|Vašemu|Vašem|Vaším|Vašim|Vašimi)",
     "Ve veřejném návodu pište „vy“, „vám“ a „váš“ s malým písmenem. V dopise zachovejte velké."),
]

# Rule 16. The handbook recognizes these abbreviations. The edition spells them out.
ABBREVIATIONS = (
    r"[nN][aA][pP][řŘ]\.|[tT][jJ]\.|[tT][zZ][nN]\.|[mM][jJ]\."
    r"|[aA][tT][dD]\.|[aA][pP][oO][dD]\.|[aA][tT][pP]\.|[tT][zZ][vV]\."
)

MONTHS = (
    "ledna|února|března|dubna|května|června|července|srpna|září|října|listopadu|prosince"
)
DATES = [
    r"(?<![\w./-])\d{1,2}\.\s*\d{1,2}\.\s*\d{4}(?![\w/-])",
    r"(?<![\w./-])\d{1,2}([/-])\d{1,2}\1\d{4}(?![\w/-]|\.\d)",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")\s+\d{4}\b",
    r"\b\d{4}-(?:\d-\d{1,2}|\d{2}-\d)\b",
]

MESSAGES = (
    "Místo středníku napište dvě věty.",
    "Větnou pomlčku nahraďte tečkou nebo spojkou.",
    "Vypište zkratku slovy. Například „to znamená“ nebo „a tak dále“.",
    "Úplné datum pište ve formátu RRRR-MM-DD.",
)
RANGE_MESSAGE = "V souvislém textu vypište rozsah. Například „od roku 2020 do roku 2024“."
ITALIC_NOTE = " (V kurzivě může jít o název.)"
SENTENCE_MESSAGE = "Věta má {count} slov. Rozdělte ji, pokud to přesnost dovolí."  # rule 13
SUMMARY_MESSAGE = "Chyby: {errors}. Upozornění: {warnings}. Počet není verdikt."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "V českém textu použijte dvojité uvozovky „…“.",
    "quote_space_message": "Uvozovky připojte k textu bez vnitřních mezer.",
    "decimal_message": "U desetinného čísla použijte čárku, například 2,5.",
    # Four digits can be left ungrouped. Dots are allowed in administrative sums.
    "group_message": "V množství oddělte trojice číslic nezlomitelnou mezerou. U desetinného čísla použijte čárku.",
    "percent_message": "Pokud % znamená „procent“, vložte před něj nezlomitelnou mezeru. "
                       "Přídavné jméno můžete vypsat jako „7procentní“.",
    "spelling": [
        (r"[^\W\d_]+'[^\W\d_]+", "V sazbě použijte apostrof ’. Přesné znění jmen a citací zachovejte."),
    ],
    "reference": r"kapitol\w*|oddíl\w*|část\w*|bod\w*|polož\w*|tabul\w*|člán\w*|čl\.|odstav\w*|odst\."
                 r"|§|verz\w*|kód\w*|formulář\w*|příloh\w*|číslo(?:\s+(?:dokladu|žádosti|zakázky|objednávky|spisu|jednací))?"
                 r"|č\.|obráz\w*|obr\.|pravidl\w*|lekc\w*",
    # A time of day such as 7.45 h is not a decimal, nor are both times of
    # "od 8.00 do 16.00". "2.5 h" is still checked. A bare "v 7.45" stays a warning.
    "time_before": r"v|ve|od|do",
    "time_after": r"h|hod\.|hod|hodin",
    "time_from": r"od",
    "time_to": r"do",
    "list_join": r"a|nebo|až",  # a reference word covers a list: 2.1 a 2.2
    "quantity": r"Kč|eur[ao]?|korun\w*|dolar\w*|milion\w*|miliard\w*|procent\w*|"
                r"(?:kilo)?metr(?:u|y|ů|em|ech)?|litr(?:u|y|ů|em|ech)?|kWh",
}

# Also close on the wrong curly mark so it cannot hide text on later lines.
QUOTE_PAIRS = {"„": "“”"}

# Keep the check to common unit symbols. Joined symbols can be adjectives.
UNIT_SPACE = re.compile(r"(?<=\d)[ \t\u2009]+(?:km|cm|mm|m|kg|mg|g|l|ha|kWh|Kč|°C)(?![\w'’])")
ORDINAL_SUFFIX = re.compile(r"(?<![\w.,/-])\d{1,4}[-\u2011]?(?:tý|tá|té|tého|tému|tém|mé|mý|mého|mi|ti)\b")


def extra_checks(line, prose, add):
    for match in UNIT_SPACE.finditer(prose):
        add("warning", "20", "Mezi hodnotu a značku jednotky vložte nezlomitelnou mezeru.", prose, match)
    for match in ORDINAL_SUFFIX.finditer(prose):
        add("warning", "20",
            "Číslici pište bez koncovky. Po řadové číslovce napište tečku, třeba „7. ročník“.", prose, match)


NBSP = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Úřad je otevřen od 8.00 do 16.00. Pokladna otevírá v 7.45 h.',
        "Obec schválila plán 2025-03-19. Plán obsahuje cíl 32" + NBSP + "%.",
        "Pošlete žádost. Pokud vám chybí doklad, vyžádejte si kopii.",
        "Podle zprávy se práce mohou zpozdit. Pokud zaprší, rada by mohla posunout termín.",
        "Podle průzkumu klesly ceny asi o 5" + NBSP + "%. Podle plánu může přibýt až 800 přípojek.",
        "Správce uvedl, že čerpadlo kontroloval každý týden.",
        "Zpráva uvádí: „Údajně je to skandál; firma se chlubila, že prodala např. 40 bytů.“",
        "Zpráva uvádí: „Použili jsme stav ‚Uzavřeno‘.“",
        "Zpráva uvádí: „Prý otevřeli most.\nOdklad byl údajně krátký.“ Podle zprávy most stojí.",
        "Stezka měří 2,5" + NBSP + "km. Pytel váží 1,2" + NBSP + "kg. Pás je široký 1,4 metru.",
        "Cena je 40" + NBSP + "000" + NBSP + "Kč. Dílna vydala 4250" + NBSP + "Kč. Úhel je 30°.",
        "Pětikilometrový okruh je otevřený. Plán počítá se 7procentní slevou.",
        "V roce 2025 vyšla tabulka 1.2. Bod 4.3 odkazuje na oddíl 5.2 a kód 38200.",
        "Zapište číslo dokladu 45271 a číslo žádosti 11231.",
        "Vyplňte formulář 3.1 a přílohu 2.4. Úřad otevírá v 7.45 h a zavírá v 16.30 hod.",
        "Od roku 2020 do roku 2024 obec vedla evidenci. V 7. ročníku se žáci učili měřit.",
        "Škola má 2 schválené plány a 5 schválených rozpočtů.",
        "Ředitel uvedl jméno D’Orvek. Údaje zůstaly v záhlaví. Potvrdil, žes dorazil.",
    ],
    "bad": [
        ('Cesta trvá 2.5 h.', [('warning', '20')]),
        ("Předseda údajně dostal zprávu.", [("warning", "4")]),
        ("Starostka přiznala, že rozpočet obsahuje chybu.", [("warning", "6")]),
        ("Obec otevřela pouhé 3 zastávky.", [("warning", "7")]),
        ("Úřad následně provede kontrolu.", [("warning", "8")]),
        ("Rada schvalovala rozpočet 2025-03-19.", [("warning", "15")]),
        ("Žadatel je povinen poslat formulář.", [("warning", "17")]),
        ("Potvrzení Vám pošleme zítra.", [("warning", "17")]),
        ("Obec zveřejnila plán; rada ho schválila.", [("error", "16")]),
        ("Plán byl hotový – aspoň podle rady.", [("error", "16")]),
        ("Zpráva popisuje roky 2020–2024.", [("warning", "16")]),
        ("Vystavují např. plány, rozpočty atd.", [("error", "16")]),
        ("Rada zasedala 19. 3. 2025.", [("warning", "18")]),
        ("Rada zasedala 19/03/2025.", [("warning", "18")]),
        ("Rada zasedala 19. března 2025.", [("warning", "18")]),
        ("Rada zasedala 2025-3-19.", [("warning", "18")]),
        ('Záznam uvádí stav "Vyřízeno".', [("warning", "20")]),
        ("Záznam uvádí stav „ Vyřízeno “.", [("warning", "20")]),
        ("Záznam uvádí stav „Vyřízeno”.", [("warning", "20")]),
        ("Trasa měří 2.5" + NBSP + "km.", [("error", "20")]),
        ("Pás měří 2.5 metru.", [("error", "20")]),
        ("Trasa měří 2.5.", [("warning", "20")]),
        ("Město vysadilo 40000 stromů.", [("warning", "20")]),
        ("Město vysadilo 40 000 stromů.", [("warning", "20")]),
        ("Částka činí 42.000" + NBSP + "Kč.", [("warning", "20")]),
        ("Sleva činí 7%.", [("warning", "20")]),
        ("Ceník uvádí 7% slevu.", [("warning", "20")]),
        ("Pás měří 2,5 km.", [("warning", "20")]),
        ("Rozpočet uvádí 4500 Kč.", [("warning", "20")]),
        ("List uvádí jméno D'Orvek.", [("warning", "20")]),
        ("Škola otevřela 7-mý ročník.", [("warning", "20")]),
        ("Test je pro děti od 10ti let.", [("warning", "20")]),
    ],
}
