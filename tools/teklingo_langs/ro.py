"""Română Clară (ro): standard written Romanian as used in Romania.

The word lists follow rules/ROMANA-CLARA.md. The European Commission's
Mic ghid de redactare clară guides the register. DOOM³, the EU style guide
and the SI Brochure guide spelling and typography. See .handoff/ro.md.
"""

import re


CODE = "ro"
RULES_FILENAME = "ROMANA-CLARA"

LEGAL_REVIEW = (
    ("acuzat de", "acuzată de", "condamnat pentru", "condamnată pentru"),
    "Verificați sursa, răspunsul și etapa procedurii.",
)

WORDS = [
    ("4", r"se (?:zvonește|spune) că|din câte se pare|potrivit unor surse neoficiale",
     "verificați informația și numiți sursa. Scoateți zvonul dacă nu aveți o sursă"),
    ("6", r"(?:a|au) pretins(?=\s+că|,)|(?:a|au) recunoscut|s-(?:a|au) lăudat|(?:a|au) eșuat"
          r"|(?:a|au) făcut cale întoarsă",
     "verificați dacă verbul adaugă o judecată. Puteți scrie „a spus” sau „nu a atins ținta”"),
    ("7", r"minciun\w*|scandal\w*|dezastr\w*|rușino(?:s|a[șs])\w*|așa-zi[șs]\w*"
          r"|în sfârșit|în ciuda|masiv\w*|dramatic\w*|record(?:uri\w*|ul\w*|e\w*)?"
          r"|(?:doar|numai)(?=\s+(?:(?:în jur de|circa|cam)\s+)?\d)",
     "verificați dacă textul adaugă o judecată. Dați cifra sau faptul și păstrați limitele din sursă"),
    ("8", r"utiliz(?:a|eaz[ăa]|at\w*|are\w*|ând)|demar(?:a|eaz[ăa]|at\w*|are\w*|ând)"
          r"|aproximativ|în vederea|a proceda la|se impune să precizăm|semnificativ\w*",
     "alegeți un cuvânt obișnuit dacă păstrează sensul"),
    # A few clear simple-past forms in event reports. The preference is stylistic.
    ("15", r"(?:semnă|isprăvi)\s+(?:contractul|acordul|lucrările|reparațiile)",
     "pentru un eveniment încheiat, folosiți de obicei perfectul compus („a semnat”)"),
    ("17", r"tu|dumneata|ți se cere|se solicită să|solicitan(?:ții|tele) au obligația",
     "adresați-vă direct, la persoana a doua plural („Trimiteți cererea”)"),
]

# Rule 16. The project writes these expressions out in its own prose.
ABBREVIATIONS = r"[dD]e\s+ex\.|[dD]\.\s?[eE]x\.|[iI]\.\s?[eE]\.|[eE]tc\."

MONTHS = "ianuarie|februarie|martie|aprilie|mai|iunie|iulie|august|septembrie|octombrie|noiembrie|decembrie"
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "înlocuiți punctul și virgula cu un punct sau arătați legătura printr-un cuvânt",
    "înlocuiți linia de pauză cu un punct sau arătați legătura printr-un cuvânt",
    "scrieți forma întreagă, cum ar fi „de exemplu” sau „adică”",
    "scrieți data completă în formatul AAAA-LL-ZZ",
)
RANGE_MESSAGE = "scrieți intervalul în cuvinte, de pildă „din 2020 până în 2024”"
ITALIC_NOTE = " (în cursive. Păstrați forma dacă este un titlu)"
SENTENCE_MESSAGE = "număr de cuvinte: {count}. Împărțiți propoziția, dacă exactitatea permite"  # rule 13
SUMMARY_MESSAGE = "Erori: {errors}. Avertismente: {warnings}. Un număr nu este un verdict."

# DOOM³ §1.2.3 prefers a full stop between groups of three digits, from four digits: 5.000.
GROUP_MESSAGE = ("grupați cifrele unei cantități cu punct, câte trei (5.000). "
                 "Lăsați unite cifrele anilor și ale numerelor de identificare")

