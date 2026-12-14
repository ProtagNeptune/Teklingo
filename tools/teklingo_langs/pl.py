"""Prosta Polszczyzna (pl): Polish as written in Poland.

The word lists follow rules/PROSTA-POLSZCZYZNA.md. The sources are the
Ministry of Digital Affairs' plain-language page (gov.pl/web/cyfryzacja/prosty-jezyk),
the Polish part of the EU Interinstitutional Style Guide (10.1.5 quotes,
10.1.9 the % sign, 10.3.1 abbreviations, 10.5.4 "nie", 10.8.1 numbers and
ordinals, 10.8.5 dates), the Polish Language Council's spelling rules in force
from 2026-01-01 ("nie" with participles) and answers of the PWN language advice
service (aspect, numerals). See .handoff/pl.md.
"""

CODE = "pl"
RULES_FILENAME = "PROSTA-POLSZCZYZNA"

LEGAL_REVIEW = (
    ("oskarżony o", "oskarżona o", "skazany za", "skazana za"),
    "Sprawdź źródło, odpowiedź i etap postępowania.",
)

PAST = r"(?:ł|ła|ło|ły|li)"  # past-tense endings: przyjął is not covered, przyjmował is
INFINITIVE = r"(?:\w+ć|(?:po)?móc|biec|piec|strzec)"
MID_SENTENCE = r"(?<=[^\s.!?:]\s)"  # a capital letter that does not start a sentence

WORDS = [
    # Rule 4: hearsay. "miał" + infinitive is the reported "allegedly" form,
    # but it also means "was supposed to": a warning only.
    ("4", r"podobno|rzekom\w*|ponoć|jakoby|nieoficjaln\w*|mówi się, że"
          r"|(?:miał|miała|miało|miały|mieli)(?:by)?\s+(?:\w+\s+)?" + INFINITIVE,
     "sprawdź, czy to nie pogłoska: podaj źródło albo pomiń informację"),
    # Rule 6: verbs that judge. "stwierdził" (stated) is neutral and not matched.
    ("6", r"twierdz(?:i|ą|ić|ił|iła|iło|ili|iły|ąc|ący|ąca|ące)"
          r"|przyzna" + PAST + r"(?=\s+się|,?\s+że)|przyznaj(?:e|ą)(?=\s+się|,?\s+że)"
          r"|(?:po)?chwali" + PAST + r"\s+się|chwal(?:i|ą)\s+się"
          r"|poni(?:ósł|osła|osło|osły|eśli)\s+porażkę|zawi(?:ódł|odła|odło|odły|edli)"
          r"|nie zdoła" + PAST + r"|zrobi" + PAST + r"\s+woltę|zwrot\w*\s+o\s+180\s+stopni",
     "sprawdź, czy czasownik nie ocenia: „powiedział”, „nie osiągnął celu”, „zmienił stanowisko”"),
    # Rule 7: words that judge. "tylko", "jedynie" and "aż" only before a figure.
    ("7", r"kłamstw\w*|kłama" + PAST + r"|kłamc\w*|zdrad\w*|skandal\w*|afer\w*|katastrof\w*"
          r"|kompromitac\w*|haniebn\w*|porażk\w*|klęsk\w*|fiask\w*|tak zwan\w*|wreszcie|nareszcie"
          r"|zaledwie|(?:tylko|jedynie)(?=\s+(?:o\s+|do\s+|około\s+)?\d)|aż(?=\s+(?:o\s+)?\d)"
          r"|(?:po)?mimo|wbrew|masow\w*|ogromn\w*|gigantyczn\w*|drastyczn\w*|dramatyczn\w*"
          r"|spektakularn\w*|rekord\w*",
     "sprawdź, czy słowo nie ocenia: podaj liczbę albo fakt"),
    # Rule 8: formal words and filler. The first pairs come from the Ministry's page.
    ("8", r"dokona(?:ć|ł|ła|ło|li|ły|no|nie|nia|niu|niem)|dokonuj\w*|dokonywa\w*"
          r"|ule(?:c|gł|gła|gło|gły|gli|ga|gają)\s+pogorszeniu|w dniu dzisiejszym|w miesiącu\s+\w+"
          r"|dedykowan\w*|celem(?=\s+\w+(?:cia|nia)\b)|w celu|niniejsz\w*|powyższ\w*|przedmiotow\w*|komponent\w*"
          r"|w oparciu o|posiada(?:ć|ł|ła|ło|li|ły|ją|sz|my)?|posiadani\w*"
          r"|istotn\w*|znacząc\w*|kluczow\w*|kompleksow\w*|w przybliżeniu"
          r"|warto zauważyć|należy zauważyć|należy podkreślić",
     "użyj zwykłego słowa"),
    # Rule 15: imperfective past of verbs that usually report one dated event.
    ("15", r"(?:przyjmowa|uchwala|podpisywa|zatwierdza|ogłasza|publikowa|otwiera|wynosi|budowa)" + PAST,
     "sprawdź aspekt: zakończone zdarzenie z datą ma zwykle formę dokonaną (przyjął, wyniosła)"),
    # Rule 17: impersonal forms and the formal address.
    ("17", r"należy\s+(?:\w+\s+)?" + INFINITIVE + r"|uprasza się|prosi się|informuje się"
           r"|(?:jest|są)\s+zobowiązan\w+",
     "zwróć się do czytelnika bezpośrednio, na „ty”"),
    ("17", MID_SENTENCE + r"(?-i:Pan|Pana|Panu|Panem|Pani|Panią|Państwo|Państwa|Państwu|Państwem)",
     "zwróć się do czytelnika na „ty”, nie przez „Pan”, „Pani” lub „Państwo”"),
    ("17", MID_SENTENCE + r"(?-i:Ty|Twój|Twoja|Twoje|Twojego|Twojej|Twojemu|Twoim|Twoją|Twoi|Twoich|Twoimi"
                          r"|Ciebie|Cię|Ci|Tobie|Tobą)",
     "pisz „ty” i „twój” małą literą, jak strony usług na gov.pl"),
]

