"""Teklingo checks for Klarspråk på nynorsk."""

import re


CODE = "nn"
RULES_FILENAME = "KLARSPRAK-PA-NYNORSK"

LEGAL_REVIEW = (
    ("sikta for", "tiltalt for", "dømd for"),
    "Sjekk kjelda, svaret og kor langt saka har kome.",
)

WORDS = [
    ("4", r"etter seiande|det blir sagt at|det vert sagt at|skal ha (?:(?:blitt|vorte) )?(?:halde att|gøymt|motteke|sendt|gjort|sagt|gjeve|gitt|betalt)",
     "sjekk kven som oppgir dette, og ta med kjelda"),
    ("6", r"hevd(?:e|ar|a)|vedg(?:å|år|jekk|ått)|skryt(?:e|a|er|te|t)",
     "vurder eit nøytralt verb som «sa» eller «opplyste»"),
    ("7", r"skandale(?:n|ar|ane)?|katastrofe(?:n|r|ar|ne|ane)?|omsider|rekord(?:en|ar|ane)?|berre(?=\s+\d)",
     "sjekk om ordet vurderer ei opplysning, og gi fakta eller tal"),
    ("8", r"gjennomfør(?:e|er|te|t) ei kartlegging av|med sikte på å|i den samanhengen kan det nemnast at",
     "bruk vanlege ord eller stryk uttrykket dersom det ikkje legg til noko"),
    ("17", r"(?:til|for|hjå|hos)\s+(?-i:Dykk|Dykkar)",
     "bruk «du» og formene som høyrer til når du skriv til éin lesar"),
]

ABBREVIATIONS = r"[tT]\.\s*[dD]\.|[dD][vV][sS]\.|[oO][sS][bB]\."
DATES = [
    r"\b\d{1,2}([./])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.\s+(?:januar|februar|mars|april|mai|juni|juli|august|september|oktober|november|desember)\s+\d{4}\b",
]

MESSAGES = (
    "byt semikolon med punktum eller eit bindeord",
    "bruk punktum eller eit bindeord i staden for tankestrek som skiljeteikn",
    "skriv uttrykket fullt ut",
    "bruk ÅÅÅÅ-MM-DD for ein heil dato",
)
RANGE_MESSAGE = "skriv tidsrommet fullt ut, til dømes «frå 2020 til 2024»"
ITALIC_NOTE = " (i kursiv. Sjå bort frå meldinga dersom teksten er ein tittel.)"
SENTENCE_MESSAGE = "{count} ord: del setninga, med mindre presisjonen krev ho"  # rule 13
SUMMARY_MESSAGE = "Feil: {errors}. Åtvaringar: {warnings}. Ei teljing er ingen dom."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "bruk «…» rundt sitat på nynorsk",
    "quote_space_message": "set hermeteikna tett på teksten",
    "decimal_message": "bruk desimalkomma dersom dette er eit desimaltal",
    "group_message": "bruk fast mellomrom mellom siffergruppene dersom dette er ei mengd",
    "group_min_digits": 5,
    "percent_message": "set fast mellomrom før prosentteiknet",
    "reference": r"artikkel|avsnitt|bolk|del|figur|kapittel|kode|leksjon|paragraf|punkt|regel|saksnummer|seksjon|tabell|varenummer|vedlegg|versjon|§",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"kl\.|klokka|klokken",
    "time_from": r"frå",
    "time_to": r"til",
    "list_join": r"og|eller",  # a reference word covers a list: 2.1 og 2.2
    "quantity": r"kr|kroner?|(?:kilo)?watt(?:ime|imar)?|kWh|(?:km|cm|mm|m)[²³]|(?:kvadrat)?(?:kilo)?meter|liter|minutt|tim(?:e|ar)|dag(?:ar)?|tonn|million(?:ar)?|milliard(?:ar)?|prosent(?:poeng)?",
    "spelling": [
        (r"[^\W\d_]+[’']s", "sjekk eigedomsforma. Prøv eit uttrykk med «til» dersom det høver"),
    ],
}
QUOTE_PAIRS = {"«": "»", "“": "”"}

