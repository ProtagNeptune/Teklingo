"""Skaidra latviešu valoda (standard written Latvian in Latvia).

The checks follow rules/SKAIDRA-LATVIESU-VALODA.md, the State Chancellery's
letter-writing guidance and the State Language Centre's translation manual.
See .handoff/lv.md for references and limits.
"""

import re

CODE = "lv"
RULES_FILENAME = "SKAIDRA-LATVIESU-VALODA"

LEGAL_REVIEW = (
    ("apsūdzēts", "apsūdzēta", "notiesāts", "notiesāta"),
    "Pārbaudiet avotu, atbildi un procesa stadiju.",
)

WORDS = [
    ("4", r"kā\s+runā(?=\s*[,.])|runā,\s+ka|(?<!tā,\s)it\s+kā",
     "pārbaudiet, vai avots apstiprina apgalvojumu, un nosauciet avotu"),
    ("6", r"apgalvo(?:t|ja|ju|jis|jusi)?|atzinās|atzīstas|dižoj(?:ās|as|ies)|izgāz(?:ās|īsies)",
     "ja darbības vārds pauž vērtējumu, lietojiet neitrālu vārdu"),
    ("7", r"skandāl(?:s|a|u|ā|i|iem|us|os)|apkaunojoš\w*|beidzot|par\s+spīti|tikai(?=\s+\d)",
     "pārbaudiet, vai šis vārds pievieno vērtējumu"),
    ("8", r"ar\s+mērķi(?=\s+\w+(?:t|ties)\b)|gadījumā,\s+ja|veikt\s+(?:mērījumus|pārbaudi)|jāatzīmē,\s+ka",
     "apsveriet īsāku, ikdienā lietotu izteiksmi"),
    ("17", r"(?:pieteikuma|iesnieguma)\s+iesniedzējam\s+ir\s+pienākums",
     "ja norāde domāta lasītājam, uzrunājiet viņu tieši"),
]

ABBREVIATIONS = r"(?i:piem\.|t\.\s*i\.|u\.\s*c\.|u\.\s*tml\.|utt\.)"

MONTHS = (
    r"(?:janvār|februār|aprīl|septembr|oktobr|novembr|decembr)(?:is|[aīi])"
    r"|(?:mart|maij|jūnij|jūlij|august)[asāu]"
)
DATES = [
    r"\b\d{1,2}([./-])\d{1,2}\1\d{4}\b",
    rf"\b(?:\d{{4}}\.\s*gada\s+\d{{1,2}}\.\s*(?:{MONTHS})"
    rf"|\d{{1,2}}\.\s*(?:{MONTHS})\s+\d{{4}})\b",
]

MESSAGES = (
    "semikola vietā lieciet punktu vai lietojiet saikli",
    "domuzīmes vietā lieciet punktu vai lietojiet saikli",
    "rakstiet vārdus pilnā formā",
    "pilnu datumu rakstiet GGGG-MM-DD formātā",
)
RANGE_MESSAGE = "intervālu rakstiet ar “no” un “līdz”"
ITALIC_NOTE = " (slīprakstā, pārbaudiet, vai tas ir nosaukums)"
SENTENCE_MESSAGE = "vārdu skaits teikumā: {count}. Sadaliet teikumu, ja vien precizitāte neprasa citādi"  # rule 13
SUMMARY_MESSAGE = "Kļūdas: {errors}. Brīdinājumi: {warnings}. Skaits nav spriedums."

