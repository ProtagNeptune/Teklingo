"""Jasna slovenščina (sl): standard written Slovenian.

The word lists and checks follow rules/JASNA-SLOVENSCINA.md. The sources are
the Statistical Office of the Republic of Slovenia style guide (Slogovnik,
stat.si/Slogovnik), Slovenski pravopis 2001 (fran.si/134/slovenski-pravopis),
Pravopis 8.0 (slovenski-pravopis.si), the Slovenian part of the EU
Interinstitutional Style Guide (style-guide.europa.eu/sl), the European
Commission's Pišimo jasno, and eUprava (e-uprava.gov.si). See .handoff/sl.md.

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "sl"
RULES_FILENAME = "JASNA-SLOVENSCINA"

LEGAL_REVIEW = (
    ("obtožen", "obtožena", "obsojen", "obsojena"),
    "Preverite vir, odziv in fazo postopka.",
)

MID_SENTENCE = r"(?<=[^\s.!?:]\s)(?<![.!?][«“”]\s)"

WORDS = [
    # Rule 4: hearsay. "naj bi" is a warning because it can also state an expectation.
    ("4", r"domnevn\w*|menda|baje|naj\s+bi"
          r"|govori\s+se(?:,\s*|\s+)da|šušlja\s+se(?:,\s*|\s+)da"
          r"|po\s+neuradnih\s+(?:informacijah|podatkih|virih)"
          r"|iz\s+neuradnih\s+virov|neuradno\s+se\s+(?:izve|govori)",
     "preverite, ali gre za govorico: navedite imenovani vir ali trditev izpustite"),
    # Rule 6: verbs that judge. "povedati", "navesti", "izjaviti" and "potrditi" are neutral.
    ("6", r"trd(?:i|ijo|il[aioe]?|iti|eč\w*)|zatrjuj\w*|zatrdi\w*"
          r"|prizna(?:l[aioe]?|ti|va(?:m|š|mo|te|jo)?|ta|sta)"
          r"|(?:po)?hvali(?:l[aioe]?|ti|jo)?\s+se|se\s+(?:(?:je|sta|so|bi|bo|bosta|bodo)\s+)?(?:po)?hvali(?:l[aioe]?|ti|jo)?|baha\w*"
          r"|dožive(?:l[aioe]?|ti)\s+(?:polom|neuspeh|poraz)"
          r"|doživlja\w*\s+(?:polom|neuspeh|poraz)|pogore(?:l[aioe]?|ti)"
          r"|popoln\s+zasuk|zasuk\s+za\s+180\s+stopinj",
     "preverite, ali glagol sodi: napišite »je povedal«, »ni dosegel cilja« ali »je spremenil stališče«"),
    # Rule 7: words that judge. "samo", "le", "komaj" only before a figure.
    # Avoid matching "izdaja" (edition); match "izdajstvo" / "izdajalec".
    ("7", r"laž(?:i|jo|mi|niv\w*)?|laga(?:l[aioe]?|ti)|lažn\w*"
          r"|izdajstv\w*|izdajal\w*|škandal\w*|afer\w*|katastrof\w*|polom\w*|fiask\w*"
          r"|sramot\w*|tako\s+imenovan\w*|končno"
          r"|(?:samo|le|komaj)(?=\s+(?:približno\s+|okoli\s+|okrog\s+|do\s+)?\d)"
          r"|kljub|množičn\w*|ogromn\w*|dramatičn\w*|spektakularn\w*|rekord\w*",
     "preverite, ali beseda sodi: navedite številko ali dejstvo"),
    # Rule 8: formal words, anglicisms, bureaucratic pairs and filler (SURS Slogovnik).
    ("8", r"aplicira\w*|priče(?:l[aioe]?|ti)|pričenj\w*|aproksimativn\w*|v\s+kolikor"
          r"|implementacij\w*|implementira\w*|evalvacij\w*|evalvira\w*|monitoring\w*|indikator\w*"
          r"|je\s+potrebno\s+\w+(?:ti|či)"
          r"|(?:spreje(?:ti|l[aioe]?)|sprejema\w*)\s+odločit\w*"
          r"|(?:poda(?:ti|l[aioe]?)|podaja\w*)\s+izjav\w*"
          r"|naknadno|le-t(?:a|e|i|o|ega|emu|em|im|ih|ima|imi)"
          r"|bistven\w*|ključn\w*|robustn\w*|celovit\w*"
          r"|vredno\s+je\s+omeniti|treba\s+je\s+poudariti|velja\s+izpostaviti",
     "uporabite vsakdanjo besedo ali krajši izraz"),
    # Rule 14: a possible passive participle followed by s strani and a complement.
    ("14", r"\w{3,}[nt][aoei]?(?:\s+za\s+\w+)?\s+s\s+strani(?=\s+\w)",
     "če zveza »s strani« uvaja vršilca, napišite poved v tvorniku"),
    # Rule 15: pluperfect. An imperfective past can describe a process or repeated action.
    ("15", r"(?:je|sta|so)\s+bil[aioe]?\s+(?:spreje|podpisa|objavi|odpr|zgradi|odloči|poveda|določi)l[aioe]?",
     "preverite predpreteklik in po potrebi uporabite preteklik (je sprejel, je podpisal)"),
    # Rule 17: impersonal bureaucratic formulas and informal "ti" forms.
    # Bare "ti" can be the plural demonstrative ("ti projekti"), so only match before 2sg verbs.
    ("17", r"vlagatelj(?:i)?\s+(?:je|so)\s+dolž(?:an|ni)|uporabnik(?:i)?\s+(?:je|so)\s+dolž(?:an|ni)"
           r"|prosimo,\s+da\s+(?:vlagatelj|uporabnik|bralec)\w*"
           r"|potrebno\s+je\s+(?:oddati|poslati|izpolniti|priložiti|predložiti)"
           r"|tvoj\w*|tebi|tebe|toboj"
           r"|ti\s+(?:si|imaš|potrebuješ|moraš|želiš|pišeš|bereš|delaš)",
     "bralca nagovorite neposredno z malim »vi« (»potrebujete«, »oddajte«)"),
    # Rule 19: common neuter dual agreement mistake (SURS Slogovnik).
    ("19", r"(?:dva|oba)\s+(?:četrtletj[ai]|let[ai]|mest[ai]|poročil[ai]|raziskovanj[ai]"
           r"|podjetj[ai]|ministrstv[ai]|območj[ai]|stanovanj[ai]|vprašanj[ai])",
     "v dvojini srednjega spola uporabite »dve« ali »obe« in končnico -i (dve četrtletji, obe raziskovanji)"),
]

# Rule 16: always errors. Case-sensitive. Does not match dr., prof., str., št., mio., mld.
ABBREVIATIONS = (
    r"[nN]pr\.|[tT]j\.|[iI]td\.|[iI]pd\.|[iI]tn\.|[oO]z\.|[tT]\.\s*i\.|[pP]rim\.|[gG]l\.|[iI]dr\."
    r"|[eE]\.g\.|[iI]\.e\.|[eE]tc\."
)

MONTHS = (
    r"januarja|februarja|marca|aprila|maja|junija|julija|avgusta|septembra|oktobra|novembra|decembra"
    r"|januar|februar|marec|april|maj|junij|julij|avgust|september|oktober|november|december"
)

DATES = [
    r"\b\d{1,2}\.\s*\d{1,2}\.\s*\d{4}\b",
    r"\b\d{1,2}/\d{1,2}/\d{4}\b",
    r"\b\d{1,2}-\d{1,2}-\d{4}\b",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")\s+\d{4}\b",
    r"\b\d{1,2}\.\s*(?-i:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\.\s*\d{4}\b",
    r"\b\d{4}-(?:\d-\d{1,2}|\d{2}-\d)\b",
]

MESSAGES = (
    "podpičje: napišite dve povedi",
    "pomišljaj kot stavčno ločilo: napišite dve povedi",
    "okrajšava: napišite poln izraz, na primer »na primer« ali »to je«",
    "natančen datum: uporabite obliko LLLL-MM-DD",
)
RANGE_MESSAGE = "razpon: napišite »od leta 2020 do leta 2024«"
ITALIC_NOTE = " (ležeče: prezrite, če gre za naslov)"
SENTENCE_MESSAGE = "Število besed: {count}. Razdelite poved, razen če to zahteva natančnost"  # rule 13
SUMMARY_MESSAGE = "Napake: {errors}. Opozorila: {warnings}. Število ni sodba."

TYPOGRAPHY = {
    "quotes": "»«",
    "quote_message": "uporabite slovenska narekovaja »…« (v enem besedilu ohranite eno vrsto)",
    "quote_space_message": "odstranite presledke znotraj narekovajev",
    "decimal_message": "pri decimalnem številu uporabite vejico (1,9)",
    # This edition groups quantities from five digits. EU 6.5 starts at four.
    # SP 2001 § 255 and SURS Slogovnik allow dotted groups.
    "group_message": "tisočice od petih števk ločite z nedeljivim presledkom (40 000). Pri decimalnem številu uporabite vejico",
    "group_min_digits": 5,
    "four_digits_message": "v tej izdaji pišite štiriznamenkaste količine brez ločila (5000)",
    "percent_message": "pred znakom % napišite nedeljivi presledek (32 %)",
    # Clock times (H.MM, HH.MM): a time word after or before them, or a range.
    "time_after": r"ur(?:a|i|ah|o|e)?",
    "time_before": r"ob|od|do",
    "time_to": r"do",
    "spelling": [
        (r"(?:med|z)\s+otroci", "v orodniku množine pišite »z otroki« ali »med otroki«"),
        (r"kadarkoli|kdorkoli|kjerkoli|čimprej(?!šnj)|čimbolj|čimveč|čimmanj",
         "prislovne zveze s »koli« in »čim« pišite narazen (kadar koli, čim prej)"),
        (r"[^\W\d_]+'[^\W\d_]+", "uporabite tipografski opuščaj (’)"),
    ],
    "reference": (
        r"poglavj\w*|oddel\w*|točk\w*|člen\w*|čl\.|odstav\w*|odst\.|pravil\w*|lekcij\w*|različic\w*"
        r"|prilog\w*|preglednic\w*|tabel\w*|slik\w*|sl\.|grafikon\w*|str\.|stran\w*|št\.|številk\w*"
        r"|oznak\w*|okenc\w*|koda|kodo|§"
    ),
    "list_join": r"in|ali",  # a reference word covers a list: 2.1 in 2.2
    "quantity": r"eur|evr\w*|dolar\w*|mio\.?|mld\.?|milijon\w*|milijard\w*|odstot\w*",
}

# Both »…« (primary) and „…“ (EU style guide) can wrap onto the next line.
QUOTE_PAIRS = {"»": "«", "„": "“”"}

# Case-sensitive and structural checks run in extra_checks (all warnings).
CAP_VI = re.compile(
    MID_SENTENCE + r"(?:Vi|Vas|Vam|Vami|Vaš(?:a|e|i|ega|emu|em|ih|im|ima|imi|o|oj)?)(?![\w’'])"
)
ISO_DOT = re.compile(r"\b\d{4}-\d{2}-\d{2}\.(?=\s+[a-zčšž])")
ACRONYM_NO_HYPHEN = re.compile(
    r"(?<![\w-])(?:SURS|BDP|DDV|EU|NATO|NIJZ|ECB|UN|ZDA|OECD|MNZ|MZZ|RS)(?:ja|ju|jem|a|u|om|em)(?![\w-])"
)
DECIMAL_PLURAL = re.compile(
    r"(?<![\w.,/-])\d+,\d+\s+(?:odstotkov|odstotke|odstotnih\s+točk|odstotni\s+točki)(?![\w])", re.I
)
UNIT_WITHOUT_NBSP = re.compile(r"(?<=\d)[ \t\u2009]*(?:km|cm|mm|m|kg|mg|g|t|l|ha|°C|EUR)(?![\w'’])")
ORDINAL_SUFFIX = re.compile(r"(?<![\w.,/-])\d{1,4}[-\u2011](?:ti|ta|to|tega|temu|tem|ga|gi|ge)\b")


def extra_checks(line, prose, add):
    for m in CAP_VI.finditer(prose):
        add("warning", "17", "v splošnem besedilu pišite »vi« in »vaš« z malo začetnico", prose, m)
    for m in ISO_DOT.finditer(prose):
        add("warning", "18", "za datumom ISO uporabite piko, kadar se z datumom konča poved", prose, m)
    for m in ACRONYM_NO_HYPHEN.finditer(prose):
        add("warning", "19", "pri sklanjanju kratic pred končnico pišite vezaj: »SURS-u«, »BDP-ja«, »EU-ja«", prose, m)
    for m in DECIMAL_PLURAL.finditer(prose):
        add("warning", "19", "za decimalnim številom uporabite rodilnik ednine: »0,4 odstotka«, »1,4 odstotne točke«", prose, m)
    for m in UNIT_WITHOUT_NBSP.finditer(prose):
        add("warning", "20", "med številko in mersko enoto uporabite nedeljivi presledek (1,5 kg, 7 °C)", prose, m)
    for m in ORDINAL_SUFFIX.finditer(prose):
        add("warning", "20", "vrstilni števnik s številko pišite s piko brez končnice: »4. četrtletje«, »21. stoletje«", prose, m)


NB = "\u00a0"
SELF_TESTS = {
    "good": [
        # Clock times, references in a list, codes and nested quotes (core options).
        'Uradne ure so od 8.00 do 15.00. Sestanek se začne ob 10.30.',
        'Direktor je rekel: »Poročilo je pripravljeno.« beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda beseda.',
        # Rules 14, 15, 17 and 18: active voice, perfective past, lowercase vi, ISO date.
        "Državni zbor je zakon sprejel 2024-03-12. Zakon določa cilj 32" + NB + "%. Potrebujete brezplačen račun.",
        "Oddajte svojo vlogo do roka. Ti projekti veljajo za vse občine. Preverite svoje podatke.",
        # Quotations: no word check inside quotes, nested quotes, wrapped quotes.
        "Minister je povedal: »Domnevno je to škandal; zgrajenih je bilo le 3%, npr. v mestu.«",
        "Poročilo navaja: »Status ›Izpolnjeno‹ ima 5 obljub, 2 pa sta ›V teku‹.«",
        "Sporočilo navaja: »Načrt je pripravljen.\nSvet je ukrep sprejel maja.« Seja je 2025-06-02.",
        # Valid uncertainty that a source states.
        "Po poročilu bi načrt lahko stal več. Vlada lahko ukrep razširi leta 2027.",
        "Minister je potrdil, da je poročilo točno. Po podatkih urada so se cene zvišale za približno 10" + NB + "%.",
        # Units next to words, money, 4- and 5-digit numbers, times, decimals with genitive singular.
        "Cesta je dolga 12,5" + NB + "km. Vreča tehta 1,5" + NB + "kg. Občina je porabila 40" + NB + "000 evrov in 5000 evrov.",
        "Temperatura je bila 7" + NB + "°C. Primanjkljaj je znašal 60" + NB + "mio." + NB + "EUR ali 0,4 odstotka BDP-ja.",
        "Seja se začne ob 8.15. Urad je odprt do 12.00.",
        "Od januarja do marca je občina sprejemala vloge za vrtec.",
        "Vhod je s strani, ki je obrnjena proti reki.",
        "Stopnja se je zvišala za 1,4 odstotne točke. Gre za 23-odstoten delež.",
        # Years, ranges written out, section and table numbers, academic titles.
        "Leta 2024 je občina odprla 2 šoli. Od leta 2020 do leta 2024 se je število učencev povečalo.",
        "Poglejte točko 6.5 in preglednico 1.2. Različica 2.0 je v poglavju 4.3. Člen 5.1 določa rok.",
        "Otroci so knjigo dobili pri okencu 12501. Vozovnica ima oznako 12501.",
        "Poročilo je pripravila dr. Ana Novak. Podatki SURS-a in EU-ja so na voljo na str. 1452.",
        # Slovenian letters (č, š, ž), dual/singular/plural, typographic apostrophe, "izdaja" (edition).
        "Ta izdaja navaja dve četrtletji, obe raziskovanji in pet zaključenih projektov. Čimprejšnji rok velja za šole.",
        "Med otroki so bile razlike majhne. Poročilo navaja ime D’Orsay. Prijavite se kadar koli.",
        # Capital "Vi" at sentence start is normal capitalisation.
        "Vi imate pravico do vpogleda v podatke. Vaša vloga je bila obdelana 2025-04-10.",
        "Svet je sporočil: »Proračun je sprejet.« Vaše predloge bomo obravnavali naslednji teden.",
    ],
    "bad": [
        ("Minister je domnevno prejel poročilo.", [("warning", "4")]),
        ("Minister naj bi poročilo prejel maja.", [("warning", "4")]),
        ("Govori se, da je direktor prikril izgubo.", [("warning", "4")]),
        ("Minister trdi, da je proračun točen.", [("warning", "6")]),
        ("Minister je priznal, da se je zmotil.", [("warning", "6")]),
        ("Podjetje se je hvalilo z dobičkom.", [("warning", "6")]),
        ("Vlada je doživela polom in naredila popoln zasuk.", [("warning", "6")]),
        ("To je škandal in katastrofa.", [("warning", "7")]),
        ("Zgrajenih je bilo le 3000 stanovanj.", [("warning", "7")]),
        ("Kljub zamudi je stranka končno objavila program.", [("warning", "7")]),
        ("Vlada bo naknadno pričela z implementacijo, v kolikor bo mogoče.", [("warning", "8")]),
        ("Je potrebno sprejeti odločitev o bistvenem vprašanju.", [("warning", "8")]),
        ("Zakon je bil sprejet s strani občinskega sveta.", [("warning", "14")]),
        ("Most je bil odprt za promet s strani občine.", [("warning", "14")]),
        ("Minister je bil sprejel poročilo.", [("warning", "15")]),
        ("Vlagatelj je dolžan oddati obrazec. Potrebno je oddati vlogo.", [("warning", "17")]),
        ("Pošlji svoj obrazec, ker tvoj zahtevek čaka.", [("warning", "17")]),
        ("Prosimo Vas, da preverite Vaš račun.", [("warning", "17")]),
        ("Načrt velja za šole, npr. osnovne, tj. javne, itd.", [("error", "16")]),
        ("Ukrep zajema ceste, mostove ipd. oz. parke in t. i. poti.", [("error", "16")]),
        ("Načrt je pripravljen; poročilo čaka.", [("error", "16")]),
        ("Načrt — po navedbah ministra — začne veljati junija.", [("error", "16")]),
        ("Program je trajal 2020–2024.", [("warning", "16")]),
        ("Seja je bila 12. 3. 2024 in 12/03/2024.", [("warning", "18")]),
        ("Most so odprli 20. maja 2025.", [("warning", "18")]),
        ("Zakon velja od 2024-03-12. leta.", [("warning", "18")]),
        ("V prvih dva četrtletja sta bila končana oba raziskovanji.", [("warning", "19")]),
        ("Podatki SURSu in BDPja so objavljeni.", [("warning", "19")]),
        ("Stopnja se je zvišala za 1,4 odstotnih točk in 0,4 odstotkov.", [("warning", "19")]),
        ('Minister je rekel "da".', [("warning", "20")]),
        ("Svet je odgovoril „ne“.", [("warning", "20")]),
        ("Svet je odgovoril » ne «.", [("warning", "20")]),
        ("Stopnja znaša 1.9 %.", [("error", "20"), ("warning", "20")]),
        ("Rast znaša 5%.", [("warning", "20")]),
        ("Vreča tehta 1.5kg.", [("error", "20"), ("warning", "20")]),
        ("Cesta je dolga 12,5 km.", [("warning", "20")]),
        ("Temperatura je bila 7°C.", [("warning", "20")]),
        ("Vrv je dolga 7m.", [("warning", "20")]),
        ("Občina ima 40.000 prebivalcev.", [("warning", "20")]),
        ("Občina ima 40 000 dreves.", [("warning", "20")]),
        ("Občina ima 40000 dreves.", [("warning", "20")]),
        ("Občina ima 5" + NB + "000 dreves.", [("warning", "20")]),
        ("Med otroci so razlike.", [("warning", "20")]),
        ("Prijavite se kadarkoli.", [("warning", "20")]),
        ("Pridite čimprej.", [("warning", "20")]),
        ("Poročilo navaja ime D'Orsay.", [("warning", "20")]),
        ("Prihodki so v 4-tem četrtletju narasli.", [("warning", "20")]),
        # In italics (often a title), an error becomes a warning.
        ("Minister *končno; domnevno* bere poročilo.", [("warning", "16"), ("warning", "7"), ("warning", "4")]),
    ],
}
