"""Dansk Klarsprog (Danish as written in Denmark) for the Teklingo linter.

The word lists follow rules/DANSK-KLARSPROG.md. The formal words come from
the word lists in Folketingets Ombudsmand's "Håndbog i klarsprog" (2008) and
Digitaliseringsstyrelsen's "Skrivevejledning for borger.dk og lifeindenmark.dk"
(version 5, 2026-08). The typography follows the same writing guide and Dansk
Sprognævn's short guides "Punktum", "Genitiv" and "Bindestreger" (see
SOURCES.md). Every word check is a warning: a person decides.

Danish official texts quote with ”…”, which opens and closes with one mark.
The shared linter masks such quotes when "quotes" has two equal marks.

One limit of the shared linter, described in .handoff/da.md: Danish groups
thousands with a full stop (40.000). The shared linter warns on every number
grouped that way. The warning asks the writer to check the number, so a
correct 40.000 also gives a warning.

MIT licence, like the rest of Teklingo.
"""
import re

CODE = "da"
RULES_FILENAME = "DANSK-KLARSPROG"

MONTHS = "januar|februar|marts|april|maj|juni|juli|august|september|oktober|november|december"

# A participle after "skal/skulle have" reports hearsay ("skal have modtaget").
# The words below follow "have" in ordinary sentences ("Du skal have et pas").
NOT_PARTICIPLE = r"et|en|det|den|noget|meget|mit|dit|sit|vores|jeres|deres|alt|ret|godt|nyt|fat|mere|flere|brug|lov|tid"

WORDS = [
    ("4", r"angiveligt|angivelig|efter sigende|efter forlydende|det forlyder|forlyder det|det rygtes|siges,?\s+at"
          r"|(?:skal|skulle)\s+(?:\w+\s+){0,2}?have\s+(?!(?:" + NOT_PARTICIPLE + r")(?!\w))\w{2,}(?:et|t)",
     "tjek, om det er et rygte: nævn kilden, eller lad det være ude"),
    ("6", r"påst(?:år|od|ået)|hævd(?:er|ede|et)|indrømme(?:r|de|t)?|erkend(?:er|te|t)|tilst(?:år|od|ået)"
          r"|pral(?:er|ede|et)|fejle(?:r|de|t)?|slog fejl|mislykke(?:s|des)|kovending(?:en|er|erne)?",
     "tjek, om verbet dømmer: skriv ”sagde”, ”nåede ikke målet” eller ”ændrede holdning”"),
    ("7", r"løgn(?:e|en|ene)?|løj|forræderi(?:et)?|svigt(?:e|er|ede|et)?|skandal\w*|katastrof\w*|skammelig(?:e|t)?"
          r"|såkaldt(?:e)?|endelig|omsider|kun(?=\s+(?:ca\.\s+|cirka\s+|omkring\s+)?\d)|blot(?=\s+\d)|trods"
          r"|massiv(?:e|t)?|dramatisk(?:e)?|rekord\w*|pinlig(?:e|t)?",
     "tjek, om ordet dømmer: giv tallet eller faktum"),
    ("8", r"anvend\w*|benyt\w*|foretag\w*|påbegynd\w*|fremsend\w*|endvidere|nærværende|angående|vedrørende|såfremt"
          r"|dersom|således|samtlige|ligeledes|hvorledes|forefindes|bemeldte|erlægge\w*|omhandle\w*|samt|yderligere"
          r"|i henhold til|med henblik på|primo|medio|ultimo|signifikant\w*|essentiel\w*|det skal bemærkes|det bør bemærkes",
     "brug et hverdagsord"),
    ("15", r"har\s+(?:\w+\s+){0,4}?(?:i\s+(?:19|20)\d\d|den\s+(?:19|20)\d\d-\d\d-\d\d)",
     "tjek tiden: brug datid om en afsluttet hændelse med et tidspunkt (vedtog i 2024)"),
    ("17", r"man|bedes", "tiltal læseren med ”du”"),
    ("19", r"\d+\s+(?:årige?|tallet|årsalderen)", "sæt bindestreg mellem tal og ord: 18-årig, 1900-tallet"),
    ("19", r"ialt|idag|igang|igår|iøvrigt|tilstede", "skriv i to ord: i alt, i dag, i gang, i går, i øvrigt, til stede"),
]