# VVC uses high opening quotes but also accepts a low opening mark.
QUOTE_PAIRS = {"“": "”", "„": "“”"}
REFERENCE_LABELS = (
    r"iedaļ\w*|sadaļ\w*|nodaļ\w*|apakšnodaļ\w*|punkts?|punkt[āiau]|"
    r"apakšpunkt\w*|tabul\w*|pielikum\w*|versij\w*|redakcij\w*"
)
TYPOGRAPHY = {
    # VVC, pp. 94–95, allows semicolons and a spaced en dash in some contexts.
    "semicolon_level": "warning",
    "en_dash_level": "warning",
    "quotes": "“”",
    "quote_message": "šajā izdevumā lietojiet pēdiņas “…”",
    "quote_space_message": "rakstiet pēdiņas bez iekšējām atstarpēm",
    "decimal_message": "ja tas ir decimālskaitlis, lietojiet komatu (1,9)",
    "group_message": "ja tas ir daudzums, grupējiet ciparus ar saistīto atstarpi (12\u00a0500)",
    "group_min_digits": 5,
    "percent_message": "pirms procentu zīmes lieciet saistīto atstarpi (1,9\u00a0%)",
    "reference": REFERENCE_LABELS + r"|kods?|kod[āau]|numur\w*|ID",
    # Clock times: pulksten 10.30, no plkst. 8.00 līdz 16.00, no 10.30 līdz 14.00.
    "time_before": r"pulksten|plkst\.",
    "time_from": r"no",
    "time_to": r"līdz",
    "not_decimal_after": rf"\.\s+(?:{REFERENCE_LABELS})",
    "list_join": r"un|vai",  # a reference word covers a list: 2.1 un 2.2
    "quantity": r"eiro|dolār\w*|miljon\w*|miljard\w*|metru\w*|procentpunkt\w*",
}

# Keep these warnings narrow. A number and letters can be a code, and a
# question mark can also mark uncertainty inside a figure or table.
UNIT_SPACE = re.compile(
    r"(?<![\w./-])\d+(?:,\d+)?[ \t\u2009]*(?:km|cm|mm|m|kg|mg|g|t|l|ha|°[CF]|€)(?![\w’'-])"
)
MARK_SPACE = re.compile(r"(?<=\w)[ \t\u00a0\u202f]+[?!](?=$|[\s”»])")
ORDINAL_ENDING = re.compile(
    r"(?<![\w./-])\d{1,4}-(?:tais|tā|tie|tās|tajā|tajos|tajās|tajam|tajai)(?!\w)", re.I
)