TYPOGRAPHY = {
    "quotes": "„”",
    "quote_message": "folosiți ghilimelele românești „…” pentru citatul principal",
    "quote_space_message": "scoateți spațiile din interiorul ghilimelelor",
    "decimal_message": "folosiți virgula la zecimale (1,9)",
    "group_message": GROUP_MESSAGE,
    "group_min_digits": 4,
    "group_separator": ".",
    "year_before": r"în|din|până în|după|an|anul|anului|pentru anul",
    "percent_message": "puneți înainte de % un spațiu care împiedică trecerea la alt rând (1,9 %)",
    # Clock times: ora 14.30, între orele 9.00 și 17.00, de la 9.00 la 17.00.
    "time_before": r"or(?:a|ele)",
    "time_from": r"între|de\s+la",
    "time_to": r"și|la|până\s+la",
    "reference": r"art\.|articol\w*|alineat\w*|alin\.|capitol\w*|cod\w*|dosar\w*|figur\w*|lecți\w*|poștal"
                 r"|număr\w*|nr\.|pag\.|pagin\w*|paragraf\w*|punct\w*|regul\w*|secți\w*"
                 r"|subsecți\w*|tabel\w*|versiun\w*|§",
    "list_join": r"și|sau",  # a reference word covers a list: 2.1 și 2.2
    "quantity": r"lei|RON|euro|milio(?:n|an)\w*|miliard\w*|mi[ei]|procente?"
                r"|de\s+(?:lei|euro|mii|milioane|miliarde)",
    "spelling": [
        (r"\w+'\w+|\w+'(?=\s|[,.;!?]|$)|'(?=\d{2}\b)\d{2}", "folosiți apostroful tipografic (’) când este nevoie"),
        (r"(?:s|v|m|l|n)[’']a", "verificați dacă forma cere cratimă, ca în „s-a” sau „v-a”"),
    ],
}

QUOTE_PAIRS = {"„": "”“"}

CEDILLA = re.compile(r"\w*(?:[ŞşŢţ]|[SsTt]\u0327)\w*")
ATTACHED_UNIT = re.compile(r"(?<![\w/])\d+(?:,\d+)?(?:km|cm|mm|m|kg|mg|g|ha|l|°C)(?!\w)")
# Thousands grouped with a space of any kind: the Academy norm uses a full stop.
SPACE_GROUP = re.compile(r"(?<![\w.,/-])\d{1,3}(?:[ \u00a0\u2009\u202f]\d{3})+(?!\w|[./-]\d)")
PUNCT_SPACE = re.compile(r"(?<=\w)[ \t\u00a0\u202f]+[?!]")


def extra_checks(line, prose, add):
    for match in CEDILLA.finditer(prose):
        add("warning", "20", "în textul românesc, scrieți ș și ț cu virgulă dedesubt (și Ș, Ț)", prose, match)
    for match in ATTACHED_UNIT.finditer(prose):
        add("warning", "20", "dacă este o unitate de măsură, puneți un spațiu înaintea ei (1,9 km)", prose, match)
    for match in SPACE_GROUP.finditer(prose):
        add("warning", "20", GROUP_MESSAGE, prose, match)
    for match in PUNCT_SPACE.finditer(prose):
        add("warning", "20", "scoateți spațiul dinaintea semnului întrebării sau al exclamării", prose, match)


SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Ghișeul este deschis între orele 9.00 și 17.00.',
        "Consiliul a aprobat bugetul la 2024-03-12. Bugetul prevede o creștere de 1,9 %. Trimiteți cererea.",
        "Când ați trimis cererea? Păstrați copia!",
        "Potrivit raportului, planul ar putea costa mai mult. Dacă plouă, lucrările ar putea întârzia.",
        "Potrivit notei, sala era închisă în 2024. Primăria a deschis sala în 2025.",
        "Aveți nevoie de un cont. Ați primit formularul pe adresa dumneavoastră?",
        "Regula se aplică numai cererilor semnate.",
        "Masa este de 3,5 kg. Traseul are 1,9 km. Suma a ajuns la 40.000 de lei și apoi la 1.205.200 de lei.",
        "Potrivit notei, școala a primit 5.000 de lei în 2024. Din 2020 până în 2024, școala a avut codul 5000.",
        "Secțiunea 4.3 explică metoda. Tabelul 1.2 dă cifrele. A se vedea articolul 2.10 și dosarul 12000.",
        "Școala s-a deschis. Cererea v-a fost trimisă. În câmp sunt păsări și țestoase.",
        "S\u0326coala a primit informat\u0326ii.",
        "Numele tipărit era O’Dorin. Nota folosește forma ’89 pentru anul 1989.",
        "Ministra a spus „În sfârșit; s-a terminat, de ex. în ultimul sat”.",
        "Ministra a spus „Ni s-a vorbit despre «scandal», dar ar fi doar 3%”.",
        "Ședința începe la ora 14.30. Codul poștal 400001 este al primăriei.",
        "Instanța a judecat cererea, iar firma a pretins despăgubiri.",
        "Raportul spune „Se zvonește că primăria a eșuat.\nA demarat planul, în sfârșit”. Consiliul a citit raportul.",
    ],
    "bad": [
        ("Se zvonește că primarul a plecat.", [("warning", "4")]),
        ("Ministrul a pretins că planul este gata.", [("warning", "6")]),
        ("Compania s-a lăudat cu rezultatul.", [("warning", "6")]),
        ("Ministra a recunoscut eroarea.", [("warning", "6")]),
        ("A fost un dezastru.", [("warning", "7")]),
        ("Au venit doar 8 persoane.", [("warning", "7")]),
        ("Primăria a demarat programul.", [("warning", "8")]),
        ("Primarul semnă contractul în 2024.", [("warning", "15")]),
        ("Tu trebuie să trimiți formularul.", [("warning", "17")]),
        ("Se solicită să trimiteți formularul.", [("warning", "17")]),
        ("Planul este gata; școala se deschide.", [("error", "16")]),
        ("Planul — potrivit raportului — este gata.", [("error", "16")]),
        ("Planul privește de ex. școlile.", [("error", "16")]),
        ("Planul privește d.ex. școlile.", [("error", "16")]),
        ("Planul privește i.e. școlile.", [("error", "16")]),
        ("Planul privește școlile etc.", [("error", "16")]),
        ("Planul acoperă anii 2020–2024.", [("warning", "16")]),
        ("Au publicat raportul la 12.03.2024.", [("warning", "18")]),
        ("Au publicat raportul la 12/03/2024.", [("warning", "18")]),
        ("Au publicat raportul la 12-03-2024.", [("warning", "18")]),
        ("Au publicat raportul la 12 martie 2024.", [("warning", "18")]),
        ('Ministra a spus "da".', [("warning", "20")]),
        ("Ministra a spus „ da ”.", [("warning", "20")]),
        ("Ministra a spus „da“. A fost un scandal.", [("warning", "20"), ("warning", "7")]),
        ("Costul este de 1.9 milioane de lei.", [("error", "20")]),
        ("Traseul are 1.9km.", [("error", "20"), ("warning", "20")]),
        ("Nota spune că valoarea este 1.9.", [("warning", "20")]),
        ("Costul a ajuns la 5000 de lei.", [("warning", "20")]),
        ("Costul a ajuns la 5 000 de lei.", [("warning", "20")]),
        ("Costul a ajuns la 40\u00a0000 de lei.", [("warning", "20")]),
        ("Costul a ajuns la 40000 de lei.", [("warning", "20")]),
        ("Rata este de 1,9%.", [("warning", "20")]),
        ("Rata este de 1,9 %.", [("warning", "20")]),
        ("Coletul are 3,5kg.", [("warning", "20")]),
        ("Când ați trimis cererea ?", [("warning", "20")]),
        ("Şcoala a primit informaţii.", [("warning", "20")]),
        ("S\u0327coala a primit informat\u0327ii.", [("warning", "20")]),
        ("Nota consemnează forma O'Dorin.", [("warning", "20")]),
        ("Cererea s’a depus ieri.", [("warning", "20")]),
        ("Comisia a scris „din câte se pare”. Compania a pretins că planul merge.", [("warning", "6")]),
        (" ".join(["cuvânt"] * 26) + ".", [("warning", "13")]),
    ],
}
