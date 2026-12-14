"""Shqipe e qartë (sq): standard written Albanian.

The word lists and checks follow rules/SHQIPE-E-QARTE.md. The sources are the
Albanian Directorate of Free Legal Aid communication guide (Udhëzues për
ofruesit e shërbimit të ndihmës juridike parësore, 2024), standard Albanian
orthography (gjuha standarde shqipe), Fjalorthi (based on Fjalor i Gjuhës
Shqipe, ASHSH, 2006), and INSTAT / official Albanian public portals. See
.handoff/sq.md.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "sq"
RULES_FILENAME = "SHQIPE-E-QARTE"

LEGAL_REVIEW = (
    ("akuzohet për", "u dënua për", "fajtor për", "fajtore për"),
    "Kontrolloni burimin, përgjigjen dhe fazën e procedurës.",
)

MID_SENTENCE = r"(?<=[^\s.!?:]\s)"  # a capital letter that does not start a sentence

WORDS = [
    # Rule 4: hearsay and admirative mood (mënyra habitore) used for unverified claims.
    ("4", r"sipas\s+zërave|sipas\s+burimeve\s+jozyrtare|nga\s+burime\s+jozyrtare"
          r"|thuhet\s+se|flitet\s+se|përflitet\s+se|me\s+sa\s+thuhet|me\s+sa\s+flitet"
          r"|gjoja|kinse|dyshohet\s+se"
          r"|pask(?:a|an|e|am|emi|eni|ësh|ëshin)|qenk(?:a|an|e|am|emi|eni|ësh|ëshin)"
          r"|bëk(?:a|an|ësh|ëshin)|thënk(?:a|an|ësh|ëshin)|marrk(?:a|an|ësh|ëshin)",
     "kontrolloni nëse është thashethem ose mënyrë habitore: emërtoni burimin ose lëreni jashtë"),
    # Rule 6: verbs that judge. "pranoi se" avoids flagging neutral "pranoi kërkesën".
    ("6", r"pretendo(?:i|n|jnë|nte|nin|va|ve|uam|uat|uar)"
          r"|prano(?:i|n|jnë|nte|nin|uar)(?=\s+se|\s+gabimin|\s+fajin)"
          r"|u\s+mburr\w*|mburr(?:et|en|ej|eshin)"
          r"|dështo(?:i|n|jnë|nte|nin|va|ve|uam|uat|uar)|dështim\w*"
          r"|kthesë\s+180\s+gradë",
     "kontrolloni nëse folja gjykon: përdorni “tha”, “nuk e arriti objektivin” ose “ndryshoi qëndrim”"),
    # Rule 7: words that judge. "vetëm" only before a figure.
    ("7", r"gënjesht\w*|gënje(?:u|n|jnë|nte|nin|r)|tradhti\w*|tradhto\w*"
          r"|skandal\w*|katastrof\w*|fiasko\w*|turpsh[eë]m|turpshme"
          r"|ashtuquajtur\w*|më\s+në\s+fund"
          r"|vetëm(?=\s+(?:rreth\s+|afro\s+|deri\s+në\s+)?\d)"
          r"|pavarësisht|masiv[eë]?|dramatik[eë]?|spektakolar[eë]?|rekord\w*",
     "kontrolloni nëse fjala gjykon: jepni shifrën ose faktin"),
    # Rule 8: formal, bureaucratic, jargon and filler expressions.
    ("8", r"implemento\w*|implementim\w*|përafërsisht|me\s+qëllim\s+që\s+të|në\s+mënyrë\s+pasuese"
          r"|ezaurim\w*|kompetencë\s+lëndore|krye(?:j|n|jnë|u|m|t|r)\s+zbatimin"
          r"|realizo(?:j|n|jnë|i|uam|uat|uar)\s+(?:një\s+)?(?:analizë|kontroll|vlerësim|rishikim)"
          r"|domethënës[eë]?|thelbësor[eë]?|gjithëpërfshirës[eë]?"
          r"|vlen\s+të\s+(?:përmendet|theksohet|vihet\s+re)|duhet\s+theksuar\s+se"
          r"|në\s+kuadër\s+të|lidhur\s+me\s+këtë\s+çështje",
     "përdorni një fjalë ose shprehje të përditshme"),
    # Rule 17: informal "ti" forms and bureaucratic impersonal formulas.
    ("17", r"ti\s+(?:je|ke|mund|duhet|shkruan|lexon|dërgon|bën|do|flet|merr)"
           r"|ty|tënd|tënde|yt|jote"
           r"|(?:aplikantët|përdoruesit|qytetarët|kërkuesit|palët)\s+(?:janë\s+të\s+detyruar|janë\s+të\s+detyruara)"
           r"|kërkohet\s+që\s+(?:aplikanti|përdoruesi|qytetari)|luteni\s+të",
     "drejtojuni lexuesit drejtpërdrejt me “ju” me shkronjë të vogël (“ju nevojitet”, “dërgoni”)"),
    # Rule 19: short pronouns with missing apostrophe, wrong apostrophe in "ta", and contracted "s'".
    ("19", r"(?:për|do|mund|duhet)\s+(?:ti|tu|tia|tiu|tua|tju|tjua)(?=\s+[a-zçë]{2,})",
     "përdorni apostrofin tipografik te trajtat e shkurtra: “t’i”, “t’u”, “t’ia”, “t’iu”, “t’ua”, “t’ju”, “t’jua”"),
    ("19", r"t['’]a",
     "shkruani “ta” (të + e) njësh pa apostrof (“për ta kuptuar”)"),
    ("19", r"s['’](?:ka|është|janë|mund|duhet|bën|di|kam|keni|kemi)",
     "përdorni pjesëzën e plotë “nuk” në vend të “s’”"),
]

# Rule 16: always errors. Case-sensitive. "nr." and "dr." are intentionally excluded.
ABBREVIATIONS = (r"[pP]\.\s*sh\.|[pP]sh\.|[dD]\.\s*m\.\s*th\.|[dD]mth\.|[eE]tj\.|[eE]\s+tj\.|[kK]hs\."
                 r"|[eE]\.g\.|[iI]\.e\.|[eE]tc\.")

MONTHS = "janar|shkurt|mars|prill|maj|qershor|korrik|gusht|shtator|tetor|nëntor|dhjetor"

DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\s+(?:" + MONTHS + r")\s+\d{4}\b",
]

MESSAGES = (
    "pikëpresje: shkruani dy fjali",
    "vizë e përdorur si shenjë pikësimi: shkruani dy fjali",
    "shkurtesë: shkruani shprehjen e plotë, për shembull “për shembull” ose “domethënë”",
    "datë e saktë: përdorni formatin VVVV-MM-DD",
)
RANGE_MESSAGE = "interval: shkruani “nga 2020 deri në 2024”"
ITALIC_NOTE = " (në shkrim të pjerrët: shpërfilleni nëse është titull)"
SENTENCE_MESSAGE = "{count} fjalë: ndajeni fjalinë, përveç kur saktësia e kërkon"  # rule 13
SUMMARY_MESSAGE = "Gabime: {errors}. Paralajmërime: {warnings}. Një numërim nuk është vendim."

TYPOGRAPHY = {
    "quotes": "“”",
    "quote_message": "përdorni thonjëza të dyfishta lart “…” për citimet e nivelit të parë",
    "quote_space_message": "hiqni hapësirat brenda thonjëzave",
    "decimal_message": "përdorni presje për numrat dhjetorë (1,9)",
    "group_message": "te numrat me pesë shifra e lart ndani mijëshet me hapësirë të pandashme (40 000), jo me pikë apo hapësirë të zakonshme. Për dhjetorët përdorni presje",
    "group_min_digits": 5,
    "percent_message": "vendosni një hapësirë të pandashme para % (32 %)",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_after": r"or[eë]s?",
    "time_before": r"or(?:a|ën|ës)",
    "time_from": r"nga",
    "time_to": r"deri(?:\s+në)?",
    "spelling": [
        # Straight apostrophe in Albanian contractions.
        (r"(?:t|ç|m|s)'(?:i|u|ia|iu|ua|ju|jua|është|bëhet|ka)",
         "përdorni apostrofin tipografik (’): t’i, t’u, t’ia, t’iu, t’ua, t’ju, ç’është"),
        # Common hypercorrections with ç or ë (Fjalor i Gjuhës Shqipe, ASHSH 2006).
        (r"proçedur\w*|proçes\w*|proçedim\w*|cëno\w*|cënu\w*|cënim\w*",
         "kontrolloni drejtshkrimin standard: “procedurë”, “proces”, “procedim”, “cenoj”"),
        # "për qind" is two words; "përqindje" is one word.
        (r"përqind|perqind",
         "shkruani “për qind” në dy fjalë (emri është “përqindje”)"),
        # Missing ç or ë in unmistakable standard Albanian words.
        (r"ceshtj\w*|cfare|cdo|cmim\w*|pervec|përvec|vecant\w*|perseri|sherbim\w*"
         r"|pergjigj\w*|nderkohe|keshill\w*|qeverise|shqiperi\w*|veshtir\w*|shendet\w*"
         r"|perpjekj\w*|perfshir\w*|nepermjet|kerkes\w*|kerko(?:n|i|jne|nte|nin)"
         r"|te\s+dhena\w*|te\s+reja|te\s+tjera|per\s+te",
         "kontrolloni shkronjat “ë” dhe “ç” sipas drejtshkrimit standard"),
    ],
    "reference": r"nen(?:i|in|it|et|eve)?|pik(?:a|ën|ës|at|ave)?|paragraf(?:i|in|it|et)?|kapitull(?:i|in|it)?"
                 r"|kreu(?:n|t)?|seksion(?:i|in|it)?|rregull(?:i|in|it|at)?|mësim(?:i|in|it)?"
                 r"|version(?:i|in|it)?|shtojc(?:a|ën|ës)?|tabel(?:a|ën|ës)?|figur(?:a|ën|ës)?"
                 r"|ligj(?:i|in|it)?|nr\.|faq(?:ja|en|es)?|f\.|§",
    "list_join": r"e|dhe|ose",  # a reference word covers a list: 2.1 e 2.2
    "quantity": r"euro\w*|lek[eë]\w*|dollar[eë]\w*|milion[eë]?\w*|miliard[eë]?\w*"
                r"|për\s+qind|pikë\s+përqindjeje|banesa\w*|persona\w*|ton\w*|metra\w*",
}

# Wrapped “…” quotes across lines of a paragraph.
QUOTE_PAIRS = {"“": "”"}

# Case-sensitive checks run in extra_checks.
CAP_JU = re.compile(MID_SENTENCE + r"(?:Ju|Juaj|Juve|Tuaj(?:a|ve)?)(?![\w’'])")
ACRONYM_NO_HYPHEN = re.compile(
    r"(?<![\w-])(?:BE|NATO|OKB|OSBE|PBB|TVSH|SHBA|BQE)(?:ja|së|se|s|n|t|të|ve)(?![\w-])"
)
# Lowercase-only missing ë on common verbs (avoids flagging foreign names like Jane/Kane).
MISSING_E_LOWER = re.compile(r"(?<![\w-])(?:eshte|jane|kane|behet|bere)(?![\w’'])")


def extra_checks(line, prose, add):
    for m in CAP_JU.finditer(prose):
        add("warning", "17", "shkruani “ju” dhe “juaj” me shkronjë të vogël kur i drejtoheni lexuesit", prose, m)
    for m in ACRONYM_NO_HYPHEN.finditer(prose):
        add("warning", "19", "ndani mbaresën rasore të shkurtimit me vizë lidhëse: “BE-ja”, “BE-së”, “NATO-s”", prose, m)
    for m in MISSING_E_LOWER.finditer(prose):
        add("warning", "20", "kontrolloni shkronjën “ë”: “është”, “janë”, “kanë”, “bëhet”, “bërë”", prose, m)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Zyra punon nga 8.00 deri në 16.00 dhe mbyllet në orën 16.30.',
        # Rules 14, 15, 17, 18: active voice, simple past, present, lowercase ju, ISO date.
        "Këshilli miratoi planin më 2024-03-12. Plani vendos një objektiv prej 32" + NB + "%. Ju nevojitet një llogari falas.",
        "Dërgoni formularin para afatit. Kontrolloni të dhënat tuaja. Ju keni të drejtë të merrni përgjigje.",
        # Quotations: no word check inside quotes, nested quotes, wrapped quotes.
        "Ministri tha: “Gjoja paska qenë një skandal; u ndërtuan vetëm 3%, p.sh. në qytet.”",
        "Raporti tregon: “Gjendja ‘I përmbushur’ ka 5 premtime, dhe 2 janë ‘Në proces’.”",
        "Njoftimi thotë: “Plani është gati.\nKëshilli miratoi masën në maj.” Mbledhja mbahet më 2025-06-02.",
        # Valid uncertainty that a source states (rule 5).
        "Sipas raportit, plani mund të kushtojë më shumë. Qeveria mund ta zgjerojë masën në vitin 2027.",
        "Sipas zyrës së statistikave, çmimet u rritën me rreth 10" + NB + "%. Zyra pranoi kërkesën më 2025-02-10.",
        # Units next to words, money, 4- and 5-digit numbers, times.
        "Rruga është e gjatë 12,5" + NB + "km. Pakoja peshon 1,5" + NB + "kg. Bashkia shpenzoi 40" + NB + "000 euro dhe 5000 lekë.",
        "Mbledhja nis në orën 11.00. Buxheti është 2 miliardë euro. Norma u rrit me 0,25 pikë përqindjeje.",
        "Biblioteka është e hapur nga ora 8.30 deri në 16.30. Bileta kushton 2,50 euro.",
        # Years, written ranges, section/table/law numbers, titles.
        "Në vitin 2024 bashkia hapi 2 shkolla. Nga viti 2020 deri në vitin 2024 numri i nxënësve u rrit.",
        "Shihni pikën 6.5 dhe tabelën 1.2. Versioni 2.0 shpjegohet te neni 4.3 i ligjit nr. 7895.",
        "Vendimi nr. 12035 vlen për të gjitha sallat e qendrës.",
        "Raportin e shkroi dr. Ana Hoxha. Vendimi i BE-së dhe i NATO-s vlen për vendet anëtare.",
        # Albanian letters ë and ç, typographic apostrophe, short pronouns, ta, për qind.
        "Çështja shqyrtohet me procedurë të rregullt, përveç rasteve të veçanta, për t’i ndihmuar dhe për ta kuptuar. Rritja ishte 5 për qind.",
        "Drejtoria punon për t’u siguruar dhe për t’ua lehtësuar punën qytetarëve. Ç’është ky dokument?",
        "Për t’iu përgjigjur pyetjeve, punonjësja hapi një fletore të re.",
        # Neutral "vetëm" not before a figure; foreign surname Jane/Kane not flagged.
        "Vetëm emrat zyrtarë mbeten në listë. Raportin e hartoi Jane Smith.",
    ],
    "bad": [
        ("Ministri paska marrë raportin. Thuhet se plani qenka shtyrë.", [("warning", "4")]),
        ("Drejtori gjoja fshehu humbjet, sipas burimeve jozyrtare.", [("warning", "4")]),
        ("Ministri pretendoi se buxheti ishte i saktë dhe pranoi se gaboi.", [("warning", "6")]),
        ("Kompania u mburr me fitimet, por qeveria dështoi dhe bëri kthesë 180 gradë.", [("warning", "6")]),
        ("Ky ishte një skandal dhe katastrofë. Më në fund u ndërtuan vetëm 30" + NB + "000 banesa.", [("warning", "7")]),
        ("Pavarësisht vonesës, rritja ishte masive dhe dramatike.", [("warning", "7")]),
        ("Qeveria do të implementojë planin përafërsisht me qëllim që të kryejë zbatimin e masës.", [("warning", "8")]),
        ("Vlen të përmendet se kjo është një rritje domethënëse pas ezaurimit të procedurave.", [("warning", "8")]),
        ("Aplikantët janë të detyruar të dorëzojnë formularin. Luteni të prisni.", [("warning", "17")]),
        ("Ti ke nevojë për dokumentin tënd.", [("warning", "17")]),
        ("Ju lutemi ta dërgoni formularin Tuaj.", [("warning", "17")]),
        ("Plani vlen për shkollat, p.sh. fillore, d.m.th. publike, etj.", [("error", "16")]),
        ("Khs. raportin e kaluar, e.g. pjesën e parë.", [("error", "16")]),
        ("Plani është gati; raporti pret.", [("error", "16")]),
        ("Plani — sipas ministrit — nis në qershor.", [("error", "16")]),
        ("Programi zgjati 2020–2024.", [("warning", "16")]),
        ("Mbledhja u mbajt më 12.03.2024, 12/03/2024 dhe 20 maj 2025.", [("warning", "18")]),
        ("Punonjësja hapi një fletore për tiu përgjigjur pyetjeve.", [("warning", "19")]),
        ("Kjo u bë për t’a kuptuar raportin.", [("warning", "19")]),
        ("Ai s’ka ardhur.", [("warning", "19")]),
        ("Vendimi i BEsë dhe NATOja u botuan dje.", [("warning", "19")]),
        ('Ministri tha "po". Këshilli shkroi «jo» dhe „ndoshta“.', [("warning", "20")]),
        ("Këshilli shkroi “ jo ”.", [("warning", "20")]),
        ("Norma ishte 1.9 %.", [("error", "20"), ("warning", "20")]),
        ("Rritja ishte 5%.", [("warning", "20")]),
        ("Pakoja peshon 1.5kg.", [("error", "20")]),
        ("Bashkia ka 40.000 banorë dhe 40 000 pemë dhe 40000 euro.", [("warning", "20")]),
        ("Kjo u bë për t'iu përgjigjur pyetjeve.", [("warning", "20")]),
        ("Proçedura cënon të drejtat e punonjësve.", [("warning", "20")]),
        ("Shpenzimet u rritën me 5 përqind.", [("warning", "20")]),
        ("Cfare ceshtje është kjo?", [("warning", "20")]),
        ("Ata jane përgjigjur.", [("warning", "20")]),
        # In italics (often a title), an error becomes a warning.
        ("Ministri *më në fund; gjoja* lexon raportin.", [("warning", "16"), ("warning", "7"), ("warning", "4")]),
    ],
}