def extra_checks(line, prose, add):
    for match in UNIT_SPACE.finditer(prose):
        add("warning", "20", "ja tas ir mērs, pirms mērvienības lieciet saistīto atstarpi", prose, match)
    for match in MARK_SPACE.finditer(prose):
        add("warning", "20", "ja tā ir teikuma beigu zīme, noņemiet atstarpi pirms tās", prose, match)
    for match in ORDINAL_ENDING.finditer(prose):
        add("warning", "20", "ja tas ir kārtas skaitlis, pēc cipariem lieciet punktu (3. tabulā)", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Kase strādā no 10.30 līdz 14.00.',
        "Dome pieņēma plānu 2025-03-12. Plāns ir spēkā. Iesniedziet veidlapu.",
        "Dome ziņo, ka tilts var būt slēgts. Ja līmenis celsies, ceļu dienests var slēgt ielu.",
        "Lasiet teikumu tā, it kā tas būtu par jums.",
        "Pēc stacijas aplēsēm, ūdens līmenis var celties par aptuveni 10\u00a0cm.",
        "Dalībniece ieguva 1,5 punktus. Pēc pārskata datiem, citi ieguva 2 punktus.",
        "Dome ir saņēmusi atzinumu. Jums vajag kontu. Vai esat saņēmis atbildi?",
        "Ziņā rakstīts “Ministrs it kā apgalvoja, ka tas bija skandāls; piem., pērn”.",
        "Ziņā rakstīts “Tas it kā bija\nskandāls”. Dome izlasīja ziņu.",
        "Soma sver 2,4\u00a0kg. Cena ir 12\u00a0500 eiro. Budžets bija 4500 eiro.",
        "Ceļš ir 2,4\u00a0km garš. Kritums bija 1,9\u00a0%. Gaisa temperatūra ir −8\u00a0°C.",
        "Atzinumā 1,4 mārciņas pārrēķinātas gramos. Kods 75042 apzīmē plānu.",
        "Skola atvērta 2024.\u00a0gadā. No 2020 līdz 2024 bērnu skaits auga.",
        "Atveriet 1.2.\u00a0iedaļu un 3.\u00a0tabulu. Skaitlis ir 2.3.\u00a0tabulā.",
        "Skatiet iedaļu 4.3 un tabulu 2.1. Sapulce sāksies pulksten 10.30.",
        "Ābele, egle, ērglis, īve, ūdrs, ģimene, ķērpis, ļaudis un siļķe.",
        "Čūska slēpjas zem akmeņa. Šūnā redzama daļiņa. Žagata lido pār pļavu.",
        "Vārdā O’Rins ir apostrofs. Avotā ir oriģinālrakstība “D'Ābele”.",
        "Dome salīdzināja rezultātu ar mērķi. Kā runā Latgales iedzīvotāji, pētīja valodnieki.",
        "Ēdnīca strādā no pulksten 8.00 līdz 16.00. Kase strādā no plkst. 9.30 līdz 17.00.",
    ],
    "bad": [
        ('Ceļš ilgst 2.5 stundas.', [('warning', '20')]),
        ("Runā, ka plānu slēgs.", [("warning", "4")]),
        ("Dome it kā saņēma atzinumu.", [("warning", "4")]),
        ("Vadītāja, kā runā, slēpa zaudējumus.", [("warning", "4")]),
        ("Vadītājs atzinās, ka rēķinā bija kļūda.", [("warning", "6")]),
        ("Dome apgalvoja, ka darbi ir galā.", [("warning", "6")]),
        ("Tas ir apkaunojošs lēmums.", [("warning", "7")]),
        ("Dome iestādīja tikai 3 kokus.", [("warning", "7")]),
        ("Nodaļa plāno veikt mērījumus.", [("warning", "8")]),
        ("Pārvalde ar mērķi samazināt rindas pagarināja darba laiku.", [("warning", "8")]),
        ("Pieteikuma iesniedzējam ir pienākums norādīt adresi.", [("warning", "17")]),
        ("Ceļš ir vaļā; tilts ir slēgts.", [("warning", "16")]),
        ("Ceļš ir – pēc pārskata datiem – vaļā.", [("warning", "16")]),
        ("Nodarbības notika 2020–2024.", [("warning", "16")]),
        ("Izvēlieties, piem., zilu pildspalvu.", [("error", "16")]),
        ("Aile rāda datumu, t. i., dienu, kad plāns stājās spēkā.", [("error", "16")]),
        ("Iepirks galdus, solus u. c.", [("error", "16")]),
        ("Dome pasūtīja galdus, solus u. tml.", [("error", "16")]),
        ("Pārskatā minētas skolas, bibliotēkas utt.", [("error", "16")]),
        ("Dome pieņēma plānu 12.03.2025.", [("warning", "18")]),
        ("Dome pieņēma plānu 2025. gada 12. martā.", [("warning", "18")]),
        ("Dome pieņēma plānu 12. martā 2025.", [("warning", "18")]),
        ("Datums ir 2025. gada 12. marts.", [("warning", "18")]),
        ('Paziņojumā rakstīts "Ceļš ir vaļā".', [("warning", "20")]),
        ("Paziņojumā rakstīts „Ceļš ir vaļā”.", [("warning", "20")]),
        ("Paziņojumā rakstīts “ Ceļš ir vaļā ”.", [("warning", "20")]),
        ("Ceļš ir 2.4\u00a0km garš.", [("error", "20")]),
        ("Ceļš ir 12.500 m garš.", [("warning", "20")]),
        ("Pilsētā dzīvo 12500 cilvēku.", [("warning", "20")]),
        ("Pilsētā dzīvo 12 500 cilvēku.", [("warning", "20")]),
        ("Pieaugums bija 1,9%.", [("warning", "20")]),
        ("Soma sver 2,4kg.", [("warning", "20")]),
        ("Soma sver 2,4 kg.", [("warning", "20")]),
        ("Vai ceļš ir vaļā ?", [("warning", "20")]),
        ("Skaits ir dots 3-tajā tabulā.", [("warning", "20")]),
    ],
}
