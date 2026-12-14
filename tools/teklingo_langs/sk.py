"""Zrozumiteľná slovenčina (sk): standard written Slovak.

Word checks follow rules/ZROZUMITELNA-SLOVENCINA.md and the Slovak edition
of the European Commission's clear-writing guide. Typography follows
Pravidlá slovenského pravopisu, the EU style guide and Slovenská reč.
See .handoff/sk.md for sources and coverage.
"""

import re

CODE = "sk"
RULES_FILENAME = "ZROZUMITELNA-SLOVENCINA"

LEGAL_REVIEW = (
    ("obvinený", "obvinená", "obžalovaný", "obžalovaná", "odsúdený", "odsúdená"),
    "Overte zdroj, vyjadrenie a štádium konania.",
)

WORDS = [
    ("4", r"vraj|údajne|hovorí sa, že",
     "overte tvrdenie, uveďte jeho zdroj alebo ho vynechajte"),
    ("6", r"tvrd(?:iť|í|ia|il|ila|ilo|ili)|prizna(?:ť|l|la|lo|li)(?=\s+sa|,\s+že)"
          r"|pochváli(?:ť|l|la|lo|li)\s+sa|sa\s+(?:\w+\s+)?pochváli(?:ť|l|la|lo|li)"
          r"|zlyh(?:ať|al|ala|alo|ali)|otoči(?:ť|l|la|lo|li)\s+o\s+180\s+stupňov",
     "zvážte neutrálne sloveso, napríklad „uviedol“ alebo „zmenil stanovisko“"),
    ("7", r"škandál\w*|hanb(?:a|y|u|ou)|katastrof\w*|konečne|dramatick\w*|rekordn\w*"
          r"|(?:iba|len)(?=\s+(?:o\s+)?\d)",
     "overte, či slovo nepridáva hodnotenie, a uveďte fakt alebo číslo"),
    ("8", r"za účelom|následne|vykona(?:ť|l|la|lo|li)\s+kontrolu"
          r"|dispon(?:ovať|uje|ujú)|je potrebné zdôrazniť, že",
     "použite bežné slová alebo vynechajte výplň"),
    ("17", r"(?:je potrebné|je nutné)\s+\w+ť|prosí sa o|žiadatelia sú povinní",
     "ak je to pokyn pre čitateľa, obráťte sa naňho priamo, napríklad „Pošlite žiadosť“"),
]

ABBREVIATIONS = r"[nN]apr\.|[tT]\.\s*[jJ]\.|[tT]zn\.|[aA]tď\."

MONTHS = "januára|februára|marca|apríla|mája|júna|júla|augusta|septembra|októbra|novembra|decembra"
DATES = [
    r"(?<![\w./-])\d{1,2}([./-])[ \u00a0]*\d{1,2}\1[ \u00a0]*\d{4}(?!\w|[./-]\d)",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "bodkočiarku nahraďte bodkou alebo spojkou",
    "pomlčku vo vete nahraďte bodkou alebo spojkou",
    "výraz napíšte celý, napríklad „napríklad“ alebo „to znamená“",
    "úplný dátum napíšte vo formáte RRRR-MM-DD",
)
RANGE_MESSAGE = "rozsah zapíšte slovami, napríklad „od roku 2020 do roku 2024“"
ITALIC_NOTE = " (ak ide o názov, ponechajte ho v pôvodnom znení)"
SENTENCE_MESSAGE = "{count} slov: rozdeľte vetu, ak to presnosť dovolí"  # rule 13
SUMMARY_MESSAGE = "Chyby: {errors}. Upozornenia: {warnings}. Počet nie je verdikt."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "na vonkajší citát použite slovenské úvodzovky „…“",
    "quote_space_message": "odstráňte medzery medzi úvodzovkami a citátom",
    "decimal_message": "v desatinnom čísle použite čiarku (1,9)",
    "group_message": "v množstve od štyroch číslic oddeľte trojice nezalomiteľnou medzerou (5 000)",
    "group_min_digits": 4,
    "year_before": r"rok|roku|rokom|rokoch|roky|letopočet|letopočtu",
    "percent_message": "pred % vložte nezalomiteľnú medzeru (1,9 %)",
    "spelling": [
        (r"(?:kdes|čos|ktos|bols)'", "pri vypustenej hláske použite typografický apostrof ’"),
    ],
    "reference": r"kapitol\w*|podkapitol\w*|člán\w*|čl\.|časť|časti|častí|sekci\w*"
                 r"|bod\w*|odsek\w*|ods\.|paragraf\w*|§|tabuľ\w*|obráz\w*"
                 r"|lekci\w*|pravidl\w*|verzi\w*|príloh\w*|kód\w*|číslo|čísla|číslom|č\.",
    "list_join": r"a|alebo",  # a reference word covers a list: 2.1 a 2.2
    "quantity": r"eur(?:o|a|á|ám|ách|ami)?|dolár\w*|milión\w*|miliard\w*"
                r"|(?:kilo)?metr(?:a|e|ov|om|ami|och)|(?:kilo)?meter|litr(?:a|e|ov|om|ami|och)|liter"
                r"|percent(?:o|a|á)?|percente|minút\w*|hodín|hodin\w*|kus\w*|miest|obyvateľ(?:a|ov|om|och|mi)?|ľudí",
    # A full stop is usual in clock times, for example "o 10.30 hod.".
    "time_before": r"o|od|do",
    "time_after": r"hod\.|h",
    "time_from": r"od",
    "time_to": r"do",
}