# Rule 16. Case-sensitive, so each first letter is given in both cases.
ABBREVIATIONS = (r"[fF]\.\s?eks\.|[fF]x|[bB]l\.\s?a\.|[dD]vs\.|[oO]sv\.|[jJ]f\.|[mM]\.\s?m\.|[mM]v\."
                 r"|[mM]\.\s?fl\.|[oO]\.\s?l\.|[eE]tc\.")

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\.\s*(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "semikolon: skriv to sætninger",
    "tankestreg brugt som tegnsætning: skriv to sætninger",
    "forkortelse: skriv udtrykket helt, for eksempel ”for eksempel” eller ”det vil sige”",
    "præcis dato: brug ÅÅÅÅ-MM-DD",
)
RANGE_MESSAGE = "interval: skriv ”fra 2020 til 2024”"
ITALIC_NOTE = " (i kursiv: se bort fra det, hvis det er en titel)"

GROUP_MESSAGE = "tjek tallet: skriv tusinder med punktum (40.000) og decimaler med komma (1,9)"

TYPOGRAPHY = {
    "quotes": "””",
    "quote_message": "brug danske anførselstegn: ”…”",
    "quote_space_message": "fjern mellemrummet inden for anførselstegnene",
    "decimal_message": "brug komma i decimaltal (1,9)",
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 4,
    # Not read by the shared linter yet: see .handoff/da.md.
    "group_separator": ".",
    "year_before": r"i|år|året|fra|til|siden|inden|før|efter|frem til",
    "percent_message": "tjek mellemrummet før %: skriv 32 % med et hårdt mellemrum",
    "spelling": [
        (r"\w+'\w*", "brug den typografiske apostrof (’)"),
    ],
    "reference": r"afsnit(?:tet)?|kapitel|kapitler|artikel|artikler|paragraf(?:fer)?|stk\.|punkt(?:er)?|regel|regler"
                 r"|lektion(?:en|er)?|version(?:en|er)?|bilag|tabel(?:len|ler)?|figur(?:en|er)?|side|kl\.|klokken|§",
    "quantity": r"kr|kroner|mio|mia|millioner|million|milliarder|milliard|euro|dollars?|procent|pct|tons?|meter|kilo",
}

# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"”": "”"}

# A genitive -s with an apostrophe on an ordinary word or name: "Danmark’s".
# Abbreviations in capitals take ’s (FN’s), so the check is case-sensitive.
GENITIVE = re.compile(r"(?<![\w’'-])[A-ZÆØÅ]?[a-zæøå]{3,}['’]s(?![\w’'])")
# Thousands grouped with a space of any kind: Danish uses a full stop.
SPACE_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+(?!\w|[./-]\d)")
# Formal address: De, Dem, Deres with a capital inside a sentence.
FORMAL = re.compile(r"(?<=[a-zæøå0-9,] )(?:De|Dem|Deres)(?![\w’'])")


def extra_checks(line, prose, add):
    for m in GENITIVE.finditer(prose):
        add("warning", "20", "tjek genitiven: almindelige ord og navne får s uden apostrof (Danmarks). Forkortelser får ’s (FN’s)", prose, m)
    for m in SPACE_GROUP.finditer(prose):
        add("warning", "20", GROUP_MESSAGE, prose, m)
    for m in FORMAL.finditer(prose):
        add("warning", "17", "tiltal læseren med ”du”, ikke ”De”", prose, m)


NBSP = " "

