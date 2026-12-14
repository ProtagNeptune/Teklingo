"""Teklingo checks for Klarspråk på bokmål."""

import re


CODE = "nb"
RULES_FILENAME = "KLARSPRAK-PA-BOKMAL"

LEGAL_REVIEW = (
    ("siktet for", "tiltalt for", "dømt for"),
    "Sjekk kilden, svaret og hvor langt saken har kommet.",
)

WORDS = [
    ("4", r"etter sigende|ifølge rykter|det sies at|skal ha (?:(?:blitt|vært) )?(?:skjult|mottatt|sendt|gjort|sagt|gitt|betalt)",
     "sjekk hvem som oppgir dette, og ta med kilden"),
    ("6", r"hevde(?:r|t)?|innrøm(?:me[rt]?|te)|skr(?:yte[rt]?|øt)",
     "vurder et nøytralt verb som «sa» eller «opplyste»"),
    ("7", r"skandale(?:n|r|ne)?|katastrofe(?:n|r|ne)?|endelig|rekord(?:en|er|ene)?|bare(?=\s+\d)",
     "sjekk om ordet vurderer en opplysning, og gi fakta eller tall"),
    ("8", r"iverksett(?:e[rs]?|else)?|i den hensikt å|det er verdt å merke seg at",
     "bruk vanlige ord eller stryk uttrykket hvis det ikke tilfører noe"),
    ("17", r"(?:til|for|hos)\s+(?-i:Dem|Deres)",
     "bruk «du» og tilhørende former når du skriver til én leser"),
]

ABBREVIATIONS = r"[fF]\.\s*[eE][kK][sS]\.|[dD][vV][sS]\.|[oO][sS][vV]\."
DATES = [
    r"\b\d{1,2}([./])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.\s+(?:januar|februar|mars|april|mai|juni|juli|august|september|oktober|november|desember)\s+\d{4}\b",
]

MESSAGES = (
    "bytt semikolon med punktum eller et ord som binder leddene sammen",
    "bruk punktum eller et bindeord i stedet for tankestrek som skilletegn",
    "skriv uttrykket fullt ut",
    "bruk ÅÅÅÅ-MM-DD for en hel dato",
)
RANGE_MESSAGE = "skriv tidsrommet fullt ut, for eksempel «fra 2020 til 2024»"
ITALIC_NOTE = " (i kursiv. Se bort fra meldingen hvis teksten er en tittel.)"
SENTENCE_MESSAGE = "{count} ord: del setningen, med mindre presisjonen krever den"  # rule 13
SUMMARY_MESSAGE = "Feil: {errors}. Advarsler: {warnings}. En opptelling er ingen dom."

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "bruk «…» rundt sitater på bokmål",
    "quote_space_message": "sett anførselstegnene tett på teksten",
    "decimal_message": "bruk desimalkomma hvis dette er et desimaltall",
    "group_message": "bruk fast mellomrom mellom siffergruppene hvis dette er en mengde",
    "group_min_digits": 5,
    "percent_message": "sett fast mellomrom før prosenttegnet",
    "reference": r"artikkel|avsnitt|del|figur|kapittel|kode|leksjon|nr\.|nummer|org\.nr\.|paragraf|postnr\.|postnummer|punkt|regel|saksnummer|seksjon|tabell|varenummer|vedlegg|versjon|§",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_before": r"kl\.|klokka|klokken",
    "time_from": r"fra",
    "time_to": r"til",
    "list_join": r"og|eller",  # a reference word covers a list: 2.1 og 2.2
    "quantity": r"kr|kroner?|(?:kilo)?watt(?:imer?)?|kWh|(?:kilo)?meter|liter|minutter?|timer?|dager?|tonn|million(?:er)?|milliard(?:er)?|prosent(?:poeng)?",
    "spelling": [
        (r"[^\W\d_]+[’']s", "sjekk genitiven. På bokmål står s vanligvis uten apostrof"),
    ],
}
QUOTE_PAIRS = {"«": "»", "“": "”"}

ATTACHED_UNIT = re.compile(
    r"(?<![\w.,/-])[-−]?\d+(?:,\d+)?(?:kg|km|cm|mm|mg|kWh|kr)(?![\w’'])"
)


def extra_checks(line, prose, add):
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "sett mellomrom mellom tallet og enheten", line, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Kontoret er åpent fra 08.30 til 15.00.',
        "Notatet sier «Laget hevdet at planen endelig var klar; osv.»",
        "Notatet sier «Laget har\ninnrømmet at dette er en skandale».",
        "Ifølge rapporten kan prisen stige med omtrent 3,2 % hvis strømmen blir dyrere.",
        "Laget gikk 2,7 km. Måleren viser 2,7 kilometer og 6 kWh.",
        "Ifølge loggen var det 7500 svar i 2025 og 7 500 i 2024.",
        "Ifølge tabell 3.4 mottok laget 12 500 kroner. Se § 4.2 og saksnummer 28400.",
        "Se regel 5.2, artikkel 8.1, vedlegg 2.1, org.nr. 987654321 og sak nr. 14500.",
        "Kontoret holder bare åpent fra klokka 08.30 til kl. 15.00 på lørdager.",
        "Alle skal ha tilgang til rent vann. Notatet sier: «Protokollen viser statusen ‘Klart’.»",
        "Lagets møte var på kafé. Jens’ notat lå på øverste hylle ved den åpne døra.",
        "Du kan sende svaret til dem. De åpnet møtet klokka 9.",
        "Kontoret sendte brevet 2025-11-06.",
    ],
    "bad": [
        ("Etter sigende kom rapporten i mai.", [("warning", "4")]),
        ("Det sies at regningen er betalt.", [("warning", "4")]),
        ("Lederen skal ha skjult en regning.", [("warning", "4")]),
        ("Ordføreren innrømmet en feil.", [("warning", "6")]),
        ("Det var en skandale. Bare 3 deltok.", [("warning", "7")]),
        ("Kontoret skal iverksette planen.", [("warning", "8")]),
        ("Vi kan bestille det for Dem.", [("warning", "17")]),
        ("Saken er åpen; fristen er ute.", [("error", "16")]),
        ("Brevet – som var kort – kom i går.", [("error", "16")]),
        ("Planen gjaldt 2020–2024.", [("warning", "16")]),
        ("Sjekk f.eks. døren.", [("error", "16")]),
        ("Dvs. at døren er åpen.", [("error", "16")]),
        ("Vi sjekket døren osv.", [("error", "16")]),
        ("Laget møttes 06.11.2025.", [("warning", "18")]),
        ("Laget møttes 6. november 2025.", [("warning", "18")]),
        ('Hun sa "Laget åpner".', [("warning", "20")]),
        ("Hun sa « Laget åpner ».", [("warning", "20")]),
        ("Måleren viser 2.7 kilometer.", [("error", "20")]),
        ("Tallet er 1.7.", [("warning", "20")]),
        ("Rapporten oppgir 12.500 kroner.", [("warning", "20")]),
        ("Rapporten oppgir 12500 kroner.", [("warning", "20")]),
        ("Rapporten oppgir 12 500 kroner.", [("warning", "20")]),
        ("Prisen steg med 6,4%.", [("warning", "20")]),
        ("Prisen steg med 6,4 %.", [("warning", "20")]),
        ("Laget gikk 2,7km.", [("warning", "20")]),
        ("Laget's møte var på kafé.", [("warning", "20")]),
    ],
}