# Rule 16: always errors. Case-sensitive. Check ambiguous "br." in extra_checks.
ABBREVIATIONS = r"[nN]p\.|[tT]j\.|[tT]zn\.|[iI]td\.|[iI]tp\.|[mM]\.\s?in\.|[wW]w\.|[jJ]w\.|[tT]zw\."

MONTHS = "stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|września|października|listopada|grudnia"
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",  # 12.03.2024, 2.11.2011, 12/03/2024
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",  # 12 marca 2024
    r"\b\d{1,2}\s+(?-i:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\s+\d{4}\b",  # 12 III 2024
]

MESSAGES = (
    "średnik: napisz dwa zdania",
    "myślnik użyty jako znak interpunkcyjny: napisz dwa zdania",
    "skrót: napisz pełne wyrażenie, na przykład „na przykład” albo „to znaczy”",
    "dokładna data: użyj formatu RRRR-MM-DD",
)
RANGE_MESSAGE = "zakres: napisz „od 2020 do 2024 roku”"
ITALIC_NOTE = " (kursywa: pomiń, jeśli to tytuł)"
SENTENCE_MESSAGE = "liczba słów w zdaniu: {count}. Podziel je, chyba że wymaga tego precyzja"  # rule 13
SUMMARY_MESSAGE = "Błędy: {errors}. Ostrzeżenia: {warnings}. Liczba to nie werdykt."

TYPOGRAPHY = {
    "quotes": "„”",
    "quote_message": "użyj polskiego cudzysłowu „…”",
    "quote_space_message": "usuń spacje wewnątrz cudzysłowu",
    "decimal_message": "użyj przecinka dziesiętnego (1,9)",
    # Four digits: no space needed in Polish text (5000, EU guide 10.8.1). The
    # EU Publications Office spaces them in its own publications (5 000), so
    # both pass. From five digits: a no-break space (40 000), never a full stop.
    "group_message": "nie oddzielaj tysięcy kropką: napisz 5000 albo 40 000, z twardą spacją od pięciu cyfr."
                     " Jeśli to ułamek, użyj przecinka",
    "percent_message": "przed % wstaw twardą spację (1,9 %)",
    "spelling": [
        (r"\w+'\w+", "użyj apostrofu drukarskiego (’), na przykład „Kennedy’ego”"),
    ],
    "reference": r"rozdzia\w*|podrozdzia\w*|punkt\w*|pkt|ust\.|ustęp\w*|art\.|artykuł\w*|sekcj\w*"
                 r"|częś\w*|lekcj\w*|reguł\w*|zasad\w*|wersj\w*|załącznik\w*|tabel\w*|rysun\w*|rys\."
                 r"|paragraf\w*|§|poz\.",
    # Clock times: o godzinie 8.00, od godz. 9.30, od 8.00 do 16.00.
    "time_before": r"godzina|godzinie|godziny|godz\.",
    "time_from": r"od",
    "time_to": r"do",
    "list_join": r"i|oraz|lub|albo",  # a reference word covers a list: 2.1 i 2.2
    "quantity": r"zł|złot\w*|euro|eur|dolar\w*|mln|mld|tys|tysi\w*|milion\w*|miliard\w*|proc|procent\w*",
}

# A Polish quote opens with „ and closes with ”. A German “ also closes it, so
# that a wrong closing mark gets a warning and does not hide the next lines.
QUOTE_PAIRS = {"„": "”“"}


