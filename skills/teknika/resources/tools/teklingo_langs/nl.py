"""Helder Nederlands (Dutch as written in the Netherlands) for the Teklingo linter.

The word lists follow rules/HELDER-NEDERLANDS.md. The formal words come from
Onze Taal's list "Alternatieven voor ouderwetse en formele woorden". The
advice on sentences, abbreviations and tangconstructies comes from the
government's Toolkit Taal (Direct Duidelijk). The spelling and typography
follow Taaladvies.net (see SOURCES.md). Every word check is a warning: a
person decides.

Helder Nederlands groups thousands with a full stop (40.000), from five
digits, as the Toolkit Taal does. "group_separator" tells the shared linter
that a dotted group is right. This module checks spaced groups (40 000) and
four-digit numbers with a full stop (5.000).

Dutch writes times with a full stop (14.00 uur). "time_after" tells the
shared decimal check to accept this form, and "number_exempt" keeps phone
numbers (06 12345678) out of the shared number checks.

MIT licence, like the rest of Teklingo.
"""
import re

CODE = "nl"
RULES_FILENAME = "HELDER-NEDERLANDS"

LEGAL_REVIEW = (
    ("beschuldigd van", "veroordeeld voor", "schuldig aan"),
    "Controleer de bron, de reactie en de stand van de zaak.",
)

MONTHS = "januari|februari|maart|april|mei|juni|juli|augustus|september|oktober|november|december"

WORDS = [
    ("4", r"naar verluidt|naar men zegt|volgens geruchten|het gerucht gaat|er wordt gezegd dat",
     "controleer of dit een gerucht is: noem de bron, of laat het weg"),
    ("6", r"beweer(?:t|de|den|d)?|beweren|beweringen?|toegegeven|toegeven|(?:gaf|gaven|geeft|geven)\s+(?:\w+\s+){0,3}?toe"
          r"|opgeschept|opscheppen|(?:schepte|schepten)\s+(?:\w+\s+){0,3}?op"
          r"|faal(?:t|de|den)?|falen|gefaald|draai\s+van\s+180\s+graden|ommezwaai",
     "controleer of het werkwoord oordeelt: schrijf “zeggen”, “heeft het doel niet gehaald” of “is van standpunt veranderd”"),
    ("7", r"leugens?|gelogen|loog|logen|verraad|verraden|schandaal|schandalen|schandalig\w*|schandelijk\w*"
          r"|ramp(?:en)?|rampzalig\w*|zogenaamde?|eindelijk|massa(?:al|le)|dramatisch(?:e)?"
          r"|record(?:aantal|bedrag|groei|hoogte|omzet|tijd|verlies|winst)?"
          r"|slechts|maar(?=\s+(?:ongeveer\s+)?\d)|ondanks|schokkend(?:e)?",
     "controleer of het woord oordeelt: geef het cijfer of het feit"),
    ("8", r"aanwend\w*|aangewend|aangaande|aanstonds|aanvang(?:en)?|alvorens|alwaar|alsmede|behoudens|bewerkstellig\w*"
          r"|bovengenoemde?|circa|derhalve|dien(?:t|en|de|den)\s+te|doch|hetgeen|indien|inzake|middels|omtrent|reeds"
          r"|teneinde|ten behoeve van|thans|tevens|voorts|onderhavige?|ingevolge|krachtens|zulks|nimmer|wederom"
          r"|geenszins|voornoemde?|retourneren|significant\w*|cruciale?|essentiële?|essentieel"
          r"|het is belangrijk om op te merken dat",
     "gebruik een gewoon woord"),
    ("17", r"men|gelieve|dient\s+u|verzoeken?\s+(?:wij|we)\s+u|je|jij|jou|jouw",
     "spreek de lezer aan met “u”"),
]

# Rule 16. The Toolkit Taal advises using few abbreviations. Use warnings
# for these standard forms, with the same case and boundaries as the core.
ABBREVIATIONS = None
STYLE_ABBREVIATIONS = re.compile(
    r"(?<!\w)(?:[bB]ijv\.|[dD]\.\s?w\.\s?z\.|[oO]\.\s?a\.|[eE]nz\.|[eE]tc\.|[eE]\.\s?d\.|[iI]\.\s?p\.\s?v\."
    r"|[mM]\.\s?b\.\s?t\.|[dD]\.\s?m\.\s?v\.|[tT]\.\s?a\.\s?v\.|[iI]\.\s?v\.\s?m\.|[zZ]\.\s?s\.\s?m\."
    r"|[nN]\.\s?a\.\s?v\.|[tT]\.\s?o\.\s?v\.|[tT]\.\s?b\.\s?v\.|[eE]vt\.|[cC]a\.|[rR]esp\.|[jJ]l\.|[cC]\.\s?q\.)(?!\w)"
)