ATTACHED_UNIT = re.compile(
    r"(?<![\w.,/-])[-−]?\d+(?:,\d+)?(?:kg|km[²³]?|cm[²³]?|mm[²³]?|mg|kWh|kr)(?![\w’'])"
)


def extra_checks(line, prose, add):
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "set mellomrom mellom talet og eininga", line, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Kontoret er ope frå kl. 08.30 til 15.00.',
        "Møteboka seier «Laget vedgjekk at saka omsider var løyst; osb.»",
        "Møteboka seier «Laget har\nvedgått at dette er ein skandale».",
        "Ifølgje varselet kan vatnet stige med om lag 4,8 % dersom demninga lek.",
        "Vegen er 3,6 km. Rapporten dekkjer 8 kvadratkilometer og nemner eit felt på 2 km².",
        "Ifølgje loggen var det 6300 svar i 2024 og 6 300 i 2025.",
        "Sjå avsnitt 3.2, tabell 2.7 og saksnummer 18200. Utskrifta oppgir 18 200 liter.",
        "Hans’ notat ligg på ein kafé ved den øvste brua måndag. Vi fann éin feil.",
        "Eg kan sende brevet til dykk, og de kan svare.",
        "Laget skreiv meldinga 2025-09-17. Rapportane er skrivne.",
        "Bussen går kl. 08.15. Sjå paragraf 3.2, artikkel 4.1 og vedlegg 2.1.",
    ],
    "bad": [
        ('Bussen kjem fram 09.05.', [('warning', '20')]),
        ("Etter seiande kom brevet i august.", [("warning", "4")]),
        ("Det vert sagt at brua er stengd.", [("warning", "4")]),
        ("Leiaren skal ha halde att ei melding.", [("warning", "4")]),
        ("Laget skal ha gitt ut tala.", [("warning", "4")]),
        ("Kasseraren vedgjekk ein feil.", [("warning", "6")]),
        ("Laget har skrytt av resultatet.", [("warning", "6")]),
        ("Turen kom omsider i gang. Berre 8 møtte.", [("warning", "7")]),
        ("Laget møttest med sikte på å finne feilen.", [("warning", "8")]),
        ("Eg kan gjere det for Dykk.", [("warning", "17")]),
        ("Saka er open; fristen er ute.", [("error", "16")]),
        ("Bua – som var gammal – vart måla.", [("error", "16")]),
        ("Laget heldt fram 2020–2024.", [("warning", "16")]),
        ("Sjekk t.d. grinda.", [("error", "16")]),
        ("Dvs. at ho er open.", [("error", "16")]),
        ("Vi sjekka grinda osb.", [("error", "16")]),
        ("Bua opna 17/09/2025.", [("warning", "18")]),
        ("Bua opna 17. september 2025.", [("warning", "18")]),
        ('Ho sa "Ferja kjem".', [("warning", "20")]),
        ("Ho sa « Ferja kjem ».", [("warning", "20")]),
        ("Talet er 3.6.", [("warning", "20")]),
        ("Målaren viser 3.6 kvadratmeter.", [("error", "20")]),
        ("Målaren viser 3.6 kvadratkilometer.", [("error", "20")]),
        ("Målaren viser 3.6 km².", [("error", "20")]),
        ("Målaren viser 18.200 liter.", [("warning", "20")]),
        ("Målaren viser 18200 liter.", [("warning", "20")]),
        ("Målaren viser 18 200 liter.", [("warning", "20")]),
        ("Prisen steig med 8,4%.", [("warning", "20")]),
        ("Prisen steig med 8,4 %.", [("warning", "20")]),
        ("Vegen er 3,6km.", [("warning", "20")]),
        ("Området er 3,6km².", [("warning", "20")]),
        ("Laget’s notat er skrive.", [("warning", "20")]),
    ],
}