QUOTE_PAIRS = {"„": "“”"}

UNIT_SPACE = re.compile(
    r"(?<![\w./-])\d+(?:,\d+)?[ \t\u2009]*(kg|mg|g|km|cm|mm|m|ha|l|°C|€)(?![\w’'])"
)
PUNCT_SPACE = re.compile(r"(?<=\w)[ \t\u00a0\u202f]+[?!]")


def extra_checks(line, prose, add):
    for match in UNIT_SPACE.finditer(prose):
        before = prose[:match.start()]
        if (match.group(1) in ("g", "m", "l")
                and prose[match.end():match.end() + 1] == ")"
                and before.rfind("(") <= before.rfind(")")):
            continue
        add("warning", "20", "medzi číslom a značkou jednotky vložte nezalomiteľnú medzeru", prose, match)
    for match in PUNCT_SPACE.finditer(prose):
        add("warning", "20", "otáznik alebo výkričník píšte hneď za slovom", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Úrad je otvorený od 8.00 do 16.00. Stretnutie sa začne o 10.30 hod.',
        "Obec otvorila most 2025-05-20. Obec v apríli opravovala most. Cesta je otvorená.",
        "Pošlite žiadosť. Skontrolujte, či je váš podpis čitateľný.",
        "Podľa správy môže oprava stáť viac, ak sa zmení cena ocele.",
        "Firma uviedla, že jej zisk dosiahol rekord. Miestnosti sú iba pre zamestnancov.",
        "Ministerka povedala „Údajne je to škandál; zvládli len 3%, napr. v lete.“",
        "Správa uvádza „Stav ‚Schválená‘ sa údajne zmenil.“",
        "Ministerka uviedla „Most stojí.\nÚdajne bola stavba drahá.“ Obec ešte neuviedla cenu.",
        "Vrece obsahuje 1,9 kg múky. Úsek má 2,5 km. Vlhkosť dosiahla 20 %.",
        "Meter štvorcový stojí 5 €. Teplota bola 18 °C. Kúpili 5 000 litrov vody.",
        "V roku 2024 mesto otvorilo bazén. Od roku 2020 do roku 2024 obec rástla.",
        "Pozrite si bod 1.2 a tabuľku 2.1. Kód 5048 je v prílohe. Stretnutie sa začalo o 10.30 hod.",
        "Podľa § 5 ods. 2 g) zákona je zoznam verejný. V 2024 obyvateľstvo platilo daň.",
        "Dve schválené žiadosti, päť schválených žiadostí, o piatich schválených žiadostiach.",
        "Ľad sa roztopil. Kôň pri vŕbe žerie. Nápis znel „ĽAD“. V texte je tvar kdes’.",
    ],
    "bad": [
        ('Cesta trvá 1.5 h.', [('warning', '20')]),
        ("Minister vraj dostal správu.", [("warning", "4")]),
        ("Firma sa neskôr pochválila, že plán je hotový.", [("warning", "6")]),
        ("Riaditeľ tvrdil to isté. Ministerstvo priznalo, že urobilo chybu.", [("warning", "6")]),
        ("Keď otvorili most, prišli len 4 ľudia. Bol to škandál.", [("warning", "7")]),
        ("Obec následne vykonala kontrolu.", [("warning", "8")]),
        ("Žiadatelia sú povinní poslať formulár.", [("warning", "17")]),
        ("Doložte napr. výpis, t. j. kópiu, tzn. overenú, atď.", [("error", "16")]),
        ("Plán je hotový; úrad ho zverejní.", [("error", "16")]),
        ("Plán — ako uviedol úrad — platí.", [("error", "16")]),
        ("Program platil v rokoch 2020–2024.", [("warning", "16")]),
        ("Obec otvorila most 12. 3. 2024.", [("warning", "18")]),
        ("Obec otvorila most 12/03/2024.", [("warning", "18")]),
        ("Obec otvorila most 12. marca 2024.", [("warning", "18")]),
        ('Úrad uviedol stav "Prijatá".', [("warning", "20")]),
        ("Úrad uviedol stav „Prijatá”.", [("warning", "20")]),
        ("Úrad uviedol stav „ Prijatá “.", [("warning", "20")]),
        ("Vrece váži 1.9 kg.", [("error", "20")]),
        ("Index dosiahol 1.9.", [("warning", "20")]),
        ("Podiel bol 1,9%.", [("warning", "20")]),
        ("Podiel bol 1,9 %.", [("warning", "20")]),
        ("Úrad eviduje 5000 kusov.", [("warning", "20")]),
        ("Úrad eviduje 50.000 kusov.", [("warning", "20")]),
        ("Úrad eviduje 5 000 kusov.", [("warning", "20")]),
        ("Vrece obsahuje 5kg múky.", [("warning", "20")]),
        ("Vrece obsahuje 5 kg múky.", [("warning", "20")]),
        ("Lístok stojí 5 €.", [("warning", "20")]),
        ("Kde je most ? Pozor !", [("warning", "20")]),
        ("V texte je tvar kdes'.", [("warning", "20")]),
    ],
}