DATES = [
    r"\b\d{1,2}([-/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "puntkomma: schrijf twee zinnen",
    "gedachtestreepje als leesteken: schrijf twee zinnen",
    "afkorting: schrijf de woorden voluit, zoals “bijvoorbeeld” of “dat wil zeggen”",
    "exacte datum: gebruik JJJJ-MM-DD",
)
RANGE_MESSAGE = "periode: schrijf “van 2020 tot en met 2024”"
ITALIC_NOTE = " (cursief: negeer dit als het een titel is)"
SENTENCE_MESSAGE = "{count} woorden: splits de zin, tenzij de nauwkeurigheid dat niet toelaat"  # rule 13
SUMMARY_MESSAGE = "Fouten: {errors}. Waarschuwingen: {warnings}. Een telling is geen oordeel."

GROUP_MESSAGE = "controleer het getal: groepeer vanaf vijf cijfers met een punt (40.000), en schrijf decimalen met een komma (1,9)"
FOUR_MESSAGE = "schrijf een getal van vier cijfers zonder punt (5000)"

REFERENCE = (r"artikel(?:en)?|hoofdstuk(?:ken)?|paragraaf|paragrafen|lid|leden|punt(?:en)?|regel(?:s)?|les(?:sen)?"
             r"|versie(?:s)?|bijlage(?:n)?|tabel(?:len)?|figuur|figuren|sectie(?:s)?|onderdeel|onderdelen"
             r"|pagina(?:’s)?|nummer(?:s)?|nr\.|§")

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "gebruik dubbele aanhalingstekens “…”",
    "quote_space_message": "haal de spatie binnen de aanhalingstekens weg",
    "decimal_message": "schrijf decimalen met een komma (1,9)",
    "group_message": GROUP_MESSAGE,
    "group_separator": ".",
    "percent_message": "zet een harde spatie voor %: 32 %",
    "spelling": [
        (r"\w+'\w*|(?<!\w)'[knst]\b", "gebruik de typografische apostrof (’)"),
        (r"autos|fotos|radios|videos|euros|kilos|menus|paraplus|alibis|babys|hobbys|cafes",
         "een woord op een lange klinker krijgt een apostrof in het meervoud: foto’s, auto’s, baby’s"),
    ],
    "reference": REFERENCE,
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_after": r"uur",  # 14.00 uur and "van 9.30 tot 11.00 uur" are times
    "time_from": r"van|tussen",
    "time_to": r"tot|en",
    # Phone numbers are not quantities: 06 12345678, 020 1234567, 0251 123456, 070 321 45 67.
    "number_exempt": r"(?<!\w)(?:0\d[ \u00a0-]?\d{8}|0\d{2}[ \u00a0-]?\d{7}|0\d{3}[ \u00a0-]?\d{6}"
                     r"|\+31[ \u00a0]?\d{1,3}[ \u00a0-]?\d{6,8})(?!\w)",
    "list_join": r"en|of",  # a reference word covers a list: 2.1 en 2.2
    "quantity": r"euro|cent|dollar|miljoen|miljard|mln|mld|procent|kilometer|kilo|ton|liter",
}

# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"“": "”"}