SELF_TESTS = {
    "good": [
        "Det koster 40.000 kr. I 2024 kom 1.200 personer.",
        "Folketinget vedtog loven den 2024-03-12. Loven fastsætter et mål på 32" + NBSP + "%. Du skal have en gratis konto.",
        # Section, table and version numbers, and times, are not decimals.
        "Afsnit 4.3 og tabel 1.2 nævner kilden. Kontoret åbner kl. 8.00. Programmet findes i version 2.1.",
        # Years and identifying numbers stay ungrouped. Units next to numbers.
        "Planen gælder fra 2024. Kontoret har postnummer 5400. Udgiften var 1,9 millioner kr. og 3,5 km vej.",
        # An uncertainty that the source states stays.
        "Ifølge rapporten kan planen blive dyrere. Ministeren sagde, at udgiften måske stiger.",
        # Danish letters, the typographic apostrophe and the genitive.
        "Jonas’ rapport og Max’ forslag ligger hos FN’s kontor. Danmarks regering og kommunens udvalg læste dem. Søen er åben.",
        # Compounds with a hyphen, and words in two parts.
        "EU-landene og 18-årige elever deltog i alt. Udvalget er til stede i dag.",
        # Perfect tense with "siden" or without a time is fine.
        "Loven har gældet siden 2019. Regeringen har vedtaget planen. Du skal have et nyt pas.",
        # Quotes are the words of others: no word check inside them.
        "Ministeren sagde: ”Vi fejlede, og det var angiveligt en skandale.” Rapporten bruger ordet ”man”.",
        "Rapporten siger: ”Kommunen har anvendt pengene\nog fejlede med planen.” Udvalget læste rapporten.",
        # "De" with a capital at the start of a sentence means "they".
        "De to lande underskrev traktaten den 2024-03-12. Deres ministre var til stede.",
    ],
    "bad": [
        ("Det koster 40 000 kr.", [("warning", "20")]),  # a normal space
        ("Det koster 40000 kr.", [("warning", "20")]),
        ("Ministeren skal have modtaget rapporten. Det siges, at planen er klar. Planen er angiveligt klar.", [("warning", "4")]),
        ("Ministeren indrømmede fejlen og påstod, at planen virkede. Regeringen fejlede.", [("warning", "6")]),
        ("Det var en skandale. Der blev kun bygget 30 huse. Partiet vedtog omsider planen.", [("warning", "7")]),
        ("Kommunen vil anvende midlerne vedrørende skolen, såfremt det er muligt.", [("warning", "8")]),
        ("Regeringen har vedtaget planen i 2024. Rådet har den 2024-03-12 godkendt budgettet.", [("warning", "15")]),
        ("Man skal sende skemaet. Ansøgere bedes udfylde skemaet. Vi beder Dem sende Deres skema.", [("warning", "17")]),
        ("Planen gælder 18 årige elever i 1900 tallet. Rapporten kom idag.", [("warning", "19")]),
        ("Udgiften var 1.9 mio. kr.", [("error", "20")]),
        ("Andelen er 1.9 i alt.", [("warning", "20")]),
        ("Andelen er 12%. Udgiften var 40000 kr. Prisen er 5000 kr. Der kom 40 000 gæster.", [("warning", "20")]),
        ("Hun sagde \"ja\" til planen. Han skrev «nej».", [("warning", "20")]),
        # After a closed quote, the writer's own words are checked again.
        ("Hun sagde ”ja”, men planen fejlede.\nHan skrev ”nej” og ”måske”, og budgettet var en skandale.", [("warning", "6"), ("warning", "7")]),
        ("Danmark's regering og kommune's budget. Kommunen's plan er klar.", [("warning", "20")]),
        ("Rapporten fra USA's kontor er klar.", [("warning", "20")]),
        ("Planen gælder f.eks. skoler, bl.a. i byen, dvs. i centrum, osv.", [("error", "16")]),
        ("Udvalget fx og jf. loven mv.", [("error", "16")]),
        ("Planen er klar; den gælder fra i dag. Planen – siger ministeren – er god.", [("error", "16")]),
        ("Planen gjaldt 2020-2024.", [("warning", "16")]),
        ("Loven trådte i kraft den 12. marts 2024 og den 12.03.2024 og 12/03/2024.", [("warning", "18")]),
        (" ".join(["ord"] * 30) + ".", [("warning", "13")]),
    ],
}
