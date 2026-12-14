"""Klar svenska (Swedish, as written in Sweden): the linter module.

The rules are in rules/KLAR-SVENSKA.md. The word lists and the typography
follow that file. It is based on Myndigheternas skrivregler (Språkrådet, 8th
edition, 2014) and on Isof's klarspråk advice.

Swedish quotation marks are ”…”: the same mark opens and closes the quote.
The shared linter masks them, so no check below applies inside a quote.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "sv"
RULES_FILENAME = "KLAR-SVENSKA"

LEGAL_REVIEW = (
    ("åtalad för", "åtalades för", "dömd för", "dömdes för"),
    "Kontrollera källan, svaret och hur långt ärendet har kommit.",
)

MONTHS = "januari|februari|mars|april|maj|juni|juli|augusti|september|oktober|november|december"

# A supine (fått, gjort, betalat, skrivit) after "ha" or "har", but not a
# word that often follows "ha" in another sense (ha ett pass, ha rätt).
NOT_SUPINE = r"(?!(?:ett|det|rätt|mycket|lite|litet|inget|något|allt|annat|samma|minst|högst|kvar)(?!\w))"
SUPINE = NOT_SUPINE + r"\w+(?:at|it|tt|[gkrfpsnld]t)(?!\w)"

# (rule, pattern, message). The shared linter checks whole words without regard to case.
SV_WORDS = [
    # "ska ha fått" reports hearsay. After du, ni, man, vi or jag it states a
    # requirement (Du ska ha bott i Sverige i fem år), which is not flagged.
    ("4", r"(?<!du\s)(?<!ni\s)(?<!man\s)(?<!vi\s)(?<!jag\s)sk(?:a|all)\s+(?!(?:du|ni|man|vi|jag)\s)(?:\w+\s+){0,3}?ha\s+" + SUPINE
          + r"|lär\s+ha\s+\w+|sägs|påstås|uppges|rapporteras"
          + r"|enligt\s+uppgift(?:er)?(?!\s+(?:från|i)(?!\w))|påstådd[a]?|förment(?:a|lig\w*)?",
     "kontrollera om uttrycket anger en obekräftad uppgift: ange i så fall vem som säger vad, eller stryk uppgiften"),
    ("6", r"påstod|påstår|påstått|hävdade|hävdar|hävdat|medgav|medger|medgett|medgivit|tillstod|tillstått"
          r"|erkände|erkänner|erkänt|skröt|skryter|skrutit|misslyckades|misslyckats|misslyckas|misslyckad\w*"
          r"|helomvändning\w*|kovändning\w*|u-sväng\w*",
     "kontrollera om verbet värderar: skriv ”sa”, ”nådde inte målet”, ”ändrade ståndpunkt”"),
    ("7", r"lögn\w*|ljög|ljugit|svek|svikit|förrådde|förräderi\w*|\w*skandal\w*|\w*katastrof\w*|fiasko\w*"
          r"|skamlig\w*|så\s+kallad[et]?|äntligen|(?:bara|endast|enbart|blott)(?=\s+(?:cirka\s+|drygt\s+|knappt\s+)?\d)"
          r"|trots|massiv[at]?|dramatisk[at]?|\w*rekord\w*|spektakulär[at]?|chockerande|pinsam\w*",
     "kontrollera om ordet värderar: ange siffran eller beskriv vad som hände"),
    ("8", r"erhåll\w*|erhöll|tillhandahåll\w*|tillhandahöll|nyttja\w*|approximativ\w*|ca|i\s+syfte\s+att"
          r"|angående|avseende|beträffande|rörande|vad\s+avser|såvitt\s+avser|i\s+enlighet\s+med"
          r"|tillser|tillse|iordningställ\w*|mottager|behöves|finnes|draga|taga|giva|bibehåll\w*|befrämja\w*|erfordr\w*"
          r"|icke|ej|blott|därvidlag|härutinnan|därur|varur|häri|ånyo|torde|emellertid|medelst|jämväl|härmed"
          r"|vara\s+i\s+behov\s+av|avlägga\s+besök|erlägga\s+betalning|framlägga\s+förslag|utföra\s+en\s+kontroll"
          r"|vara\s+föremål\s+för|vidta\s+en\s+ändring|genomföra\s+en\s+\w+ning|signifikant\w*|robust\w*|transparens"
          r"|det\s+är\s+värt\s+att\s+(?:notera|nämna)",
     "använd ett vardagligt ord"),
    ("17", r"vederbörande|undertecknad|den\s+sökande|sökanden",
     "tilltala läsaren med ”du”"),
]
# Rule 17, case-sensitive: the polite "Ni" with a capital inside a sentence.
POLITE = re.compile(r"(?<=[\w,] )(?:Ni|Er|Ert|Era|Eder|Edra)(?!\w)")
POLITE_MESSAGE = "skriv ”du” till en person och ”ni” med liten bokstav till flera"

# Rule 15: the perfect (har antagit) with a past year or date: use the
# preterite (antog). Not after words that make the year a limit (sedan 2020).
PERFECT = re.compile(r"(?<![\w-])har\s+(?:inte\s+|redan\s+|också\s+|nu\s+)?" + SUPINE
                     + r"((?:\s+[^\s.!?]+){0,6}?)\s+((?:19|20)\d{2})(?:-\d{2}-\d{2})?(?![\w-]|[.,]\d)", re.I)
NOT_BEFORE_YEAR = {"sedan", "från", "fr.o.m.", "till", "inför", "för", "före", "efter", "mellan", "och", "senast", "fram", "under"}
PERFECT_MESSAGE = "perfekt med en tidpunkt i det förflutna: skriv preteritum (”antog”, inte ”har antagit”)"

# Rule 20, warnings.
SPELLING = [
    (re.compile(r"(?<![\w'’-])[\wÅÄÖåäö]+['’]s(?![\w'’])"),
     "genitiv-s utan apostrof: ”Annas”, ”kommunens”, ”EU:s” (namn behåller sin stavning)"),
    (re.compile(r"(?<![\w'’:-])[A-ZÅÄÖ]{2,}s(?![\w'’])"),
     "genitiv av en förkortning: skriv kolon och s (”EU:s”), eller skriv förkortningen som ett ord (”Natos”)"),
    (re.compile(r"(?<![\w,.-])\d+(?:\s+)?(?:-\s+)?(?:talets?|årig[at]?|procentig[at]?|timmarsvecka\w*)(?!\w)", re.I),
     "skriv sammansättningen med bindestreck: ”1990-talet”, ”3-årig”, ”20-procentig”"),
    (re.compile(r"(?<![\w-])[A-ZÅÄÖ]{2,}\s+(?:stöd|stödet|medel|medlen|land|landet|länder|länderna|medborgare"
                r"|krav|kraven|regler|reglerna|avgift\w*|bidrag\w*|system\w*|projekt\w*)(?!\w)"),
     "skriv en sammansättning med en förkortning med bindestreck: ”EU-stöd”, ”EU-länderna”"),
]
QUOTE = re.compile(r"”[^”]*”")
QUOTE_SPACE_MESSAGE = "ta bort mellanrummen innanför citattecknen: ”…”"


WORDS = SV_WORDS

# The handbook permits semicolons and common abbreviations in Swedish.
# Klar svenska still asks the writer to split the sentence or expand the expression.
ABBREVIATIONS = None
STYLE_ABBREVIATIONS = re.compile(
    r"(?<!\w)(?:[tT]\.\s*ex\.|[bB]l\.\s*a\.|[dD]vs\.?|[dD]\.\s*v\.\s*s\.|[oO]sv\.?|[oO]\.\s*s\.\s*v\."
    r"|[mM]\.\s*m\.|[eE]tc\.?|[sS]\.\s*k\.|[mM]\.\s*fl\.|[mM]\.\s*a\.\s*o\.|[pP]\.\s*g\.\s*a\.|[pP]ga\.?|[jJ]fr\.?"
    r"|[eE]\.\s*d\.|[oO]\.\s*d\.)(?!\w)"
)
SEMICOLONS = re.compile(r";")
SEMICOLON_MESSAGE = "semikolon: skriv två meningar"
ABBREVIATION_MESSAGE = "förkortning: skriv ut orden, till exempel ”till exempel” eller ”det vill säga”"

# Rule 18: dates that are not ISO.
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}/\d{1,2}(?:\s+|-)\d{2,4}\b",
    r"\b\d{1,2}(?::[ae])?\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    None,
    "tankstreck som skiljetecken: skriv två meningar eller använd komma",
    ABBREVIATION_MESSAGE,
    "exakt datum: skriv ÅÅÅÅ-MM-DD",
)
RANGE_MESSAGE = "intervall: skriv ”från 2020 till 2024”"
ITALIC_NOTE = " (i kursiv stil: bortse från varningen om det är en titel)"
SENTENCE_MESSAGE = "{count} ord: dela meningen, om inte exaktheten kräver den"  # rule 13
SUMMARY_MESSAGE = "Fel: {errors}. Varningar: {warnings}. En räkning är ingen dom."

TYPOGRAPHY = {
    "quotes": "””",
    "quote_message": "använd svenska citattecken: ”…”",
    "quote_space_message": QUOTE_SPACE_MESSAGE,
    "decimal_message": "använd decimalkomma om det är ett tal: 1,9",
    "group_message": "dela upp tal med fem siffror eller fler i grupper om tre med ett fast mellanrum (40 000). Om det är ett decimaltal, använd komma",
    "group_min_digits": 5,
    "percent_message": "skriv ett fast mellanrum före %: 1,9 %",
    # A dotted number after these words is a reference.
    "reference": r"avsnitt(?:et)?|kapitel|kapitlet|paragraf(?:en)?|punkt(?:en)?|regel(?:n)?|regler(?:na)?|lektion(?:en)?"
                 r"|version(?:en)?|bilaga(?:n)?|tabell(?:en)?|figur(?:en)?|artikel|artikeln|§",
    # Clock times: klockan 10.30, Tåget avgår 9.40, mellan 8.00 och 16.00.
    "time_before": r"klockan|kl\.|avgår|anländer|mötet\s+(?:är|börjar|slutar)",
    "time_from": r"från|mellan",
    "time_to": r"till|och",
    # Myndigheternas skrivregler § 13.8.1 allows an en dash around a clause: a warning.
    "en_dash_level": "warning",
    "list_join": r"och|eller",  # a reference word covers a list: 2.1 och 2.2
    "quantity": r"kr|kronor|krona|miljon(?:er)?|miljard(?:er)?|euro|dollar|procent|procentenheter",
}


# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"”": "”"}


def extra_checks(line, prose, add):
    for m in SEMICOLONS.finditer(prose):
        add("warning", "16", SEMICOLON_MESSAGE, prose, m)
    for m in STYLE_ABBREVIATIONS.finditer(prose):
        add("warning", "16", ABBREVIATION_MESSAGE, prose, m)
    for m in POLITE.finditer(prose):
        add("warning", "17", POLITE_MESSAGE, prose, m)
    for m in PERFECT.finditer(prose):
        before = m.group(1).split()[-2:]
        if not NOT_BEFORE_YEAR.intersection(w.lower() for w in before):
            add("warning", "15", PERFECT_MESSAGE, prose, m)
    for rx, message in SPELLING:
        for m in rx.finditer(prose):
            add("warning", "20", message, prose, m)
    for m in QUOTE.finditer(line):
        inner = m.group()[1:-1]
        if inner[:1].isspace() or inner[-1:].isspace():
            add("warning", "20", QUOTE_SPACE_MESSAGE, line, m)


NB = " "
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Kontoret är öppet mellan 8.00 och 16.00. Avsnitt 2.1 och 2.2 anger källan.',
        "Hon sa ”det var\nen skandal” i går.",  # a quote that wraps
        "Han sa ”ja” och ”skandal”.",
        # Plain facts, ISO dates, a no-break space before % and in digit groups.
        "Parlamentet antog lagen 2024-03-12. Lagen anger ett mål på 32" + NB + "%. Du behöver ett kostnadsfritt konto.",
        "Enligt rapporten byggde regeringen 40" + NB + "000 bostäder. Målet var 100" + NB + "000 bostäder.",
        # A quote: no word check inside it.
        "Ministern sa: ”Vi misslyckades, och det var en skandal.”",
        "Rapporten kallar planen ”ett fiasko”. Partiet ska ha ett nytt program.",
        # Uncertainty that a source states.
        "Enligt kommunen kan kostnaden bli högre. Planen kan kosta mer.",
        # Units next to words, years, sections, tables and a time of day.
        "Vägen är 10" + NB + "km lång och kostar 1,9" + NB + "miljoner kronor. Det gäller år 2024.",
        "Avsnitt 4.3 och tabell 1.2 anger källan. Mötet börjar klockan 10.30.",
        "Mötet är 10.30 i Östra salen. Tåget avgår 9.40. Vi jämförde 3 årsperioder.",
        "Antalet har ökat sedan 2020. Regeringen har satt ett mål för år 2030.",
        "Kommunen har öppnat två broar hittills under 2026.",
        # Swedish letters, compounds with a hyphen, the genitive with a colon.
        "Förvaltningen ökade stödet till Älvsbyns skolor. EU:s regler gäller på 1990-talet och för 3-åriga barn.",
        "Du ska ha bott i Sverige i fem år. Ni som bor i huset får ett brev.",
        "Lars bok kom ut. Man kan ansöka i dag.",
    ],
    "bad": [
        ("Ministern ska ha fått rapporten. Det uppges att planen är klar.", [("warning", "4")]),
        ("Hyresgästen ska ha bott kvar. Ministern lär ha fått rapporten.", [("warning", "4")]),
        ("Ministern påstod att budgeten var fel och erkände misstaget.", [("warning", "6")]),
        ("Det var en skandal. Partiet publicerade äntligen programmet. Bara 3" + NB + "% klarade provet.", [("warning", "7")]),
        ("Den sökande ska erhålla beslutet. Vi skickar det i syfte att informera.", [("warning", "8"), ("warning", "17")]),
        ("Vi skickar beslutet till Er i dag.", [("warning", "17")]),
        ("Regeringen har antagit planen 2024.", [("warning", "15")]),
        ("Planen gäller; flera skolor har redan fått stöd.", [("warning", "16")]),
        ("Planen gäller t.ex. skolor.", [("warning", "16")]),
        ("Planen gäller – enligt ministern – för alla.", [("warning", "16")]),
        ("Planen gäller — enligt ministern — för alla.", [("error", "16")]),
        ("Planen gällde 2020–2024.", [("warning", "16")]),
        ("Lagen antogs den 12 mars 2024 och gäller från 1/7 2024.", [("warning", "18")]),
        ("Kostnaden var 1.9 miljoner kronor.", [("error", "20")]),
        ("Påsen väger 1.5kg.", [("error", "20")]),
        ("Andelen var 25%.", [("warning", "20")]),
        ("Det gäller 40000 hushåll.", [("warning", "20")]),
        ("Det gäller 40 000 personer.", [("warning", "20")]),
        ('Ministern sa "ja".', [("warning", "20")]),
        ("Han sa ” kanske ”.", [("warning", "20")]),
        ("Anna's ansökan kom i dag.", [("warning", "20")]),
        ("EUs regler gäller.", [("warning", "20")]),
        ("Kommunen fick EU stöd.", [("warning", "20")]),
        ("Det hände på 1990 talet.", [("warning", "20")]),
        ("De tog emot 3 åriga barn.", [("warning", "20")]),
    ],
}