REFERENCE_BEFORE = re.compile(r"(?<!\w)(?:" + REFERENCE + r")\s+$", re.I)
# Thousands grouped with a space of any kind: Helder Nederlands uses a full stop.
SPACE_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[    ]\d{3})+(?!\w|[./-]\d)")
# Dutch phone numbers may contain a group of three digits, such as 070 321 45 67.
PHONE = re.compile(r"(?<!\w)(?:0\d{2}|\+31[  ]\d{2})[  ]\d{3}(?:[  ]\d{2}){2}(?!\w)")
# A four-digit number grouped with a full stop: 5.000.
FOUR_DOTTED = re.compile(r"(?<![\w.,/-])\d\.\d{3}(?!\w|[./-]\d)")
EURO = re.compile(r"€[ \t ]*(?=[-−]?\d)")
# "Ijsland": the ij at the start of a capitalised word takes two capitals.
IJ = re.compile(r"(?<![\w’'-])Ij(?=[a-zà-ÿ])")
# "U" or "Uw" with a capital inside a sentence.
CAPITAL_U = re.compile(r"(?<=[a-zà-ÿ0-9,] )(?:U|Uw)(?![\w’'])")
# A tangconstructie: an auxiliary verb followed by a long insertion between commas.
TANG = re.compile(r"(?<!\w)(?:heeft|hebben|had|hadden|is|zijn|was|waren|wordt|worden|werd|werden|zal|zullen"
                  r"|kan|kunnen|moet|moeten|wil|willen)\s*,[^,.]{20,},", re.I)

# "Zou ... hebben" can express hearsay or a hypothetical consequence.
HEARSAY_CONDITIONAL = re.compile(r"\bzou(?:den)?\s+(?:\w+\s+){0,4}?(?:hebben|zijn)\b", re.I)
IF_CLAUSE = re.compile(r"(?:^|[.!?]\s+)\s*als\s+[^,;.!?]+,\s*$", re.I)


def extra_checks(line, prose, add):
    for m in HEARSAY_CONDITIONAL.finditer(prose):
        if not IF_CLAUSE.search(prose[:m.start()]):
            add("warning", "4", "controleer of dit een gerucht is: noem de bron, of laat het weg", prose, m)
    for m in STYLE_ABBREVIATIONS.finditer(prose):
        add("warning", "16", MESSAGES[2], prose, m)
    phones = list(PHONE.finditer(prose))
    for m in SPACE_GROUP.finditer(prose):
        if not any(phone.start() <= m.start() and m.end() <= phone.end() for phone in phones):
            add("warning", "20", GROUP_MESSAGE, prose, m)
    for m in FOUR_DOTTED.finditer(prose):
        if not REFERENCE_BEFORE.search(prose[:m.start()]):
            add("warning", "20", FOUR_MESSAGE, prose, m)
    for m in EURO.finditer(prose):
        add("warning", "20", "zet een harde spatie na €: € 430.000", prose, m)
    for m in IJ.finditer(prose):
        add("warning", "20", "schrijf de ij aan het begin van een naam met twee hoofdletters: IJsland", prose, m)
    for m in CAPITAL_U.finditer(prose):
        add("warning", "17", "schrijf “u” en “uw” met een kleine letter, behalve aan het begin van een zin", prose, m)
    for m in TANG.finditer(prose):
        add("warning", "19", "controleer of dit een tangconstructie is: zet de delen van het werkwoord bij elkaar", prose, m)


NBSP = " "

SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Het loket is open van 9.30 tot 11.00 uur. Bel 06 12345678, 020 1234567 of 0251 123456.',
        "Het loket gaat om 14.00 uur open.",
        "Het kost €" + NBSP + "40.000. In 2024 kwamen 1200 mensen. Het rapport noemt 100.000 woningen.",
        "De huur is €" + NBSP + "4500,50 per maand.",
        "U kunt de bibliotheek bereiken op 070 321 45 67 of +31 70 321 45 67.",
        "Het parlement heeft de wet op 2024-03-12 aangenomen. De wet stelt een doel van 32" + NBSP + "%. U hebt een gratis account nodig.",
        # Section, table and version numbers are not decimals, and identifying numbers are not grouped.
        "Artikel 4.3 en tabel 1.2 noemen de bron. Het programma staat in versie 2.1. Zie artikel 12500 en les 7.",
        # Years and identifying numbers stay ungrouped. Units next to numbers.
        "Het plan geldt vanaf 2024. Het kantoor heeft postcode 5400. De uitgaven waren 1,9 miljoen euro en 3,5 km weg.",
        # An uncertainty that the source states stays.
        "Volgens het rapport kan het plan meer kosten. Volgens de minister zou de prijs kunnen stijgen.",
        "Als de stichting die factuur had betaald, zou ze geen geld meer hebben gehad.",
        # Dutch letters, the typographic apostrophe, the trema and the hyphen.
        "Het auto-ongeluk en de milieu-inspectie staan in het rapport. Het heeft de foto’s van IJsland beïnvloed.",
        "’s Ochtends is het kantoor open. Zo’n plan kost geld. De baby’s en de alibi’s zijn bekend.",
        "De technicus zet de recorder aan. De commissie bezoekt de cafés.",
        # Quotes are the words of others: no word check inside them.
        "De minister zei: “Wij hebben gefaald, en het was naar verluidt een schandaal.” Het rapport gebruikt het woord “je”.",
        "Het rapport zegt: “De gemeente heeft het geld middels subsidies aangewend\nen faalde met het plan.” De raad heeft het rapport gelezen.",
        # A short insertion after a verb is fine. "U" at the start of a sentence is fine.
        "De raad heeft het plan goedgekeurd. U kunt het plan lezen. Daarvoor overlegde de raad lang met de bewoners.",
    ],
    "bad": [
        ('De reis duurt 2.5 uur.', [('warning', '20')]),
        ("Het kost 40 000 euro.", [("warning", "20")]),  # a normal space
        ("Het kost 40" + NBSP + "000 euro.", [("warning", "20")]),
        ("Het kost 40000 euro.", [("warning", "20")]),
        ("De uitgaven waren 40 000,50 euro.", [("warning", "20")]),
        ("Er kwamen 5.000 mensen.", [("warning", "20")]),
        ("De huur is €" + NBSP + "4.500,50 per maand.", [("warning", "20")]),
        ("Het kost €430.000.", [("warning", "20")]),
        ("Het kost € 430.000.", [("warning", "20")]),
        ("De minister zou het rapport hebben ontvangen.", [("warning", "4")]),
        ("Naar verluidt is het plan klaar.", [("warning", "4")]),
        ("De minister gaf de fout toe en beweerde dat het plan werkte. De regering heeft gefaald.", [("warning", "6")]),
        ("Het was een schandaal. Er werden slechts 30 huizen gebouwd. De partij heeft het plan eindelijk aangenomen.", [("warning", "7")]),
        ("De gemeente zal de middelen aanwenden teneinde de school te bouwen. U dient te betalen.", [("warning", "8")]),
        ("Men moet het formulier sturen. Gelieve het formulier te sturen. Je kunt het formulier sturen.", [("warning", "17")]),
        ("Wij sturen U de brief. Wij vragen Uw adres.", [("warning", "17")]),
        ("De raad heeft, na een lang overleg met de bewoners van de wijk, het plan goedgekeurd.", [("warning", "19")]),
        ("De uitgaven waren 1.9 miljoen euro.", [("error", "20")]),
        ("Het aandeel is 1.9 in totaal.", [("warning", "20")]),
        ("Het aandeel is 12%.", [("warning", "20")]),
        ("Het aandeel is 12 %.", [("warning", "20")]),
        ("Zij zei \"ja\" tegen het plan. Hij schreef «nee» en „misschien”.", [("warning", "20")]),
        ("Hij zei: “ ja”.", [("warning", "20")]),
        ("De fotos en de autos staan klaar.", [("warning", "20")]),
        ("De foto's staan klaar.", [("warning", "20")]),
        ("'s Ochtends is het kantoor open.", [("warning", "20")]),
        ("Het rapport over Ijsland is klaar.", [("warning", "20")]),
        # After a closed quote, the writer's own words are checked again.
        ("Zij zei “ja”, maar het plan faalde.\nHij schreef “nee” en “misschien”, en het budget was een schandaal.", [("warning", "6"), ("warning", "7")]),
        ("Het plan geldt bijv. voor scholen, o.a. in de stad, d.w.z. in het centrum, enz.", [("warning", "16")]),
        ("Het plan kost ca. 5 miljoen euro i.p.v. 4 miljoen, m.b.t. de bouw etc.", [("warning", "16")]),
        ("Het plan is klaar; het geldt vanaf vandaag.", [("error", "16")]),
        ("Het plan – zegt de minister – is goed.", [("error", "16")]),
        ("Het plan gold 2020-2024.", [("warning", "16")]),
        ("De wet is op 12 maart 2024 ingegaan.", [("warning", "18")]),
        ("De wet is op 12-03-2024 ingegaan.", [("warning", "18")]),
        (" ".join(["woord"] * 30) + ".", [("warning", "13")]),
    ],
}
