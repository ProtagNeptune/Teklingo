"""Galician (Galego Claro) language module for the Teklingo linter.

The rules are in rules/GALEGO-CLARO.md. The word lists and typography follow
that file, based on the RAG/ILG Normas ortográficas e morfolóxicas do idioma
galego (NOMIG), the Xunta de Galicia's Decálogo de escritura clara, Guía para
simplificar as mensaxes dirixidas á cidadanía and Manual de linguaxe
administrativa, and the Universidade da Coruña SNL Criterios para o uso da
lingua and Sobre a calidade da nosa lingua.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "gl"
RULES_FILENAME = "GALEGO-CLARO"

WORDS = [
    (
        "4",
        r"(?:tería|terían|habería|haberían)\s+(?:(?:xa|tamén|non)\s+)?(?:sido\s+)?(?!sido(?!\w))"
        r"(?:\w+(?:ad[oa]s?|id[oa]s?)|feit[oa]s?|dit[oa]s?|escrit[oa]s?|vist[oa]s?"
        r"|abert[oa]s?|cubert[oa]s?|mort[oa]s?|post[oa]s?|rot[oa]s?|volt[oa]s?|resolt[oa]s?)"
        r"|segundo\s+algunhas\s+informacións|segundo\s+fontes\s+non\s+confirmadas"
        r"|dise\s+que|ao\s+parecer|presuntamente|supostamente",
        "comprobe se é un rumor e cite a fonte",
    ),
    (
        "6",
        r"confes(?:ar|ou|aron|aba|aban)|admit(?:iu|iron)"
        r"|recoñec(?:eu|eron)\s+(?:o\s+erro|a\s+culpa|que\s+errou)"
        r"|pretend(?:eu|eron|endo)\s+que"
        r"|presum(?:iu|iron)|gab(?:ouse|áronse|arse)"
        r"|fracas(?:ar|a|an|ou|aron|ad[oa]s?)|xiro\s+de\s+180\s+graos",
        "comprobe se o verbo expresa un xuízo",
    ),
    (
        "7",
        r"mentir(?:a|as)|traizón(?:s)?|escándalo(?:s)?|desastr(?:e|es)"
        r"|vergoñent[oa]s?|vergoños[oa]s?|mal\s+chamad[oa]s?|supost[oa]s?"
        r"|por\s+fin|finalmente"
        r"|só(?=\s+(?:(?:o|a|os|as|un|unha)\s+)?\d)"
        r"|malia|a\s+pesar\s+de|masiv[oa]s?|espectacular(?:es)?",
        "comprobe se a palabra expresa un xuízo",
    ),
    (
        "8",
        r"utiliz\w*|proced(?:er|eu|eron|erá|erán)\s+a"
        r"|lev(?:ar|ou|aron|ará|arán)\s+a\s+cabo|realizar\s+a\s+tramitación"
        r"|aproximadamente|co\s+fin\s+de|coa\s+finalidade\s+de|co\s+obxectivo\s+de"
        r"|de\s+conformidade\s+con|posteriormente"
        r"|significativ[oa]s?|robust[oa]s?|crucia(?:l|is)"
        r"|cómpre\s+salientar\s+que|cabe\s+sinalar\s+que"
        r"|emolumento(?:s)?|coadxuvar|expiración|conspicu[oa]s?",
        "busque unha palabra de uso común",
    ),
    (
        "15",
        r"(?:ten|teñen|tiña|tiñan)\s+(?:aprobado|adoptado|publicado|asinado|construído"
        r"|anunciado|presentado|recibido|enviado|reducido|baixado|subido|pechado|aberto|decidido)"
        r"|(?:he|has|ha|hemos|han|había|habían)\s+(?!(?:sentido|partido|pedido|contido|estado"
        r"|pasado|resultado|coidado|mercado|empregado|delegado|deputado|avogado|xurado"
        r"|certificado|comunicado|tratado|mandato|grado|lado)\b)"
        r"(?:\w+(?:ado|ido)|feito|dito|escrito|visto|aberto|posto|roto|morto|resolto)",
        "tempo composto: use o pretérito de indicativo ou o antepretérito (aprobou, aprobara)",
    ),
    (
        "17",
        r"ti|te|che|teu(?:s)?|túa(?:s)?|contigo"
        r"|prégase|prégolle|v\.\s*i\.|excmo\.?|excma\.?|ilmo\.?|ilma\.?"
        r"|os\s+solicitantes\s+(?:están\s+obrigados|deberán)"
        r"|o\s+interesado\s+deberá|as\s+persoas\s+interesadas\s+deberán",
        "trate de vostede a persoa lectora e evite fórmulas impersoais ou arcaicas",
    ),
]

ABBREVIATIONS = r"[pP]\.\s*ex\.|[eE]tc\.|[cC]fr?\.|[iI]\.\s*e\.|[eE]\.\s*g\."

MONTHS = (
    "xaneiro|febreiro|marzo|abril|maio|xuño|xullo|agosto|setembro|outubro|novembro|decembro"
)

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\s+de\s+(?:" + MONTHS + r")\s+de\s+\d{4}\b",
]

MESSAGES = (
    "substitúa o punto e coma por un punto",
    "guión ou raia usado como signo de puntuación",
    "escriba a expresión enteira",
    "use AAAA-MM-DD para unha data exacta",
)

RANGE_MESSAGE = "escriba o intervalo enteiro, por exemplo «de 2020 a 2024»"
ITALIC_NOTE = " (en cursiva. Ignore o aviso se é un título)"

TYPOGRAPHY = {
    "quotes": "«»",
    "quote_message": "use comiñas angulares «…» para as citas de primeiro nivel",
    "quote_space_message": "retire os espazos dentro das comiñas",
    "decimal_message": "use a coma para os decimais",
    "group_message": (
        "nas cantidades de cinco cifras ou máis, separe os milleiros cun espazo "
        "inseparable (40 000). Se é un decimal, use a coma"
    ),
    "group_min_digits": 5,
    "four_digits_message": "escriba sen separador as cantidades de catro cifras (5000)",
    "percent_message": "comprobe o espazo inseparable antes de %",
    "spelling": [
        (r"esto|eso|aquelo", "use as formas normativas «isto», «iso» ou «aquilo»"),
        (r"alomenos", "escriba «polo menos», «cando menos» ou «ao menos»"),
        (r"entonces", "escriba «entón»"),
        (r"o\s+porcentaxe", "«porcentaxe» é feminino: escriba «a porcentaxe»"),
        (r"\w*[áéíóú]\w*mente", "os adverbios en -mente non levan acento gráfico en galego"),
    ],
    "reference": (
        r"sección(?:s)?|artigos?|apartados?|parágrafos?|capítulos?|puntos?"
        r"|regras?|lección(?:s)?|versión(?:s)?|anexos?|táboas?|cadros?"
        r"|figuras?|códigos?|páxinas?"
    ),
    "quantity": r"euros?|dólares?|millón(?:s)?|milleiros?|prazas?|vivendas?|persoas?|empregos?|habitantes?",
}

QUOTE_PAIRS = {"«": "»", "“": "”"}

OPENING_MARKS = re.compile(r"[¿¡]")
ACRONYM_PLURAL = re.compile(r"(?<![\w'’])[A-ZÁÉÍÓÚÑ]{2,}['’]s(?![\w'’])")
STRAIGHT_APOSTROPHE = re.compile(r"(?<![A-ZÁÉÍÓÚÑ]{2})\b\w+'\w+")
INITIAL_CLITIC = re.compile(r"(?:^|(?<=[.!?]\s))(?:Me|Te|Che|Lle|Lles)\s+[a-záéíóúñ]+")
BAD_ENCLISIS = re.compile(
    r"(?<![\w-])(?:(?:non|nunca|ninguén)\s+(?:trátase|pódese|fálase|aprobarase"
    r"|presentarase|publicarase|aprobouse|presentouse|publicouse|inaugurouse"
    r"|coñécese|atoparase|atopouse|mantense)"
    r"|que\s+(?:trátase|pódese|fálase|asinouse|aprobouse|publicouse|presentouse"
    r"|concretouse|construíuse|realízase|recóllese|enténdese))(?![\w'’])",
    re.I,
)


def extra_checks(line, prose, add):
    for m in OPENING_MARKS.finditer(prose):
        add(
            "warning",
            "20",
            "os signos de apertura ¿ e ¡ non son obrigatorios en galego: comprobe se cómpre evitar ambigüidade",
            prose,
            m,
        )
    for m in ACRONYM_PLURAL.finditer(prose):
        add(
            "warning",
            "20",
            "as siglas son invariables en plural en galego (as ONG, non as ONG’s)",
            prose,
            m,
        )
    for m in STRAIGHT_APOSTROPHE.finditer(prose):
        if not ACRONYM_PLURAL.fullmatch(m.group()):
            add(
                "warning",
                "20",
                "en galego non se usa apóstrofo nas contraccións correntes; para títulos use o apóstrofo tipográfico (’)",
                prose,
                m,
            )
    for m in INITIAL_CLITIC.finditer(prose):
        add(
            "warning",
            "19",
            "non inicie unha frase cun pronome átono: coloque o pronome despois do verbo",
            prose,
            m,
        )
    for m in BAD_ENCLISIS.finditer(prose):
        add(
            "warning",
            "19",
            "coloque o pronome átono antes do verbo tras negación ou conxunción subordinante",
            prose,
            m,
        )


NB = "\u00a0"

SELF_TESTS = {
    "good": [
        # Plain facts, ISO dates, 5+ digit grouping with NBSP, 4 digits ungrouped, NBSP before %.
        "O Parlamento aprobou a lei o 2024-03-12. O plan abrangue 40" + NB + "000 vivendas e 5000 prazas. "
        "A taxa foi do 1,9" + NB + "%.",
        # Section, table, code and year numbers are not decimals or grouped thousands.
        "A sección 4.3 e a táboa 1.2 indican a fonte. O código 5000 aparece na páxina 1423 no ano 2024.",
        # Units next to words and numbers.
        "O saco pesa 1,5 kg e a estrada mide 10 km. O orzamento foi de 2,1 millóns de euros.",
        # Valid uncertainty that a source states stays (rule 5).
        "Segundo o informe, o plan podería custar máis. A obra pode atrasarse se chove.",
        # Direct quotes: no word check inside quotes (including wrapped and nested quotes).
        "O ministro dixo: «Fracasamos; foi un desastre e utilizamos 1.9 %, etc.».",
        "O texto di «A etiqueta “Estado ‘Cumprida’” aparece na táboa».",
        "O informe cita «Malia o atraso;\nnon acadamos o obxectivo».",
        # Galician letters, diacritics, enclisis/proclisis, unaccented -mente, invariable acronyms, title apostrophe.
        "Cómpre revisar isto facilmente. Non se publicou ningunha queixa das ONG na lingüística galega. "
        "Falou o autor d’O lapis do carpinteiro. Que di o informe? O prazo está aberto!",
        # Valid address with vostede, valid non-compound "ten" / "había".
        "Precisa unha conta gratuíta. Esta proposta ten sentido e había un partido na praza.",
    ],
    "bad": [
        (
            "O ministro tería recibido o informe; admitiu o desastre. O concello ten aprobado o plan. "
            "Ti podes utilizar o formulario. A taxa foi do 1.9" + NB + "%, p. ex. o 12 de marzo de 2024.",
            [
                ("warning", "4"),
                ("error", "16"),
                ("warning", "6"),
                ("warning", "7"),
                ("warning", "15"),
                ("warning", "17"),
                ("warning", "8"),
                ("error", "20"),
                ("warning", "18"),
            ],
        ),
        (
            "¿Que di o informe? ¡O prazo está aberto!",
            [("warning", "20")],
        ),
        (
            "O saco pesa 1.5 kg.",
            [("error", "20")],
        ),
        (
            "O gasto foi de 40.000 euros, 40000 prazas, 40 000 persoas, 5.000 euros e 30% do total.",
            [("warning", "20")],
        ),
        (
            "O informe di \"si\" e « non ».",
            [("warning", "20")],
        ),
        (
            "Esto cambiou fácilmente. Alomenos entonces o porcentaxe subiu nas ONG's e d'O libro.",
            [("warning", "20")],
        ),
        (
            "Lle comunicou a decisión. Non aprobouse o acordo que asinouse en 2024.",
            [("warning", "19")],
        ),
        (
            "O director gabouse, presuntamente, e o goberno procedeu a revisar só 30" + NB + "000 casos, cfr. 2020–2024.",
            [
                ("warning", "4"),
                ("warning", "6"),
                ("warning", "8"),
                ("warning", "7"),
                ("error", "16"),
                ("warning", "16"),
            ],
        ),
        (
            "Os solicitantes están obrigados a enviar o texto — antes do 12/03/2024, etc.",
            [
                ("warning", "17"),
                ("error", "16"),
                ("warning", "18"),
            ],
        ),
        (
            " ".join(["palabra"] * 28) + ".",
            [("warning", "13")],
        ),
    ],
}