def extra_checks(line, prose, add):
    import re
    # "br." may also stand for "brat" in a name. Look for an adjacent time expression.
    months_locative = "styczniu|lutym|marcu|kwietniu|maju|czerwcu|lipcu|sierpniu|wrześniu|październiku|listopadzie|grudniu"
    for m in re.finditer(r"\b(?:" + MONTHS + "|" + months_locative + r"|kwartale|w)\s+br\.(?!\w)", prose, re.I):
        add("warning", "16", "zamiast „br.” podaj rok lub pełną datę", prose, m)
    # Rule 18: no "r." after a date written in figures (EU style guide 10.8.5).
    for m in re.finditer(r"\b\d{4}-\d{2}-\d{2}\s+r\.", prose):
        add("warning", "18", "po dacie RRRR-MM-DD nie pisz „r.”", prose, m)
    # RJP 4.9.2 allows separate "nie" in contrasts and after "wcale" or "bynajmniej".
    # Leave out -aną, which also matches verbs such as "dostaną" and "zostaną".
    participle = r"\bnie\s+\w+(?:(?:an|on|ęt|ut|yt|it|ąc)(?:y|a|e|ego|ej|emu|ych|ym|ymi)|(?:on|ęt|ut|yt|it|ąc)ą)\b"
    for m in re.finditer(participle, prose, re.I):
        intensified = re.search(r"\b(?:bynajmniej|wcale)\s+$", prose[:m.start()], re.I)
        contrast = re.match(r"[^.!?;,|]*,\s*(?:ale|lecz|tylko)\b", prose[m.end():], re.I)
        if not (intensified or contrast):
            add("warning", "20", "sprawdź pisownię „nie” z imiesłowem (na przykład „niezrealizowany”)", prose, m)
    # Rule 20: ordinals take a full stop, not an ending (lat 70., not 70-tych; EU 10.8.1).
    for m in re.finditer(r"(?<![\w.,])\d{1,4}-(?:tych|ych|ego|go|gi|ga|gie|ci|cia|cie|szy|sza|sze|ty|ta|te|ma|me|my|ym|ej|mu)(?!\w)", prose):
        add("warning", "20", "liczebnik porządkowy zapisz z kropką: „lata 70.”, „5. edycja”", prose, m)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Biblioteka jest czynna od 8.00 do 16.00. Zobacz punkty 2.1 i 2.2.',
        # Rules 14, 15, 17 and 18: active voice, perfective past, "ty", ISO date.
        "Sejm uchwalił ustawę 2024-03-12. Ustawa wyznacza cel 32" + NB + "%. Potrzebujesz bezpłatnego konta.",
        "Jeśli twój dowód traci ważność, złóż wniosek. Szkoła należy do gminy. Nie wolno parkować przed szkołą.",
        # Quotations: no word check inside quotes, nested quotes, full stop after the quote.
        "Minister powiedział: „Rzekomo to skandal; zbudowano tylko 3% mieszkań, np. w Łodzi”.",
        "Raport mówi: „Status »Spełniona« ma 5 obietnic, a status ‘W toku’ ma 2”.",
        "Komunikat podaje: „Plan jest gotowy.\nRada przyjęła go w maju”. Rada zbierze się 2025-06-02.",
        # Valid uncertainty that a source states.
        "Według raportu plan może kosztować więcej. Rząd mógłby przyjąć plan w 2027 roku.",
        "Minister stwierdził, że plan jest gotowy. Według urzędu ceny wzrosły o około 10" + NB + "%.",
        # Units next to words, money, numbers of four and five digits.
        "Odcinek ma 12,5 km. Worek waży 1,5 kg. Gmina wydała 40" + NB + "000 zł i 5000 zł.",
        "Budżet wynosi 2 mld zł. Bank podniósł stopę o 0,25 punktu procentowego.",
        # Years, ranges written out, section and table numbers.
        "W 2024 roku gmina zbudowała 2 szkoły. Od 2020 do 2024 roku liczba uczniów wzrosła.",
        "Zobacz punkt 6.5 i tabelę 1.2. Wersja 2.0 jest w rozdziale 4.3. Art. 5.1 też to mówi.",
        "Zebranie zaczyna się o godzinie 8.00 w środę. Punkt jest czynny od godz. 9.30.",
        # Polish letters, the typographic apostrophe, participles written with "nie".
        "Żółta łódź płynie. Gęś i jeż śpią w Łodzi. Źródło podaje nazwisko Kennedy’ego.",
        "Dwie obietnice są niezrealizowane. Urząd nie znalazł błędów. Nie ma żadnej zmiany.",
        "Wnioski nie zostaną rozpatrzone. Rolnicy nie dostaną dopłat. Jest to 5-procentowy wzrost.",
        "Wybraliśmy projekt nie narzucony, ale uzgodniony z mieszkańcami.",
        "Projekt bynajmniej nie odrzucony czekał na głosowanie.",
        "Spotkanie prowadził br. Paweł.",
        "Celem planu jest poprawa jakości wody.",
        # "aż do" (until) and "tylko" without a figure do not judge.
        "Plan obowiązuje aż do 2030 roku. Nie tylko gmina, ale też powiat dał pieniądze.",
        # A capital at the start of a sentence is not a form of address.
        "Państwa członkowskie przyjęły plan. Pan Tadeusz to tytuł książki.",
    ],
    # One check per text, so that each check is tested on its own.
    "bad": [
        ('Bilet kosztuje od 1.20 do 2.50 zł.', [('error', '20')]),
        ("Minister podobno otrzymał raport.", [("warning", "4")]),
        ("Prezes miał ukryć straty.", [("warning", "4")]),
        ("Posłowie mieli przyjąć ustawę w tajemnicy.", [("warning", "4")]),
        ("Mówi się, że prezes rzekomo ukrył straty.", [("warning", "4")]),
        ("Minister twierdzi, że plan jest gotowy.", [("warning", "6")]),
        ("Minister przyznał, że budżet był błędny.", [("warning", "6")]),
        ("Firma pochwaliła się zyskiem.", [("warning", "6")]),
        ("Rząd zrobił woltę.", [("warning", "6")]),
        ("To skandal i katastrofa.", [("warning", "7")]),
        ("Zbudowano tylko 3000 domów.", [("warning", "7")]),
        ("Mimo opóźnień rząd wreszcie przyjął plan.", [("warning", "7")]),
        ("W celu dokonania zmiany wypełnij formularz.", [("warning", "8")]),
        ("Niniejszy formularz jest dedykowany firmom.", [("warning", "8")]),
        ("Urząd zmienił przepisy celem skrócenia kolejek.", [("warning", "8")]),
        ("W 2024 roku rząd przyjmował plan.", [("warning", "15")]),
        ("W 2021 roku suma wynosiła 1500 zł.", [("warning", "15")]),
        ("Należy złożyć wniosek.", [("warning", "17")]),
        ("Wnioskodawca jest zobowiązany złożyć wniosek.", [("warning", "17")]),
        ("Prosimy, aby Pan złożył wniosek.", [("warning", "17")]),
        ("Sprawdź, czy Twój dowód jest ważny.", [("warning", "17")]),
        ("Gmina, np. Kraków, przyjęła plan.", [("error", "16")]),
        ("Plan obejmuje m.in. szkoły, drogi itd.", [("error", "16")]),
        ("Urząd dostał wniosek 12 marca br.", [("warning", "16")]),
        ("Urząd dostanie wniosek w maju br.", [("warning", "16")]),
        ("Plan jest gotowy; raport też.", [("error", "16")]),
        ("Plan — jak mówi raport — jest gotowy.", [("error", "16")]),
        ("Program obejmuje lata 2020–2024.", [("warning", "16")]),
        ("Rada zebrała się 12.03.2024 r.", [("warning", "18")]),
        ("Rada zebrała się 12-03-2024.", [("warning", "18")]),
        ("Rada zebrała się 12 marca 2024 r.", [("warning", "18")]),
        ("Rada zebrała się 12 III 2024 r.", [("warning", "18")]),
        ("Rada zebrała się 2024-03-12 r.", [("warning", "18")]),
        ('Minister powiedział "tak".', [("warning", "20")]),
        ("Rada odpowiedziała „nie“.", [("warning", "20")]),
        ("Rada odpowiedziała „ nie ”.", [("warning", "20")]),
        ("Stopa wynosi 1.9 %.", [("error", "20"), ("warning", "20")]),
        ("Wzrost wynosi 5%.", [("warning", "20")]),
        ("Worek waży 1.5kg.", [("error", "20")]),
        ("Gmina ma 40.000 mieszkańców.", [("warning", "20")]),
        ("Gmina ma 40 000 drzew.", [("warning", "20")]),
        ("Raport cytuje Kennedy'ego.", [("warning", "20")]),
        ("Obietnica jest nie zrealizowana.", [("warning", "20")]),
        ("W wykazie jest osoba nie pracująca w urzędzie.", [("warning", "20")]),
        ("W latach 70-tych zbudowano most.", [("warning", "20")]),
        ("To jest 2-gi raport.", [("warning", "20")]),
        ("Rada zajęła się nie przyjętą uchwałą.", [("warning", "20")]),
        # In italics (often a title), an error becomes a warning.
        ("Minister *wreszcie; podobno* przyjął plan.", [("warning", "16"), ("warning", "7"), ("warning", "4")]),
    ],
}
