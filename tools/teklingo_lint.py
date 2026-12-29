#!/usr/bin/env python3
"""Teklingo linter: check a text against the rules that a program can check.

The six original editions are built in. Other editions load their rules
from tools/teklingo_langs/. Use --help for the available language codes.

- An error breaks a rule for certain: a semicolon, a contraction, a missing
  non-breaking space in French.
- A warning is a word or a pattern that often breaks a rule ("reportedly",
  "only", a long sentence). A person or an agent decides.

A count is not a verdict. No tool can say that a text is plain, fair or true.
The other rules (1, 2, 3, 5, 9, 10, 11, 12 and 14, and some of the rules for
one language) need a person or an agent.

Usage:
    python3 tools/teklingo_lint.py [--lang CODE] [--legal] [--errors-only] FILE...
    python3 tools/teklingo_lint.py --self-test

Without --lang, the linter uses a language suffix such as .fr.md, a rules
filename or the nearest language folder (for example course/sv/).
Otherwise it uses English. A FILE can be a pattern such as course/fr/*.md.
A line that is only <!-- teklingo-lint off --> starts a region that is
skipped, and a line that is only <!-- teklingo-lint on --> ends it. A line
that contains <!-- teklingo-lint ignore --> is skipped. Use them for
deliberate mistakes, such as the "Before" examples and the exercises. Code
blocks and YAML front matter are skipped. Quotes are the words of others:
only the typography is checked inside them (French spaces, and for Spanish,
Portuguese, German and Italian the style of the quote marks). Single quotes
(‘…’) and quotes inside quotes are quotes too, but an apostrophe is not. Italic text is
checked, but a problem inside it is only a warning, because it is often a title.
With --legal, selected words about accusations and court decisions prompt a
review of the source, reply and stage of proceedings (Teknika legal guide).
The exit status is 1 when there is at least one error.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import argparse
import glob
import html
import importlib.util
import os
import re
import sys
from pathlib import Path

NAV_LINE = re.compile(r"(?:\[[^\]\n]+\]\([^)\s]+\)\s*){2,}")
OFF, ON, IGNORE = "<!-- teklingo-lint off -->", "<!-- teklingo-lint on -->", "<!-- teklingo-lint ignore -->"

# ---------------------------------------------------------------- word lists
# (rule, pattern, message). Patterns are case-insensitive whole words.
# Present forms of -érer verbs end like the passé simple: they are not flagged.
FR_PRESENT_ERENT = ("suggèrent|gèrent|diffèrent|espèrent|préfèrent|considèrent|coopèrent|opèrent|exagèrent|"
                    "accélèrent|tolèrent|libèrent|modèrent|délibèrent|digèrent|altèrent|vénèrent|récupèrent|"
                    "pondèrent|énumèrent|génèrent|régénèrent|dégénèrent|légifèrent|confèrent|infèrent|"
                    "transfèrent|réfèrent|prolifèrent|réitèrent|tempèrent|rémunèrent|fédèrent|persévèrent|"
                    "acquièrent|requièrent|conquièrent|lacèrent|sidèrent|vocifèrent|réverbèrent")
EN_WORDS = [
    ("4", r"reportedly|allegedly|(?:is|are|was|were) said to|would have", "hearsay: attribute it to a named source, or leave it out"),
    ("6", r"claim(?:s|ed)|admit(?:s|ted)|boast(?:s|ed)|concede(?:s|d)|fail(?:s|ed)?|u-turn", "verb that judges: use \"said\", \"did not meet\", \"changed its position\""),
    ("7", r"lied|liar|betray\w*|scandal\w*|disaster\w*|shameful|so-called|finally|only|merely|despite|massive|dramatic\w*|record", "word that may judge: give the figure or the fact"),
    ("8", r"utili[sz]\w*|commenc\w*|approximately|in order to|subsequently|facilitat\w*|significant\w*|robust|comprehensive|crucial|it is worth noting|it should be noted", "use an everyday word"),
]
FR_WORDS = [
    ("4", r"aurai(?:t|ent)|serai(?:t|ent)|selon certaines informations|il se dit que|on dit que", "conditionnel journalistique ou rumeur : attribuer à une source nommée, ou ne pas l'écrire"),
    ("6", r"prétend\w*|avou\w*|se vant\w*|s['’]est vanté\w*|reconnu\w*|reconnaî\w*|reconnaiss\w*|échou\w*|volte-face", "verbe qui juge : « dire », « ne pas atteindre », « changer de position »"),
    ("7", r"mensonge\w*|trahi\w*|reniement\w*|scandal\w*|désastr\w*|honteu\w*|soi-disant|enfin|seulement|seul(?:e)?s|malgré|massi(?:f|ve|fs|ves)|spectaculaire\w*|record\w*", "mot qui peut juger : donner le chiffre ou le fait"),
    ("8", r"recourir à|recours à|initi(?:er|é|ée|és|ées)|approximativement|afin de|afin d['’]\w+|ultérieurement|facilit\w*|significati(?:f|ve|fs|ves|vement)|robuste\w*|crucia\w*|il convient de noter|mise en œuvre", "utiliser un mot courant"),
    ("15", r"fut|furent|eut|eurent|fit|firent|vint|vinrent|(?!(?:" + FR_PRESENT_ERENT + r")(?!\w))\w+èrent", "passé simple : utiliser le passé composé"),
    ("15", r"puisse(?:s|nt)?|soient|fasse(?:s|nt)?|aille(?:s|nt)?|sache(?:s|nt)?|veuille(?:s|nt)?", "subjonctif : chercher une autre tournure"),
    ("17", r"tu", "tutoiement : utiliser « vous »"),
]
ES_WORDS = [
    ("4", r"habría(?:n)?\s+\w+(?:ado|ido|to|so|cho)|según algunas informaciones|se dice que", "compruebe si es un rumor y cite la fuente"),
    ("6", r"admitió|reconoció|presumió|fracasó", "compruebe si el verbo expresa un juicio"),
    ("7", r"escándalos?|desastres?|vergonzos[oa]s?|supuest[oa]s?|supuestamente|por fin|s[oó]lo|a pesar de"
          r"|masiv[oa]s?|espectacula(?:r|res)|récord(?:s|es)?|mentiras?|traici(?:ón|ones)", "compruebe si la palabra expresa un juicio"),
    ("8", r"utilizar|llevar a cabo|proceder a|en aras de|significativ[oa]s?|crucial(?:es)?", "busque una palabra de uso diario"),
    ("17", r"tú|tus?", "compruebe si corresponde tratar al lector de usted"),
]
PT_WORDS = [
    ("4", r"(?:terá|terão|teria(?:m)?)\s+\w+(?:ado|ido|ito|to|sto)|segundo algumas informações|diz-se que", "verifique se é um rumor e cite a fonte"),
    ("6", r"admitiu|reconheceu|gabou-se|falhou", "verifique se o verbo exprime um juízo"),
    ("7", r"escândalos?|desastres?|vergonhos[oa]s?|alegad[oa]s?|alegadamente|finalmente|apenas|apesar de"
          r"|maciç[oa]s?|espetacula(?:r|res)|recordes?", "verifique se a palavra exprime um juízo"),
    ("8", r"utilizar|levar a cabo|proceder a|significativ[oa]s?|crucia(?:l|is)", "procure uma palavra do dia a dia"),
    ("17", r"tu|você(?:s)?", "verifique se a forma de tratamento é adequada"),
]
DE_WORDS = [
    ("4", r"soll(?:en)?\s+(?:[^.!?;,]+?\s+)?(?:(?:ge|be|er|ver|zer|ent|emp|miss)\w+(?:t|en)|\w+iert)\s+haben|Berichten zufolge|angeblich|es heißt", "prüfen Sie, ob eine Quelle genannt ist"),
    ("6", r"räumte(?:n)?\s+[^.!?;]+?\s+ein|gab(?:en)?\s+(?:[^.!?;,]+?\s+)?zu(?=\s*(?:[.!?;,]|$))|prahlte(?:n)?|scheiterte(?:n)?|versagte(?:n)?",
          "prüfen Sie, ob das Verb eine Wertung ausdrückt"),
    ("7", r"\w*[Ss]kandal\w*|Desaster\w*|Katastroph\w*|beschämend(?:e[rmns]?)?|sogenannt(?:e[rmns]?)?"
          r"|endlich|nur|trotz|massiv(?:e[rmns]?)?|spektakulär(?:e[rmns]?)?|Rekord\w*",
          "prüfen Sie, ob das Wort eine Wertung ausdrückt"),
    ("8", r"zur Durchführung bringen|diesbezüglich|signifikant(?:e[rmns]?)?|essenziell(?:e[rmns]?)?",
          "verwenden Sie ein Wort aus dem Alltag"),
    ("17", r"du|dein(?:e[rmns]?)?|dir|dich", "prüfen Sie, ob Sie die Lesenden siezen sollten"),
]
IT_WORDS = [
    ("4", r"(?:avrebb(?:e|ero)|sarebb(?:e|ero))\s+(?:(?:già|anche|poi)\s+)?(?:stat[oaie]\s+)?(?!stat[oaie](?!\w))"
          r"(?:\w+(?:at|ut|it)[oaie]|(?:fatt|dett|scritt|vist|chiest|mess|pres|pers|apert|vint|spes|scelt|rott|mort|nat)[oaie])"
          r"|secondo alcune indiscrezioni|si dice che", "verifica la notizia e indica la fonte"),
    ("6", r"(?:ha|hanno|aveva|avevano)\s+(?:confessato|ammesso|sostenuto che)|confessò|confessarono|ammise(?:ro)?"
          r"|vantat[oaie]|vantarsi|fallit[oaie]|fallire|giravolt[ae]",
          "controlla se il verbo esprime un giudizio"),
    ("7", r"menzogn[ae]|tradiment[oi]|scandal[oi]|disastr[oi]|vergognos[oaie]|cosiddett[oaie]|sedicent[ei]|finalmente"
          r"|solo(?=\s+(?:(?:il|un|una)\s+)?\d)|nonostante|massicc(?:io|ia|i|e)|spettacolar[ei]",
          "controlla se la parola esprime un giudizio"),
    ("8", r"utilizz\w*|dare avvio a|approssimativamente|al fine di|successivamente|significativ[oaie]|robust[oaie]"
          r"|crucial[ei]|vale la pena notare che|procedere all['’]attuazione", "cerca una parola di uso comune"),
    ("15", r"approvò|adottò|pubblicò|firmò|aprì|costruì|(?<!kung\s)fu|furono|\w+(?:arono|irono)"
           r"|(?:disse|fece|venne|ebbe|prese|mise|decise|scrisse|chiese)(?:ro)?|nacque|morì", "valuta se il passato prossimo mantiene il senso"),
    ("17", r"si prega di|si invita(?:no)? a|le occorre|le ricordiamo|la preghiamo di|la invitiamo a|l['’]utente è tenuto a|i richiedenti sono tenuti a",
          "rivolgiti direttamente a chi legge e dagli del tu"),
]
EN_SPELLING = [
    (r"organiz\w*", "organis…"), (r"realiz\w*", "realis…"), (r"recogniz\w*", "recognis…"),
    (r"analyz\w*", "analys…"), (r"prioritiz\w*", "prioritis…"), (r"minimiz\w*", "minimis…"),
    (r"maximiz\w*", "maximis…"), (r"color\w*", "colour…"), (r"favor\w*", "favour…"),
    (r"behavior\w*", "behaviour…"), (r"labor|labors", "labour"), (r"center\w*", "centre…"),
    (r"defense", "defence"), (r"license", "licence (the noun)"), (r"programs?", "programme (unless a computer program)"),
]
MONTHS_EN = "January|February|March|April|May|June|July|August|September|October|November|December"
MONTHS_FR = "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre"
MONTHS_ES = "enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre"
MONTHS_PT = "janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
MONTHS_DE = "Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember"
MONTHS_IT = "gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre"


def words(rx, lang):
    # In French, a word after an elision (d'avouer, qu'enfin) is still a word.
    before = r"(?<![\w'’-])" if lang == "en" else r"(?<![\w-])"
    return re.compile(before + r"(?:" + rx + r")(?![\w'’])", re.I)


WORD_CHECKS = {
    lang: [(rule, words(pattern, lang), message) for rule, pattern, message in checks]
    for lang, checks in (("en", EN_WORDS), ("fr", FR_WORDS), ("es", ES_WORDS),
                         ("pt", PT_WORDS), ("de", DE_WORDS), ("it", IT_WORDS))
}
# Literal phrases prompt review under the legal guide. They cannot establish guilt.
LEGAL_REVIEW = {
    "en": (
        ("accused of", "charged with", "convicted of", "guilty of"),
        "Check the source, the response and the stage of the case.",
    ),
    "fr": (
        ("accusé de", "accusée de", "mis en examen", "mise en examen", "coupable", "condamné pour", "condamnée pour"),
        "Vérifiez la source, la réponse et le stade de la procédure.",
    ),
    "de": (
        ("angeklagt", "verurteilt", "schuldig"),
        "Prüfen Sie die Quelle, die Stellungnahme und den Verfahrensstand.",
    ),
    "es": (
        ("acusado de", "acusada de", "condenado por", "condenada por", "culpable"),
        "Compruebe la fuente, la respuesta y la fase del proceso.",
    ),
    "it": (
        ("accusato di", "accusata di", "condannato per", "condannata per", "colpevole"),
        "Verifica la fonte, la risposta e la fase del procedimento.",
    ),
    "pt": (
        ("acusado de", "acusada de", "condenado por", "condenada por", "culpado", "culpada"),
        "Verifique a fonte, a resposta e a fase do processo.",
    ),
}
# Spelling is matched in lower case only: a capitalised word is usually a name
# ("World Health Organization", "GNU General Public License"), which keeps its spelling.
EN_SPELLING = [(re.compile(r"(?<![\w'’])(?:" + p + r")(?![\w'’])"), b) for p, b in EN_SPELLING]

CONTRACTION = re.compile(r"(?<![\w'’])(?:\w+n['’]t|(?:it|that|there|what|who|he|she|let|here|where|how|when|why)['’]s|\w+['’](?:ll|re|ve|d|m))(?![\w'’])", re.I)
EN_ABBR = re.compile(r"(?<!\w)(?:e\.g\.|i\.e\.|etc\.)", re.I)
FR_ABBR = re.compile(r"(?<!\w)(?:p\.\s?ex\.|c\.-à-d\.|etc\.|e\.g\.|i\.e\.)", re.I)
ABBREVIATIONS = {
    "en": EN_ABBR,
    "fr": FR_ABBR,
    "es": re.compile(r"(?<!\w)(?:[pP]\.\s*ej\.|[iI]\.\s*e\.|[eE]tc\.)(?!\w)"),
    "pt": re.compile(r"(?<!\w)(?:[pP]\.\s*ex\.|[iI]\.\s*e\.|[eE]tc\.)(?!\w)"),
    "de": re.compile(r"(?<!\w)(?:[zZ]\.\s*B\.|[dD]\.\s*h\.|[uU]sw\.|[bB]zw\.|[uU]\.\s*a\.|[eE]tc\.)(?!\w)"),
    "it": re.compile(r"(?<!\w)(?:[aA]d\s+es\.|[eE]s\.|[eE]cc\.|[cC]fr\.)(?!\w)"),
}
DASH = re.compile(r"—|\s–\s|(?<=\S) - (?=\S)")
RANGE = re.compile(r"(?<=\d)–(?=\d)|\b\d{4}-\d{4}\b")
DATES_EN = [re.compile(r"\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b"),
            re.compile(r"\b(?:" + MONTHS_EN + r")\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{4}\b"),
            re.compile(r"\b\d{1,2}\s+(?:" + MONTHS_EN + r")\s+\d{4}\b")]
DATES_FR = [re.compile(r"\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b"),
            re.compile(r"\b\d{1,2}(?:er)?\s+(?:" + MONTHS_FR + r")\s+\d{4}\b", re.I)]
NUMERIC_DATE = re.compile(r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b")
DATES = {
    "en": DATES_EN,
    "fr": DATES_FR,
    "es": [NUMERIC_DATE, re.compile(r"\b\d{1,2}\s+de\s+(?:" + MONTHS_ES + r")\s+de\s+\d{4}\b", re.I)],
    "pt": [NUMERIC_DATE, re.compile(r"\b\d{1,2}\s+de\s+(?:" + MONTHS_PT + r")\s+de\s+\d{4}\b", re.I)],
    "de": [NUMERIC_DATE, re.compile(r"\b\d{1,2}\.\s+(?:" + MONTHS_DE + r")\s+\d{4}\b", re.I)],
    "it": [NUMERIC_DATE, re.compile(r"\b\d{1,2}-\d{1,2}-\d{4}\b"),
           re.compile(r"\b\d{1,2}(?:[º°])?\s+(?:" + MONTHS_IT + r")\s+\d{4}\b", re.I)],
}
# Semicolon, dash, abbreviation and date messages.
RULE_MESSAGES = {
    "en": ("semicolon: write two sentences", "dash used as punctuation",
           'abbreviation: write "for example" or "that is"', "exact date: use YYYY-MM-DD"),
    "fr": ("point-virgule : écrire deux phrases", "tiret utilisé comme ponctuation",
           "abréviation : écrire « par exemple » ou « c'est-à-dire »", "date exacte : utiliser AAAA-MM-JJ"),
    "es": ("punto y coma: escriba dos frases", "raya o guion usado como signo de puntuación",
           "abreviatura: escriba la expresión completa", "fecha exacta: use AAAA-MM-DD"),
    "pt": ("ponto e vírgula: escreva duas frases", "travessão ou hífen usado como sinal de pontuação",
           "abreviatura: escreva a expressão por extenso", "data exata: use AAAA-MM-DD"),
    "de": ("Semikolon: Schreiben Sie zwei Sätze", "Strich als Satzzeichen",
           "Abkürzung: Schreiben Sie den Ausdruck aus", "genaues Datum: Verwenden Sie JJJJ-MM-TT"),
    "it": ("sostituisci il punto e virgola con un punto", "trattino usato come segno di punteggiatura",
           "scrivi l’espressione per esteso", "usa AAAA-MM-GG per una data completa"),
}

# In Python, \s also matches U+00A0 and U+202F, so \S is "not even a no-break space".
FR_SPACE_BEFORE = re.compile(r"(?<=\S) (?=[:;?!»%])")
FR_SPACE_AFTER = re.compile(r"« ")
FR_GUILLEMET_OPEN = re.compile(r"«(?=\S)")
FR_GUILLEMET_CLOSE = re.compile(r"(?<=\S)»")
FR_NO_SPACE = re.compile(r"(?<=[\w»)\]*])[:;?!](?=[\s*)»\"”]|$)|(?<=\d)%")
FR_THOUSANDS = re.compile(r"(?<=\d) (?=\d{3}(?!\d))")
FR_DECIMAL = re.compile(r"(?:(?<=^-)|(?<=\s-)|(?<![\w.-]))\d+\.\d+(?!\d|\.\d)")  # -1.9 yes, AGPL-3.0 no
# A dotted number before a unit is a quantity: the dot is certainly wrong.
FR_QUANTITY_AFTER = re.compile(r"\s*(?:%|€|\$|£|euros?\b|dollars?\b|millions?\b|milliards?\b|km\b|kg\b|°)", re.I)
# After these words, a dotted number is a reference (section 4.3), not a decimal.
FR_REFERENCE_BEFORE = re.compile(r"(?:section|article|paragraphe|chapitre|point|version|annexe|alinéa|règle|leçon|partie)s?\s+$", re.I)
FR_STRAIGHT_QUOTES = re.compile(r"\"[^\"]+\"")

# Rule 20 typography for Spanish (Spain), Portuguese (Portugal), German (Germany) and Italian (Italy).
TYPOGRAPHY = {
    "es": {
        "quotes": "«»",
        "quote_message": "use comillas angulares «…» para las citas de primer nivel",
        "decimal_message": "use una coma decimal si es una cantidad",
        "group_message": "si es una cantidad de cinco cifras o más, separe los millares con un espacio fino de no separación (40 000). Si es un decimal, use la coma",
        "four_digits_message": "escriba los números de cuatro cifras sin separador (5000)",
        "percent_message": "compruebe si falta un espacio de no separación antes de %",
        "quote_space_message": "quite los espacios dentro de las comillas",
        "reference": r"secci[oó]n(?:es)?|artículos?|apartados?|puntos?|capítulos?|reglas?|lecci[oó]n(?:es)?|version(?:es)?|versión|anexos?|tablas?|figuras?",
        "quantity": r"euros?|dólares?|millón|millones|mil",
    },
    "pt": {
        "quotes": "«»",
        "quote_message": "use aspas angulares «…» nas citações de primeiro nível",
        "decimal_message": "use uma vírgula decimal se for uma quantidade",
        "group_message": "se for uma quantidade, separe os milhares com um espaço inseparável (40 000). Se for um decimal, use a vírgula",
        "percent_message": "verifique se falta um espaço inseparável antes de %",
        "quote_space_message": "retire os espaços dentro das aspas",
        "spelling": [(r"acç(?:ão|ões)|direcç(?:ão|ões)|direct(?:or|ora|ores|oras)|colecç(?:ão|ões)|correcç(?:ão|ões)|selecç(?:ão|ões)|protecç(?:ão|ões)|óptim[oa]s?",
                      "verifique a grafia do Acordo Ortográfico de 1990 (ação, direção, diretor, ótimo)")],
        "reference": r"secç(?:ão|ões)|seç(?:ão|ões)|artigos?|números?|pontos?|capítulos?|regras?|liç(?:ão|ões)|vers(?:ão|ões)|anexos?|tabelas?|figuras?",
        "quantity": r"euros?|dólares?|milh(?:ão|ões)|mil",
    },
    "de": {
        "quotes": "„“",
        "quote_message": "prüfen Sie die Anführungszeichen: „…“",
        "decimal_message": "verwenden Sie bei einer Mengenangabe ein Dezimalkomma",
        "group_message": "trennen Sie bei Mengenangaben Tausendergruppen durch ein geschütztes Leerzeichen (40 000). Bei einer Dezimalzahl verwenden Sie das Komma",
        "percent_message": "prüfen Sie, ob vor % ein geschütztes Leerzeichen fehlt",
        "quote_space_message": "setzen Sie die Anführungszeichen direkt um den Text",
        "spelling": [(r"Strasse\w*|gross(?:e[rmns]?)?|grösst\w*|aussen|ausser(?:dem)?|heisst|Fuss\w*",
                      "prüfen Sie die Schreibung für Deutschland mit ß")],
        "reference": r"Abschnitte?|Artikels?|Absatz|Absätze|Kapitel|Punkte?|Regeln?|Lektion(?:en)?|Version(?:en)?|Anhang|Tabellen?|Abbildung(?:en)?|§",
        "quantity": r"Euro|Dollar|Million(?:en)?|Milliarde(?:n)?",
    },
    "it": {
        "quotes": "«»",
        "quote_message": "usa le virgolette caporali «…» per le citazioni di primo livello",
        "decimal_message": "usa la virgola per i decimali",
        "group_message": "nelle quantità separa i gruppi di tre cifre con uno spazio che impedisce il salto di riga",
        "group_min_digits": 4,
        "year_before": r"nel|del|dal|al|il|entro|anno|fino a",
        "percent_message": "controlla lo spazio prima di %",
        "quote_space_message": "togli gli spazi dentro le virgolette",
        "spelling": [(r"qual['’]\s*è|pò|\w*chè|nè", "controlla la grafia di «qual è», «po’», «perché» e «né»"),
                     (r"E['’](?=\s)", "scrivi «È» con l’accento, non «E'»"),
                     (r"\w+'\w+|po'", "usa l’apostrofo tipografico (’)")],
        "reference": r"sezion[ei]|articol[oi]|paragraf[oi]|capitol[oi]|punt[oi]|regol[ae]|lezion[ei]|version[ei]|allegat[oi]|tabell[ae]|figur[ae]",
        "quantity": r"euro|dollar[oi]|milion[ei]|miliard[oi]",
    },
}
# Words that join numbers in a list after one reference word ("sections 2.1 and 2.2").
TYPOGRAPHY["es"]["list_join"] = r"y|e|o|u"
TYPOGRAPHY["pt"]["list_join"] = r"e|ou"
TYPOGRAPHY["de"]["list_join"] = r"und|oder|bis"
TYPOGRAPHY["it"]["list_join"] = r"e|ed|o"
# A clock time: H.MM or HH.MM, with minutes 00 to 59.
CLOCK = r"(?<![\w.,/-])(?:(?:[01]?\d|2[0-3])\.[0-5]\d|24\.00)(?!\d|[.,/-]\d)"
# A number in a list after a reference word: 2, 2.1 or 2.1. (dots only, so that a comma always joins).
LIST_NUMBER = r"\d+(?:\.\d+)*\.?"


def compile_style(style, code):
    """Compile the regex keys of one TYPOGRAPHY entry. See tools/teklingo_langs/README.md."""
    style["spelling"] = [(words(pattern, code), message) for pattern, message in style.get("spelling", [])]
    joins = r"\s*[,–-]\s*" + (r"|\s+(?:" + style["list_join"] + r")\s+" if style.get("list_join") else "")
    style["reference_list"] = re.compile(r"(?<!\w)(?:" + style["reference"] + r")\s+(?:" + LIST_NUMBER
                                         + r"(?:" + joins + r"))+$", re.I)
    style["reference"] = re.compile(r"(?<!\w)(?:" + style["reference"] + r")\s+$", re.I)
    style["quantity"] = re.compile(r"\s*(?:%|€|\$|£|°|(?:km|cm|mm|m|kg|mg|g|t|l|ha|" + style["quantity"] + r")\b(?![’']))", re.I)
    if style.get("year_before"):
        style["year_before"] = re.compile(r"(?<!\w)(?:" + style["year_before"] + r")\s+$", re.I)
    if style.get("not_decimal_after"):  # a section word after the number: 4.3. pont
        style["not_decimal_after"] = re.compile(r"\s*(?:" + style["not_decimal_after"] + r")(?!\w)", re.I)
    if style.get("reference_after"):  # an identifier word after the number: 20018 kodea
        style["reference_after"] = re.compile(r"[ \u00a0\u202f]+(?:" + style["reference_after"] + r")(?!\w)", re.I)
    if style.get("number_exempt"):  # numbers the shared number checks leave alone: 06 12345678
        style["number_exempt"] = re.compile(style["number_exempt"])
    # Clock times: 14.00 uur, kl. 8.30, od 8.00 do 16.00. Only H.MM and HH.MM.
    to = r"\s*[–-]\s*" + (r"|\s+(?:" + style["time_to"] + r")\s+" if style.get("time_to") else "")
    first = r"(?P<first>" + CLOCK + r")"
    second = r"(?P<second>" + CLOCK + r")"
    pair = first + r"(?:(?:" + to + r")" + second + r")?"
    times = []
    if style.get("time_after"):
        times.append(pair + r"\s*(?:" + style["time_after"] + r")(?!\w)")
    if style.get("time_before"):
        times.append(r"(?<!\w)(?:" + style["time_before"] + r")\s*" + pair)
    if style.get("time_from"):
        times.append(r"(?<!\w)(?:" + style["time_from"] + r")\s+" + first + r"(?:" + to + r")" + second)
    style["times"] = [re.compile(rx, re.I) for rx in times]


for language, style in TYPOGRAPHY.items():
    compile_style(style, language)

# Further languages live in tools/teklingo_langs/<code>.py, one module each.
# See tools/teklingo_langs/README.md for what a module defines.
LANG_DIR = Path(__file__).resolve().parent / "teklingo_langs"
LANGUAGE_MODULES = {}
SENTENCE_PUNCT = {}
EXTRA_CHECKS = {}


def load_languages():
    only = os.environ.get("TEKLINGO_ONLY")  # load one module only, while others are being written
    for path in sorted(LANG_DIR.glob("*.py")):
        if only and path.stem != only:
            continue
        spec = importlib.util.spec_from_file_location("teklingo_lang_" + path.stem.replace("-", "_"), path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        code = mod.CODE
        if code in WORD_CHECKS:
            raise SystemExit(f"{path}: language {code} is already defined")
        LANGUAGE_MODULES[code] = mod
        if getattr(mod, "LEGAL_REVIEW", None):
            LEGAL_REVIEW[code] = mod.LEGAL_REVIEW
        WORD_CHECKS[code] = [(rule, words(pattern, code), message) for rule, pattern, message in mod.WORDS]
        ABBREVIATIONS[code] = re.compile(r"(?<!\w)(?:" + mod.ABBREVIATIONS + r")(?!\w)") if mod.ABBREVIATIONS else None
        DATES[code] = [re.compile(rx, re.I) for rx in mod.DATES]
        RULE_MESSAGES[code] = mod.MESSAGES
        RANGE_MESSAGE[code] = mod.RANGE_MESSAGE
        ITALIC_NOTE[code] = mod.ITALIC_NOTE
        if getattr(mod, "SENTENCE_MESSAGE", None):
            SENTENCE_MESSAGES[code] = mod.SENTENCE_MESSAGE
        if getattr(mod, "SUMMARY_MESSAGE", None):
            SUMMARY_MESSAGES[code] = mod.SUMMARY_MESSAGE
        style = dict(mod.TYPOGRAPHY)
        compile_style(style, code)
        TYPOGRAPHY[code] = style
        if getattr(mod, "QUOTE_PAIRS", None):
            QUOTE_PAIRS[code] = mod.QUOTE_PAIRS
        SENTENCE_PUNCT[code] = getattr(mod, "SENTENCE_PUNCT", ".!?")
        if hasattr(mod, "extra_checks"):
            EXTRA_CHECKS[code] = mod.extra_checks
        RULE_FILENAMES[code] = mod.RULES_FILENAME


TYPED_QUOTES = re.compile(r'«[^»]*»|„[^“”]*[“”]|“[^”]*”|»[^«]*«|"[^"]*"')
DECIMAL_POINT = re.compile(r"(?<![\w.,/-])[-−]?\d+\.\d+(?!\d|[.,/-]\d)")
THOUSANDS_GROUP = re.compile(r"(?<![\w.,/-])[-−]?(?:\d{5,}|[1-9]\d{0,2}(?:\.\d{3})+)(?:,\d+)?(?!\w|[.,/-]\d)")
SPACE_GROUP = re.compile(r"(?<![\w.,/-])[-−]?\d{1,3}(?:[ \u2009\u00a0\u202f]\d{3})+(?!\w|[./-]\d)")
PERCENT_SPACE = re.compile(r"(?<=\d)[ \u2009\t]*%(?![\w-])")
PERCENT_ATTACHED = re.compile(r"(?<=\d)[ \u00a0\u2009\u202f\t]+%(?![\w-])")
ES_MARKS = re.compile(r"\([?!]\)|\[[?!]\]|[¿¡]+|[?!]+|\|")
ES_CLOSING_CONTEXT = re.compile(r"[*_\])]*(?:\[\^\w+\])?(?:\s*$|\s*[|,;:]|\s+[¿¡A-ZÁÉÍÓÚÜÑ«“\"*\d])")
ES_QUESTION_WORD = re.compile(r"\s*(?:qué|quién(?:es)?|cuándo|dónde|cómo|cuál(?:es)?|cuánt[oa]s?|por qué)\b", re.I)
# Quotes that can wrap onto the next line of a paragraph, with their closing marks.
QUOTE_PAIRS = {
    "en": {"“": "”", '"': '"', "‘": "’"},
    "fr": {"«": "»", "“": "”"},
    "es": {"«": "»", "“": "”"},
    "pt": {"«": "»", "“": "”"},
    "de": {"„": "“”"},
    "it": {"«": "»", "“": "”"},
}

# Marks that can follow the end of a sentence: emphasis, brackets and the closing
# mark of every quotation style (”, “, », « in Slovenian »…«, ’, ‘, ›, ‹).
SENTENCE_CLOSE = r"[*\"'”“»«’‘›‹)\]]*"
SENTENCE_END = re.compile(r"(?<=[.!?])" + SENTENCE_CLOSE + r"\s+(?=\S)")
TABLE_CELL = re.compile(r"\s\|\s|^\||\|$")
ITALIC = re.compile(r"(?<![*\w])\*(?!\*)[^*]+?\*(?![*\w])")
ITALIC_NOTE = {
    "en": " (in italics: ignore it if this is a title)",
    "fr": " (en italique : ignorer si c'est un titre)",
    "es": " (en cursiva: ignórelo si es un título)",
    "pt": " (em itálico: ignore se for um título)",
    "de": " (kursiv: ignorieren Sie es, wenn es ein Titel ist)",
    "it": " (in corsivo. Ignora l’avviso se è un titolo)",
}
# Rule 13 and the summary line. A module sets SENTENCE_MESSAGE and SUMMARY_MESSAGE; English is the fallback.
SENTENCE_MESSAGES = {
    "en": "{count} words: split the sentence, unless accuracy needs it",
    "fr": "{count} mots : couper la phrase, sauf si la précision l'exige",
    "es": "{count} palabras: divida la frase, salvo que la precisión lo exija",
    "pt": "{count} palavras: divida a frase, salvo se a exatidão o exigir",
    "de": "{count} Wörter: Teilen Sie den Satz, wenn die Genauigkeit es zulässt",
    "it": "{count} parole: dividi la frase, se la precisione lo permette",
}
SUMMARY_MESSAGES = {
    "en": "{errors} error(s), {warnings} warning(s). A count is not a verdict.",
    "fr": "{errors} erreur(s), {warnings} avertissement(s). Un décompte n'est pas un verdict.",
    "es": "Errores: {errors}. Avisos: {warnings}. Un recuento no es un veredicto.",
    "pt": "Erros: {errors}. Avisos: {warnings}. Uma contagem não é um veredicto.",
    "de": "Fehler: {errors}. Warnungen: {warnings}. Eine Zählung ist kein Urteil.",
    "it": "Errori: {errors}. Avvisi: {warnings}. Un conteggio non è un verdetto.",
}
RANGE_MESSAGE = {
    "en": "range: write \"from 2020 to 2024\"",
    "fr": "intervalle : écrire « de 2020 à 2024 »",
    "es": "intervalo: escriba «de 2020 a 2024»",
    "pt": "intervalo: escreva «de 2020 a 2024»",
    "de": "Zeitraum: schreiben Sie „von 2020 bis 2024“",
    "it": "scrivi l’intervallo per esteso, per esempio «dal 2020 al 2024»",
}


def clean(line):
    """Remove what is not prose: inline code, URLs, link targets, HTML comments."""
    line = re.sub(r"<!--.*?-->", " ", line)
    line = re.sub(r"(`+).+?\1", " CODE ", line)
    line = line.replace("![", "[")  # an image is not an exclamation mark
    line = re.sub(r"\]\([^)]*\)", "]", line)
    line = re.sub(r"https?://\S+|ftp://\S+", " URL ", line)
    line = html.unescape(line)  # &nbsp; is a no-break space, not a semicolon
    return re.sub(r"(?<=\|)\s*[—–-]\s*(?=\|)", " ", line)  # an empty table cell


# Quote marks for masking: opening mark -> closing marks. A single mark opens
# only at the start of a word and closes only at the end of one, so that an
# apostrophe inside a word (O’Brien) cannot open or close a quote.
DOUBLE_QUOTES = {"«": "»", "„": "“”", "“": "”", "»": "«", '"': '"'}
SINGLE_QUOTES = {"‘": "’", "‚": "‘’", "‹": "›"}


def quote_marks(lang):
    marks = dict(DOUBLE_QUOTES) if lang in TYPOGRAPHY else {"«": "»", "“": "”", '"': '"'}
    marks.update(SINGLE_QUOTES)
    marks.update(QUOTE_PAIRS.get(lang, {}))
    same = TYPOGRAPHY.get(lang, {}).get("quotes", "")
    if len(same) == 2 and same[0] == same[1]:  # Swedish and Finnish ”…” open and close with one mark
        marks[same[0]] = same[0]
    if same == "»«":  # Slovenian »…« nests ›…‹
        marks["›"] = "‹"
    return marks


def quote_spans(line, marks, lang="en", continued=None):
    """The outermost quotes of a line, as (opening, closing) positions, and the
    quotes still open at the end, outermost first, as (position, closing marks).
    Inner quotes are nested: „… „…“ …“, „… ’…‘ …“, «… “…” …»."""
    spans = []
    stack = [(-1, ends) for ends in continued or ()]  # -1 starts before this line
    for i, c in enumerate(line):
        single = c in "‘’‚‹›"
        before = line[i - 1] if i else " "
        after = line[i + 1] if i + 1 < len(line) else " "
        # Inside a single quotation, prefer a later closing mark after
        # an apparent plural possessive (parents’ lawyer) or Maltese elision.
        if (c == "’" and stack and "’" in stack[-1][1] and after.isspace()
                and ((lang == "en" and before.lower() == "s")
                     or (lang == "mt" and re.search(r"\b(?:jista|seta|ta|ma|sa|ra|sema)$", line[:i], re.I)))
                and re.match(r"\s+\w[^‘]*’(?!\w)", line[i + 1:])):
            continue
        # A mark closes the innermost open quote it can close. Inner quotes that never closed are dropped.
        depth = next((d for d in range(len(stack) - 1, -1, -1) if c in stack[d][1]), None)
        if depth is not None and not (single and (before.isspace() or after.isalnum())):
            start = stack[depth][0]
            del stack[depth:]
            if not stack:
                spans.append((start, i))
            continue
        if c == "‘" and re.match(r"\d{2}s\b", line[i + 1:]) and line[i + 4:i + 5] != "’":
            continue  # A shortened decade such as ‘90s.
        if c in marks and not (single and (before.isalnum() or after.isspace())):
            stack.append((i, marks[c]))
    return spans, stack


def mask_quotes(line, lang="en", spans=None):
    """Quotes are not the writer's text: rules 4 to 19 do not apply inside them.

    A quote becomes one word of the same length ("___"), and keeps a full stop
    that ends it, so the positions still match the line for the excerpts. In
    Spanish, a final ? or ! inside a quote is masked too, so that the check of
    opening marks does not see half a pair."""
    punctuation = "." if lang == "es" else ".!?"
    out = list(line)
    for a, b in quote_spans(line, quote_marks(lang), lang)[0] if spans is None else spans:
        inner = line[a + 1:b]
        end = len(inner.rstrip())
        stop = end - 1 if end and inner[end - 1] in punctuation else end
        out[a + 1:a + 1 + stop] = "_" * stop
    return "".join(out)


def mask_wrapped_quotes(line, lang, continued):
    """Carry the entire nested quote stack across lines in a paragraph."""
    spans, opened = quote_spans(line, quote_marks(lang), lang, continued)
    prose = mask_quotes(line, lang, spans)
    if spans and spans[0][0] == -1:
        # Keep a continued quote's closing mark from pairing with the next
        # opening mark when the two marks are identical, as in Danish.
        end = spans[0][1] + 1
        prose = "_" * end + prose[end:]
    pairs = QUOTE_PAIRS[lang]
    for depth, (start, _) in enumerate(opened):
        if start == -1 or line[start] in pairs:
            remaining = [ends if i == -1 else pairs.get(line[i], ends) for i, ends in opened[depth:]]
            return prose[:start + 1] + "_" * (len(prose) - start - 1), remaining
    return prose, None


def excerpt(text, m, width=30):
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    return ("…" if a else "") + text[a:b].strip() + ("…" if b < len(text) else "")


def spanish_openings(prose, openings, add):
    # A paragraph can wrap across lines. An opening run can also be mixed
    # (¡Cómo te atreves? or ¿¡Cómo te atreves!?), or contain another question.
    for m in ES_MARKS.finditer(prose):
        mark = m.group()
        if mark == "|":
            openings = 0
        elif mark[0] in "¿¡":
            openings += 1
        elif mark[0] not in "?!":  # a standalone (?) or (!) is valid
            continue
        elif openings:
            openings -= 1
        elif ES_CLOSING_CONTEXT.match(prose, m.end()):
            prefix = prose[:m.start()].rstrip()
            # A bare question mark can qualify an uncertain date or table entry.
            sentence = re.split(r"[.!?¿¡|(:]", prefix)[-1]
            bare_number = re.search(r"\b\d+$", prefix) and not ES_QUESTION_WORD.match(sentence)
            if re.search(r"[\w%»”\"][\w*_\])….%»”\"]*$", prefix) and not bare_number:
                opening = "¿" if mark[0] == "?" else "¡"
                add("error", "20", f"falta el signo de apertura {opening}", prose, m)
    return openings


def clock_times(prose, style):
    """The start of each clock time that a time word or a range marks (14.00 uur, kl. 8.30, od 8.00 do 16.00)."""
    found = set()
    for rx in style["times"]:
        for m in rx.finditer(prose):
            # A lone "h" can mean a duration. Look for an independent clock cue.
            if not m.group("second") and prose[m.end("first"):m.end()].strip().lower() == "h":
                continue
            # A unit after the last number makes the range a quantity: od 1.20 do 2.50 zł.
            if not style["quantity"].match(prose, m.end("second") if m.group("second") else m.end("first")):
                found.update(m.start(g) for g in ("first", "second") if m.group(g))
    return found


def check_comma_numbers(prose, style, add):
    """Decimal comma and grouped thousands: 1,9 and 40 000."""
    exempt = [m.span() for m in style["number_exempt"].finditer(prose)] if style.get("number_exempt") else []
    after = style.get("reference_after")

    def exempted(m):
        return any(a < m.end() and m.start() < b for a, b in exempt)

    def skip(m):
        """A reference (section 4.3, sections 2.1 and 2.2, 20018 kodea) or an exempt number (a phone number)."""
        if exempted(m):
            return True
        if style["reference"].search(prose[:m.start()]) or after and after.match(prose, m.end()):
            return True
        # In a list after a reference word, a number before a unit is still a quantity.
        return bool(style["reference_list"].search(prose[:m.start()]) and not style["quantity"].match(prose, m.end()))
    times = clock_times(prose, style) if style["times"] else ()
    unit_level = style.get("decimal_unit_level", "error")
    for m in DECIMAL_POINT.finditer(prose):
        if skip(m) or THOUSANDS_GROUP.fullmatch(m.group()) or m.start() in times:
            continue
        if style.get("not_decimal_after") and style["not_decimal_after"].match(prose, m.end()):
            continue
        if style["quantity"].match(prose, m.end()):
            add(unit_level, "20", style["decimal_message"], prose, m)
        elif not re.match(r"\w", prose[m.end():]):
            add("warning", "20", style["decimal_message"], prose, m)
    four = style.get("four_digits_message")
    dotted = style.get("group_separator") == "."  # Danish 40.000: a dotted group is right
    for m in THOUSANDS_GROUP.finditer(prose):
        if dotted and "." in m.group():
            continue
        if not skip(m):
            digits = sum(c.isdigit() for c in m.group().split(",")[0])
            add("warning", "20", four if four and digits == 4 and "." in m.group() else style["group_message"], prose, m)
    for m in (() if dotted else SPACE_GROUP.finditer(prose)):  # with dots, the module checks spaced groups
        if exempted(m):
            continue
        number = m.group()
        digits = sum(c.isdigit() for c in number)
        if four and digits == 4:
            add("warning", "20", four, prose, m)
        elif re.search(r"[ \u2009]", number) and digits >= style.get("group_min_digits", 5):
            add("warning", "20", style["group_message"], prose, m)
    if style.get("group_min_digits") == 4:
        for m in re.finditer(r"(?<![\w.,/-])\d{4}(?![\w.,/-]?\d)", prose):
            year = style["year_before"].search(prose[:m.start()]) if style.get("year_before") else None
            if style["quantity"].match(prose, m.end()) and not year and not skip(m):
                add("warning", "20", style["group_message"], prose, m)


def check_typography(line, prose, lang, add):
    style = TYPOGRAPHY[lang]
    for m in TYPED_QUOTES.finditer(line):
        quoted = m.group()
        if quoted[0] + quoted[-1] != style["quotes"]:
            add("warning", "20", style["quote_message"], line, m)
        elif quoted[1:2].isspace() or quoted[-2:-1].isspace():
            add("warning", "20", style["quote_space_message"], line, m)
    if not style.get("decimal_point"):  # Welsh 1.9 and 5,000: the module checks numbers in extra_checks
        check_comma_numbers(prose, style, add)
    # With "percent_attached", % follows the number directly (2,4%): only a space before it is flagged.
    for m in (PERCENT_ATTACHED if style.get("percent_attached") else PERCENT_SPACE).finditer(prose):
        add("warning", "20", style["percent_message"], prose, m)
    for rx, message in style["spelling"]:
        for m in rx.finditer(prose):
            add("warning", "20", message, prose, m)


def lint_text(text, lang, *, legal=False):
    """Return a list of (line, level, rule, message, excerpt)."""
    out = []
    fence = None  # the opening fence, while inside a code block
    front = skip = False
    off_line = 0
    openings = 0
    closing = None  # the closing marks of a quote still open from an earlier line
    semicolon_message, dash_message, abbreviation_message, date_message = RULE_MESSAGES[lang]
    legal_check = LEGAL_CHECKS.get(lang) if legal else None
    for n, raw in enumerate(text.split("\n"), 1):
        stripped = raw.strip()
        if lang == "es" and (not stripped or re.match(r"^(?:#{1,6}\s|[>*+-]\s|\d+\.\s|\|)", stripped)):
            openings = 0
        if not stripped or re.match(r"^(?:#{1,6}\s|[*+-]\s|\d+\.\s|\|)", stripped):
            closing = None
        if n == 1 and stripped == "---":
            front = True
            continue
        if front:
            front = stripped not in ("---", "...")
            continue
        m = re.match(r"\s{0,3}(`{3,}|~{3,})", raw)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and stripped == m.group(1):
                fence = None
            continue
        if m:
            fence = m.group(1)
            continue
        if stripped == OFF:
            skip, off_line = True, n
            continue
        if stripped == ON:
            skip = False
            continue
        if skip or IGNORE in re.sub(r"(`+).+?\1", "", raw) or re.match(r"^\s*\|?\s*:?-{3,}", raw):
            continue
        if NAV_LINE.fullmatch(stripped):  # a line of links only, such as the language switcher
            continue
        line = clean(raw)
        if lang in QUOTE_PAIRS:
            prose, closing = mask_wrapped_quotes(line, lang, closing)
        else:
            prose = mask_quotes(line, lang)
        italics = [(m.start(), m.end()) for m in ITALIC.finditer(line)]

        def add(level, rule, msg, src, m):
            if any(a <= m.start() < b for a, b in italics):
                level, msg = "warning", msg + ITALIC_NOTE[lang]
            out.append((n, level, rule, msg, excerpt(line, m)))

        if legal_check:
            pattern, message = legal_check
            for match in pattern.finditer(prose):
                add("warning", "L6", message, prose, match)

        # Rule 13: long sentences (quoted text counts as one word).
        ends = SENTENCE_END if SENTENCE_PUNCT.get(lang, ".!?") == ".!?" else re.compile(
            r"(?<=[" + re.escape(SENTENCE_PUNCT[lang]) + r"])" + SENTENCE_CLOSE + r"\s+(?=\S)")
        cuts = sorted((m.start(), m.end()) for rx in (TABLE_CELL, ends) for m in rx.finditer(prose))
        pos = 0
        for a, b in cuts + [(len(prose), len(prose))]:
            if a >= pos:
                count = len([w for w in prose[pos:a].split() if re.search(r"\w", w)])
                if count > 25:
                    out.append((n, "warning", "13", SENTENCE_MESSAGES.get(lang, SENTENCE_MESSAGES["en"]).format(count=count),
                                line[pos:a].strip()[:70] + "…"))
            pos = max(pos, b)
        # Rule 16: semicolons, dashes, abbreviations.
        if semicolon_message:  # in Greek, ";" is the question mark
            for m in re.finditer(r";", prose):
                level = TYPOGRAPHY.get(lang, {}).get("semicolon_level", "error")
                add(level, "16", semicolon_message, prose, m)
        for m in DASH.finditer(prose):
            # Between two numbers, a short dash can be a minus or a range,
            # and an em dash alone can stand for a missing value.
            level = "error"
            if lang in TYPOGRAPHY and (prose.strip() == "—" or m.group() != "—" and re.search(r"\d$", prose[:m.start()])
                                       and re.match(r"[-−]?\d", prose[m.end():])):
                level = "warning"
            elif m.group().strip() == "–":  # Swedish allows a spaced en dash around a clause
                level = TYPOGRAPHY.get(lang, {}).get("en_dash_level", "error")
            add(level, "16", dash_message, prose, m)
        for m in RANGE.finditer(prose):
            add("warning", "16", RANGE_MESSAGE[lang], prose, m)
        for m in (ABBREVIATIONS[lang].finditer(prose) if ABBREVIATIONS[lang] else ()):
            add("error", "16", abbreviation_message, prose, m)
        # Rule 18: dates that are not ISO.
        for rx in DATES[lang]:
            for m in rx.finditer(prose):
                add("warning", "18", date_message, prose, m)
        # Word lists: rules 4, 6, 7, 8, 15 and 17 where applicable.
        for rule, rx, msg in WORD_CHECKS[lang]:
            for m in rx.finditer(prose):
                add("warning", rule, msg, prose, m)
        if lang == "en":
            for m in CONTRACTION.finditer(prose):  # rule 19
                add("error", "19", "contraction: write the full form", prose, m)
            for rx, british in EN_SPELLING:  # rule 20
                for m in rx.finditer(prose):
                    add("warning", "20", f"American spelling: {british} (names keep their own spelling)", prose, m)
        elif lang == "fr":  # rule 20, French typography (also inside quotes)
            for m in FR_SPACE_BEFORE.finditer(line):
                add("error", "20", "espace insécable (U+00A0) avant « " + line[m.end()] + " »", line, m)
            for m in FR_SPACE_AFTER.finditer(line):
                add("error", "20", "espace insécable (U+00A0) après « « »", line, m)
            for m in FR_GUILLEMET_OPEN.finditer(line):
                add("error", "20", "il manque l'espace insécable après « « »", line, m)
            for m in FR_GUILLEMET_CLOSE.finditer(line):
                add("error", "20", "il manque l'espace insécable avant « » »", line, m)
            for m in FR_NO_SPACE.finditer(line):
                add("error", "20", "il manque l'espace insécable", line, m)
            for m in FR_THOUSANDS.finditer(line):
                add("error", "20", "espace insécable (U+00A0) entre les milliers", line, m)
            for m in FR_DECIMAL.finditer(line):
                if FR_REFERENCE_BEFORE.search(line[:m.start()]):
                    continue
                if FR_QUANTITY_AFTER.match(line, m.end()):
                    add("error", "20", "virgule décimale : 1,9 et non 1.9", line, m)
                else:
                    add("warning", "20", "virgule décimale si c'est un nombre : 1,9 et non 1.9", line, m)
            for m in FR_STRAIGHT_QUOTES.finditer(line):
                add("warning", "20", "guillemets français : « … »", line, m)
        else:
            check_typography(line, prose, lang, add)
            if lang == "es":
                openings = spanish_openings(prose, openings, add)
            if lang in EXTRA_CHECKS:
                EXTRA_CHECKS[lang](line, prose, add)
    if skip:
        out.append((off_line, "warning", "-", "teklingo-lint off with no teklingo-lint on: the rest of the file was skipped", OFF))
    return out


RULE_FILENAMES = {
    "en": "SIMPLE-ENGLISH",
    "fr": "FRANCAIS",
    "es": "ESPANOL-CLARO",
    "pt": "PORTUGUES-CLARO",
    "de": "EINFACHES-DEUTSCH",
    "it": "ITALIANO-CHIARO",
}


load_languages()
LEGAL_CHECKS = {
    lang: (words("|".join(re.escape(term).replace(r"\ ", r"\s+") for term in terms), lang), message)
    for lang, (terms, message) in LEGAL_REVIEW.items()
}


def guess_lang(path):
    p = Path(path)
    for lang, name in RULE_FILENAMES.items():
        filename_matches = name in p.name.upper() if lang == "fr" else p.stem.upper() == name
        if p.name.endswith(f".{lang}.md") or filename_matches:
            return lang
    for part in reversed(p.parts[:-1]):  # the nearest folder: es/course/en is English
        if part in RULE_FILENAMES:
            return part
    return "en"


def self_test():
    for code, (terms, message) in LEGAL_REVIEW.items():
        findings = lint_text(terms[0], code, legal=True)
        assert any(row[1:4] == ("warning", "L6", message) for row in findings), code
    assert not lint_text("She was charged with fraud.", "en")
    assert not lint_text('She said “He was charged with fraud.”', "en", legal=True)
    assert not lint_text("The battery was charged overnight.", "en", legal=True)
    assert lint_text("Elle a été mise en examen.", "fr", legal=True)[0][1:3] == ("warning", "L6")
    bad_en = ("The minister reportedly said it's a disaster; the plan, e.g. the new one, failed. "
              "The organization met on 12/03/2024.")
    found = {(lvl, r) for _, lvl, r, _, _ in lint_text(bad_en, "en")}
    for want in [("warning", "4"), ("error", "19"), ("warning", "7"), ("error", "16"),
                 ("warning", "6"), ("warning", "20"), ("warning", "18")]:
        assert want in found, (want, found)
    clean_en = "Parliament passed the law on 2024-03-12. The law sets a target of 32%. You need a free account."
    assert lint_text(clean_en, "en") == [], lint_text(clean_en, "en")
    quoted = 'The minister said: "We failed; it\'s a disaster."'
    assert [x for x in lint_text(quoted, "en") if x[2] != "13"] == [], lint_text(quoted, "en")
    bad_fr = ("Le ministre aurait reçu le rapport ; il fut adopté. Résultat: 1.9 % du PIB, "
              "soit 40 000 euros, p. ex. pour les écoles. « Enfin » a dit le ministre.")
    found = {(lvl, r) for _, lvl, r, _, _ in lint_text(bad_fr, "fr")}
    for want in [("warning", "4"), ("error", "16"), ("warning", "15"), ("error", "20")]:
        assert want in found, (want, found)
    clean_fr = ("Le Parlement a adopté la loi le 2024-03-12. La loi fixe une cible de 32 %. "
                "Il vous faut un compte gratuit : « Oui ». La méthodologie, section 4.3, le dit.")
    assert lint_text(clean_fr, "fr") == [], lint_text(clean_fr, "fr")
    for missed in ["Il a dit «Oui».", "Il a demandé « Vrai?»", "Le taux est de 1.9 %.", "Il baisse de -1.9.", "Il refuse d'avouer."]:
        assert lint_text(missed, "fr"), missed
    for fine in ["Les mairies gèrent les écoles ailleurs.", "Le sachet coûte 2 euros.", "Elle est sous AGPL-3.0."]:
        assert lint_text(fine, "fr") == [], (fine, lint_text(fine, "fr"))
    assert lint_text("The gap is 10&nbsp;km. Use ``a; b`` here.", "en") == []
    long_s = " ".join(["word"] * 30) + "."
    assert any(r == "13" for _, _, r, _, _ in lint_text(long_s, "en"))
    assert not any(r == "13" for _, _, r, _, _ in lint_text("**Short.** " + " ".join(["word"] * 24) + ".", "en"))
    skipped = OFF + "\nIt's wrong; really.\n" + ON + "\nFine text."
    assert lint_text(skipped, "en") == [], lint_text(skipped, "en")
    in_code = "```\n" + OFF + "\n```\nUse `" + OFF + "` here.\nIt's wrong; really."
    assert len([x for x in lint_text(in_code, "en") if x[1] == "error"]) == 2, lint_text(in_code, "en")
    assert lint_text("---\ntitle: Guide\n---\nLe plan est adopté.", "fr") == []
    found = lint_text("The minister *failed; it's a disaster*. See *Plain language — Part 1*.", "en")
    assert found and all(lvl == "warning" for _, lvl, _, _, _ in found), found
    assert any(r == "16" for _, _, r, _, _ in lint_text("The plan ran 2020–2024.", "en"))
    assert "QUOTE" not in lint_text('He said: "Yes." The plan; it failed.', "en")[0][4]
    examples = {
        "es": (
            "Habrían aprobado el plan; tú viste que el ministro reconoció el desastre. Fue el 12 de marzo de 2024. "
            "Qué cambió? El informe propone utilizar 1.9\u00a0% del total, p. ej. en escuelas.",
            "La ley fija una meta de 1,9\u00a0%. El plan afecta a 40\u202f000 hogares desde el 2024-03-12. "
            "¿Qué dice el informe?\nEl informe cita «Did it work?». ¡Cómo cambió!\n"
            "¿Cuándo se aprobó\nel plan? Fue en marzo. La sección 4.3 lo indica.",
        ),
        "pt": (
            "O ministro teria recebido o relatório; tu sabes. Foi um desastre e a meta falhou. "
            "Vai utilizar o plano a 12 de março de 2024. A taxa foi de 1.9\u00a0%, p. ex. no Algarve.",
            "O Parlamento aprovou a lei em 2024-03-12. A lei abrange 40\u00a0000 casas. "
            "O aumento foi de 1,9\u00a0%. O relatório diz «sim». A secção 4.3 indica o prazo.",
        ),
        "de": (
            "Der Minister soll den Bericht gelesen haben; er räumte den Fehler ein. Du kennst den Skandal. "
            "Sie will den Plan am 12. März 2024 zur Durchführung bringen. Es waren z.\u00a0B. 1.9\u00a0%.",
            "Das Parlament hat das Gesetz am 2024-03-12 beschlossen. Es gilt für 40\u00a0000 Wohnungen. "
            "Die Quote liegt bei 1,9\u202f%. Im Bericht steht: „Only a test; we failed.“ Abschnitt 4.3 nennt die Quelle.",
        ),
        "it": (
            "Il ministro avrebbe ricevuto il rapporto; ha ammesso il disastro. Il comune adottò il piano. "
            "La preghiamo di utilizzare il modulo. Il tasso è dell’1.9\u00a0%, ad es. dal 12 marzo 2024.",
            "L’assemblea ha approvato la legge il 2024-03-12. Vale per 5\u00a0000 case. "
            "La quota è dell’1,9\u00a0%. Il testo dice «La voce “Stato ‘Mantenuta’” appare nella tabella». "
            "Ti serve un account gratuito. La sezione 4.3 indica la fonte.",
        ),
    }
    for lang, (bad, good) in examples.items():
        found = {(level, rule) for _, level, rule, _, _ in lint_text(bad, lang)}
        expected = {("warning", rule) for rule in ("4", "6", "7", "8", "17", "18")}
        expected.update({("error", "16"), ("error", "20")})
        if lang == "it":
            expected.add(("warning", "15"))
        assert found == expected, (lang, found)
        assert not lint_text(good, lang), (lang, lint_text(good, lang))
        assert any(rule == "13" for _, _, rule, _, _ in lint_text(long_s, lang))
        assert [x[2] for x in lint_text("12/03/2024 y 12.03.2024", lang)] == ["18", "18"]
        assert {x[1] for x in lint_text("12345. 1.234. 1.2.", lang)} == {"warning"}
        assert [x[1:3] for x in lint_text("El plan; el informe — el texto.", lang)] == [
            ("error", "16"), ("error", "16")
        ]
        assert guess_lang(Path("course") / lang / "01-TEXT.md") == lang
        assert guess_lang(Path(f"README.{lang}.md")) == lang
        assert guess_lang(Path("rules") / (RULE_FILENAMES[lang] + ".md")) == lang

    assert [x[1:3] for x in lint_text("¿Todo bien? Hubo cambios! Se sabe cuándo?", "es")] == [
        ("error", "20"), ("error", "20")
    ]
    assert not lint_text("¿Sabía que (¡qué sorpresa!) vino? Hubo un retraso (?). Murió en 1576?", "es")
    assert [x[1:3] for x in lint_text("Dijo « sí ». Llegaron a 30%. Fueron 40 000 personas.", "es")] == [
        ("warning", "20"), ("warning", "20"), ("warning", "20")
    ]
    assert [x[1:3] for x in lint_text('Disse "sim".', "pt")] == [("warning", "20")]
    assert [x[1:3] for x in lint_text("Sie schrieb “ja”. Die Quote liegt bei 30%.", "de")] == [
        ("warning", "20"), ("warning", "20")
    ]
    assert not lint_text("O futuro é certo.", "pt")
    assert not lint_text("La víspera visitó la península.", "es")
    assert not lint_text("Das Studium dauert drei Jahre.", "de")
    assert [x[1:3] for x in lint_text("Der Sack wiegt 1.5kg.", "de")] == [("error", "20")]
    assert [x[1:3] for x in lint_text("A acção chegou a 30 %.", "pt")] == [("warning", "20"), ("warning", "20")]
    assert [x[1:3] for x in lint_text("Die Strasse wird gebaut.", "de")] == [("warning", "20")]
    # Council round on the three languages: each case below was a finding.
    for lang, text in [("de", "Der Plan – so der Minister – kostet mehr."), ("pt", "O plano - disse o ministro - custa mais."),
                       ("es", "¿Qué pasó? «Nada», dijo. Dónde está «el informe»?"), ("es", "Qué ocurrió en 2024?"),
                       ("es", "Aumentó el gasto un 30\u00a0%?"), ("es", "> Qué dice el informe?")]:
        assert any(x[1] == "error" for x in lint_text(text, lang)), (lang, text, lint_text(text, lang))
    for lang, text in [("de", "Das Buch von D. H. Lawrence. Die Stadt will den Plan durchführen."),
                       ("es", "Lo firmó José I. E. Pérez. Habría que revisar el plan."),
                       ("pt", "O plano terá três fases."), ("de", "Alle Kinder sollen gleiche Chancen haben."),
                       ("de", "Die Regierung gab zu viel Geld aus."), ("de", "Die Werte liegen bei 5 – 7."),
                       ("es", "El acta dice: «Did it finish\non time? They did not answer».")]:
        assert not [x for x in lint_text(text, lang) if x[1] == "error" or x[2] in "467"], (lang, text, lint_text(text, lang))
    assert sorted(x[2] for x in lint_text("Ich schicke dir den Rekordgewinn.", "de")) == ["17", "7"]
    assert [x[1:3] for x in lint_text("Sie sagte: „nein”.", "de")] == [("warning", "20")]
    assert [x[3] for x in lint_text("Fueron 5.000 personas.", "es")] == [TYPOGRAPHY["es"]["four_digits_message"]]
    # A line of links only (the language switcher) is not prose. A sentence with a link still is.
    assert lint_text(" ".join(f"[L{i}](/README.{i}.md)" for i in range(30)), "en") == []
    assert lint_text("See [the rules](rules/SIMPLE-ENGLISH.md) - and the course.", "en") != []
    assert not lint_text("La relazione di E. S. Rossi è pronta. L’ufficio è aperto un po’ prima.", "it")
    assert not lint_text("Il piano potrebbe costare di più. Lo ha deciso lei. Invia il modulo.", "it")
    assert not lint_text("Il rapporto dice «Nonostante il ritardo;\nabbiamo raggiunto l’obiettivo».", "it")
    assert [x[1:3] for x in lint_text("Il piano vale dal 1º marzo 2024 al 12-04-2024.", "it")] == [
        ("warning", "18"), ("warning", "18")
    ]
    assert [x[1:3] for x in lint_text("Stima di 5.000 euro per 4 000 persone. Quota del 12%.", "it")] == [
        ("warning", "20"), ("warning", "20"), ("warning", "20")
    ]
    assert [x[1:3] for x in lint_text("Qual’è la data? Tra un pò.", "it")] == [
        ("warning", "20"), ("warning", "20")
    ]
    assert [x[1:3] for x in lint_text("Scrivi, cfr. ad es. questo piano, ecc.", "it")] == [
        ("error", "16"), ("error", "16"), ("error", "16")
    ]
    assert guess_lang(Path("fr") / "README.en.md") == "en"
    assert guess_lang(Path("es") / "course" / "en" / "01.md") == "en"
    # Second council round, Italian.
    for text in ["Il piano sarebbe questo. Sarebbe giusto aspettare. Avrebbe diritto a un riesame.",
                 "Sarebbe stato più costoso. Le confessioni religiose sono cinque.",
                 "Ammesso che il dato sia giusto, la legge non ammette eccezioni.",
                 "Nella tabella 1.2 l’ufficio registra gli arrivi. Il presunto autore è stato arrestato.",
                 "Dal 2024 l’ufficio registra gli arrivi.",
                 "Il kung fu è uno sport. Nel 2024 sono arrivate molte persone.",
                 "Nel 2025 ha tagliato 400 posti. L’utile del 2025 ha segnato un record."]:
        assert not lint_text(text, "it"), (text, lint_text(text, "it"))
    for text, rule in [("Avrebbe già ricevuto il rapporto.", "4"), ("Si prega di inviare il modulo.", "17"),
                       ("L'ufficio è aperto un po'.", "20"), ("E' stato approvato il piano.", "20"),
                       ("Il piano costa 5000 euro.", "20"), ("Il ministro disse che era pronto.", "15"),
                       ("Il cosiddetto piano è pronto.", "7"), ("Il comune non ha fatto nè l’uno nè l’altro.", "20")]:
        assert [x[2] for x in lint_text(text, "it")] == [rule] * len(lint_text(text, "it")) != [], (text, lint_text(text, "it"))
    # Core options for the language modules (tools/teklingo_langs/README.md).
    style = {"decimal_message": "d", "group_message": "g", "reference": r"sections?", "quantity": r"euros?",
             "list_join": r"and", "time_after": r"h", "time_before": r"at", "time_from": r"from", "time_to": r"to",
             "reference_after": r"code", "number_exempt": r"tel\. \d+", "decimal_unit_level": "warning"}
    compile_style(style, "en")

    def numbers(text):
        found = []
        check_comma_numbers(text, style, lambda level, rule, msg, src, m: found.append((level, m.group())))
        return found
    assert numbers("Open from 8.00 to 16.00, closed at 7.45 h, from 9.30 to 11.00 h.") == []
    assert numbers("It takes 1.50 h.") == [("warning", "1.50")]
    assert numbers("At 24.00 h and at 24.30 h.") == [("warning", "24.30")]
    assert numbers("It takes 2.5 h. It opens 09.05.") == [("warning", "2.5"), ("warning", "09.05")]
    assert numbers("See sections 2.1 and 2.2, section 3.1, 3.2 and 4.1. Send 12345 code. Call tel. 12345678.") == []
    assert numbers("It costs from 1.20 to 2.50 euros.") == [("warning", "1.20"), ("warning", "2.50")]
    assert numbers("Section 3 and 4.5 euros.") == [("warning", "4.5")]
    # Single and nested quotes, including a quotation split across lines.
    assert not lint_text("She said ‘The parents’ lawyer was charged with fraud; the case continues.’", "en", legal=True)
    assert not lint_text('She said “The lawyer\nwas charged with fraud; the case continues.”', "en", legal=True)
    assert [x[1:3] for x in lint_text("„Er sagte „Ja,\ndas stimmt“; so war es.“ Danach; weiter.", "de")] == [("error", "16")]
    assert ";" in mask_quotes("In the ‘90s; the users’ data was public.")
    assert ";" not in mask_quotes("‘Jista’ jkun; iva’", "mt")
    assert ";" in mask_quotes("‘Iva’ jista’ jkun; le.", "mt")
    assert lint_text("She wrote ‘the plan failed; it is a disaster’ in the report.", "en") == []
    assert lint_text("He said: “They wrote ‘we failed; it is a disaster’ and left.”", "en") == []
    assert [x[1:3] for x in lint_text("O’Brien said it’s fine; the users’ data is safe.", "en")] == [
        ("error", "16"), ("error", "19")
    ]
    assert not lint_text("Im Bericht steht: „Die Spalte „Frist“ sagt angeblich nein; gut.“ Abschnitte 2.1 und 2.2 nennen sie.", "de")
    assert [x[1:3] for x in lint_text("Artikel 3 und 4.5 Millionen Euro.", "de")] == [("error", "20")]
    # Rule 13: a sentence ends after any closing quote mark.
    assert not lint_text("He said ‘yes.’ " + " ".join(["word"] * 24) + ".", "en")
    assert lint_text(long_s, "fr")[0][3].startswith("30 mots")
    for code, message in SENTENCE_MESSAGES.items():
        assert "{count}" in message, code
    for code, message in SUMMARY_MESSAGES.items():
        assert "{errors}" in message and "{warnings}" in message, code
    if "sv" in LANGUAGE_MODULES:  # the Swedish handbook allows a spaced en dash around a clause
        assert [x[1:3] for x in lint_text("Planen – enligt ministern – gäller. Planen — så sa hon.", "sv")] == [
            ("warning", "16"), ("warning", "16"), ("error", "16")
        ]
    if "ca" in LANGUAGE_MODULES:  # UB allows a decimal point where a system cannot write a comma
        assert [x[1:3] for x in lint_text("El sac pesa 1.5 kg.", "ca")] == [("warning", "20")]
    if "ga" in LANGUAGE_MODULES:  # the EU guide's first-level ‘…’: only the module's quote-mark warning
        assert [x[1:3] for x in lint_text("Dúirt sí ‘Ba scannal é; níor léigh mé an tuarascáil’.", "ga")] == [("warning", "20")]
    for code, mod in LANGUAGE_MODULES.items():
        for text in mod.SELF_TESTS["good"]:
            assert lint_text(text, code) == [], (code, text, lint_text(text, code))
        for text, want in mod.SELF_TESTS["bad"]:
            found = {(lvl, r) for _, lvl, r, _, _ in lint_text(text, code)}
            assert set(want) <= found, (code, text, set(want) - found, found)
    print("self-test OK")


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):  # a pipe on Windows is not UTF-8
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Check a text against the Teklingo plain-language rules.")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--lang", choices=tuple(WORD_CHECKS), help="language of the files (default: guessed from the path)")
    ap.add_argument("--legal", action="store_true", help="flag accusation and verdict wording for review (warnings only)")
    ap.add_argument("--errors-only", action="store_true", help="show errors only, not warnings")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if not args.files:
        ap.error("give at least one file")
    paths = []
    for name in args.files:  # PowerShell does not expand course/fr/*.md
        found = sorted(glob.glob(name)) if glob.has_magic(name) and not Path(name).exists() else [name]
        paths += [Path(p) for p in found] or [Path(name)]
    errors = warnings = 0
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8-sig")
        except OSError as e:
            print(f"{path}: cannot read: {e.strerror}", file=sys.stderr)
            return 2
        lang = args.lang or guess_lang(path)
        for n, level, rule, msg, ex in lint_text(text, lang, legal=args.legal):
            if level == "warning":
                warnings += 1
                if args.errors_only:
                    continue
            else:
                errors += 1
            print(f"{path}:{n}: {level}: rule {rule}: {msg}: {ex}")
    # In the language given with --lang. Without it, the files can be in several languages: English.
    summary = SUMMARY_MESSAGES.get(args.lang, SUMMARY_MESSAGES["en"]) if args.lang else SUMMARY_MESSAGES["en"]
    print(summary.format(errors=errors, warnings=warnings), file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
