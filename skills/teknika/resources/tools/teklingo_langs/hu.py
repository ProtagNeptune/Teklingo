"""Közérthető magyar (hu): Hungarian as written in Hungary.

The word lists follow rules/KOZERTHETO-MAGYAR.md. The formal words come from
the plain-word dictionary (annex 3) and sections 4.1 to 4.7 of the Budapest
city hall handbook on plain writing (2025), the DÁP design system's page on
user-friendly writing (services.gov.hu) and the European Commission's
Hungarian booklet "A pontos fogalmazás művészete" (2015). The typography
follows the Hungarian Academy of Sciences' spelling rules, 12th edition
(AkH. 147, 257, 258, 274, 275, 291, 295, 298) and the Hungarian part of the
EU Interinstitutional Style Guide (10.1.11 quotes, 10.3 abbreviations and
units, 10.6.1 numbers, 10.6.2 dates). See SOURCES.md.

The per cent sign follows the number with no space (48%): the module sets
percent_attached. Section numbers end with a full stop (a 4.3. pont): the
module lists the section words in not_decimal_after.

MIT licence, like the rest of Teklingo.
"""
import re

CODE = "hu"
RULES_FILENAME = "KOZERTHETO-MAGYAR"

LEGAL_REVIEW = (
    ("vádat emeltek", "elítélték", "bűnösnek találták"),
    "Ellenőrizze a forrást, a választ és az eljárás szakaszát.",
)

# "végre" means "finally", but it is also the verbal prefix of "végrehajt"
# when it stands after the verb: "hajtotta végre" (carried out). Fixed-width
# look-behinds skip the forms of "hajt" before it.
NOT_AFTER_VERB = "".join(r"(?<!(?:hajt|visz|vitt|vigy)" + r"\w" * n + r"\s)" for n in range(7))

WORDS = [
    # Rule 4: hearsay.
    ("4", r"állítólag\w*|állítások szerint|értesülés\w*\s+szerint|úgy tudni|úgy hírlik|hírlik"
          r"|azt beszélik|a hírek szerint|nem hivatalos (?:információk|értesülések|források) szerint"
          r"|egyes források szerint|pletykák szerint|mint ismeretes",
     "ellenőrizze, nem szóbeszéd-e: adja meg a forrást, vagy hagyja ki az állítást"),
    # Rule 6: verbs that judge. "állít" is neutral when it means "to set up",
    # so it is matched only before "hogy" or after "azt".
    ("6", r"állít(?:ja|ják|otta|ották|ott|ottak)(?=,?\s+hogy)|azt\s+állít\w*"
          r"|bevall(?:otta|ották|ja|ják)|beism(?:erte|erték|eri|erik)|elismer(?:te|ték|i|ik)(?=,?\s+hogy)"
          r"|dicseked\w*|dicseksz\w*|kérked\w*|henceg\w*|kudarcot vall\w*|megbukott|megbuktak"
          r"|elbukott|elbuktak|csődöt mondott|elmulasztott\w*|pálfordulás\w*|hátraarc\w*",
     "ellenőrizze, nem ítélkezik-e az ige: „mondta”, „nem érte el a célt”, „megváltoztatta az álláspontját”"),
    # Rule 7: words that judge. "csak", "mindössze", "alig" and "csupán" only before a figure.
    ("7", r"hazugság\w*|hazud\w*|hazug\w*|árulás\w*|áruló\w*|botrány\w*|katasztróf(?!avédel)\w*"
          r"|katasztrofális\w*|szégyen\w*|gyalázat\w*|úgynevezett|kudarc\w*|fiaskó\w*"
          r"|" + NOT_AFTER_VERB + r"végre"
          r"|(?:csak|mindössze|alig|csupán)(?=\s+(?:körülbelül\s+)?\d)"
          r"|(?:ennek|annak) ellenére|dacára|hatalmas\w*|óriási\w*|masszív\w*|drámai\w*|drasztikus\w*"
          r"|látványos\w*|rekord\w*|gigantikus\w*|elképesztő\w*|brutális\w*|példátlan\w*",
     "ellenőrizze, nem ítélkezik-e a szó: adja meg a számot vagy a tényt"),
    # Rule 8: formal words and filler, from the Budapest dictionary, the DÁP page
    # and the EC booklet, and bloated noun phrases ("terpeszkedő szerkezet").
    ("8", r"amennyiben|abban az esetben, ha|annak érdekében|ennek érdekében|azon tény fényében"
          r"|egyszeri alkalommal|elektronikus úton|postai úton|érdeklődést mutat\w*|foganatosít\w*"
          r"|eszközöl\w*|jelen level\w*|kihangsúlyoz\w*|következésképpen|kritérium\w*|mindamellett"
          r"|mindazonáltal|\w+ hónap folyamán|a mai napon|mai nappal|ezúton|szignifikáns\w*"
          r"|tájékoztatást nyújt\w*|tekintetében|vonatkozásában|tekintettel arra|továbbá"
          r"|tudomására jut\w*|valamint|illetve|számára|vizsgálat tárgyává\w*|követően|megelőzően"
          r"|megtekint\w*|hozzávetőleg\w*|kulcsfontosságú\w*|átfogó\w*|robusztus\w*|megjegyzendő"
          r"|(?:érdemes|fontos) megjegyezni|esetén|hiányában|jelentős\w*"
          r"|javaslatot (?:tesz|tett|tesznek|tettek|tegyen)|hatást gyakorol\w*|ellenőrzést folytat\w*",
     "használjon köznapi szót vagy igét"),
    # Match some old passive forms by word to avoid flagging active verbs
    # such as "ültetik".
    ("14", r"\w+(?:ásra|ésre)\s+kerül\w*|kerül\w*\s+\w+(?:ásra|ésre)|kihirdettetik|közhírré tétetik"
           r"|által(?:a|uk)?",
     "nevezze meg, ki cselekedett, cselekvő igével. Ha nem tudni, írjon általános alanyt: „elfogadták”"),
    # Rule 17: the reader is addressed with "Ön", not with "te", and not in
    # the third person as "the applicant".
    ("17", r"te|téged|neked|veled|rólad|tőled|hozzád|nálad|általad|érted|benned|beléd|belőled|tiéd|tied",
     "magázza az olvasót: „Ön”, „Önnek”, vagy az ige harmadik személyű alakja"),
    ("17", r"(?:az igénylő\w*|a kérelmező\w*)\s+(?:[^\s.!?]+\s+){0,3}?kell\b|köteles\w*|kötelezett\w*|szíveskedj\w*"
           r"|felhívjuk (?:szíves )?figyelm\w*|tudomásulvétel\w*",
     "szóljon közvetlenül az olvasóhoz, magázva: „Be kell küldenie az űrlapot”"),
]

# Rule 16: always errors. Case-sensitive. "ti." (tudniillik) is left out,
# because "ti" is also a pronoun at the end of a sentence.
ABBREVIATIONS = r"[pP]l\.|[sS]tb\.|[iI]ll\.|[úÚ]n\.|[vV]ö\.|[kK]b\.|[lL]d\."

MONTHS = "január|február|március|április|május|június|július|augusztus|szeptember|október|november|december"
MONTHS_SHORT = r"jan|febr|márc|ápr|máj|jún|júl|aug|szept|okt|nov|dec"
DATES = [
    r"\b\d{4}\.\s*(?:(?:" + MONTHS + r")|(?:" + MONTHS_SHORT + r")\.)\s*\d{1,2}(?!\d)",  # 2024. március 12.
    r"\b\d{4}\.\s*(?-i:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\.\s*\d{1,2}(?!\d)",       # 2024. III. 12.
    r"\b\d{4}\.\s*\d{1,2}\.\s*\d{1,2}(?!\d)",                                            # 2024. 03. 12.
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",                                                  # 12/03/2024
]

MESSAGES = (
    "pontosvessző: írjon két mondatot",
    "gondolatjel írásjelként: írjon két mondatot",
    "rövidítés: írja ki, például „például”, „és így tovább” vagy „körülbelül”",
    "pontos dátum: használja az ÉÉÉÉ-HH-NN formát",
)
RANGE_MESSAGE = "időszak: írja ki, például „2020 és 2024 között” vagy „2020-tól 2024-ig”"
ITALIC_NOTE = " (dőlt betűs: hagyja figyelmen kívül, ha cím)"
SENTENCE_MESSAGE = "{count} szó: bontsa fel a mondatot, hacsak a pontosság nem kívánja így"  # rule 13
SUMMARY_MESSAGE = "Hibák: {errors}. Figyelmeztetések: {warnings}. A szám nem ítélet."

TYPOGRAPHY = {
    "quotes": "„”",
    "quote_message": "magyar idézőjelet használjon: „…”, az idézeten belül »…«",
    "quote_space_message": "az idézőjel belső oldalán ne legyen szóköz",
    "decimal_message": "tizedesvesszőt használjon: 1,9",
    # A section number ends with a full stop: a 4.3. pont is not a decimal.
    "not_decimal_after": r"\.\s+(?:pont\w*|alpont\w*|fejezet\w*|szakasz\w*|bekezdés\w*|táblázat\w*|ábr\w*|melléklet\w*|leck[ée]\w*|szabály\w*)",
    "group_message": "az öt- vagy többjegyű számot tagolja hármas csoportokra nem törő szóközzel (40 000)."
                     " Ha ez tizedes tört, használjon vesszőt",
    "group_min_digits": 5,
    "four_digits_message": "a négyjegyű számot folyó szövegben ne tagolja: 5000",
    "percent_message": "a százalékjel szóköz nélkül áll a szám után (48%, 10%-os), az Akadémia szabályzata szerint",
    "percent_attached": True,
    "spelling": [
        (r"'\d{2}", "hiányjelnek a nyomdai aposztrófot (’) használja: ’56"),
        (r"\w*[õûÕÛ]\w*", "magyar szóban ő és ű áll (nem õ és û), hacsak nem idegen név"),
    ],
    "reference": r"szakasz\w*|fejezet\w*|pont|pontja|pontban|cikk\w*|bekezdés\w*|lecke|leckében"
                 r"|szabály\w*|táblázat\w*|ábra|ábrán|melléklet\w*|verzió\w*|változat\w*|azonosító\w*|ügyiratszám\w*|§",
    "time_after": r"órakor",
    "list_join": r"és|vagy",  # a reference word covers a list: 2.1 és 2.2
    "quantity": r"Ft|forint\w*|euró\w*|dollár\w*|millió\w*|milliárd\w*|ezer\w*|százalék\w*"
                r"|kilométer\w*|méter\w*|kilogramm\w*|tonn\w*|liter\w*|hektár\w*",
}

# A Hungarian quote opens with „ and closes with ”. A German “ also closes it,
# so that a wrong closing mark gets a warning and does not hide the next lines.
QUOTE_PAIRS = {"„": "”“"}

# Suffixes that follow a number, an acronym or a sign after a hyphen (AkH. 275, 298).
SUFFIXES = (r"ban|ben|ba|be|ból|ből|ra|re|ról|ről|tól|től|hoz|hez|höz|nál|nél|ig|nak|nek"
            r"|val|vel|tal|tel|zal|zel|mal|mel|kal|kel|ként|szor|szer|ször|kor|as|es|os|ös|ás|és"
            r"|án|én|ján|jén|ik|adik|edik|odik|ödik|at|et|ot|öt|on|en|ön")
NUMBER_SUFFIX = re.compile(r"(?<![\w.,/-])\d+(?:" + SUFFIXES + r")(?!\w)")
SIGN_SUFFIX = re.compile(r"(?:(?<=\d)[%°]|§)(?=(?:" + SUFFIXES + r")(?!\w))")
ACRONYM_SUFFIX = re.compile(r"(?<![\w-])[A-ZÁÉÍÓÖŐÚÜŰ]{2,}(?:" + SUFFIXES + r"|szal|szel|t|s)(?!\w)")
# "a" or "az" before a figure: the article follows how the figure is read.
ARTICLE = re.compile(r"(?<![\w-])(a|az)\s+(\d{1,3}(?:[   ]\d{3})+(?!\d)|\d+)(?![\d/])", re.I)
SPACE_PERCENT = re.compile(r"\d[ \u00a0\u202f\u2009\t]+%(?=-)")
UNIT_NO_SPACE = re.compile(r"(?<![\w.,])\d+(?:,\d+)?(?:km|kg|cm|mm|Ft|ha|°C)(?!\w)")


def starts_with_vowel(n):
    """Whether the Hungarian name of the number n starts with a vowel:
    egy, öt, ötven, ötszáz, ezer, egymillió (az), but két, tíz, száz (a)."""
    for size in (10 ** 9, 10 ** 6, 1000):
        if n >= size:
            lead = n // size
            return True if lead == 1 else starts_with_vowel(lead)
    if n >= 100:
        lead = n // 100
        return False if lead == 1 else starts_with_vowel(lead)
    if n >= 10:
        return n // 10 == 5
    return n in (1, 5)


def extra_checks(line, prose, add):
    # Rule 19: a suffix after a figure, an acronym or a sign takes a hyphen.
    for m in NUMBER_SUFFIX.finditer(prose):
        add("warning", "19", "a számjegyhez kötőjellel kapcsolja a toldalékot: 2024-ben, 5-tel, 1990-es", prose, m)
    for m in SIGN_SUFFIX.finditer(prose):
        add("warning", "19", "a jelhez kötőjellel kapcsolja a toldalékot: 10%-os, 6. §-ban", prose, m)
    for m in ACRONYM_SUFFIX.finditer(prose):
        add("warning", "19", "a betűszóhoz kötőjellel kapcsolja a toldalékot: NATO-ban, ENSZ-szel", prose, m)
    # Rule 19: "az" before a figure read with a vowel (az 5, az 1990-es), "a" before the others.
    for m in ARTICLE.finditer(prose):
        digits = re.sub(r"\D", "", m.group(2))
        if len(digits) > 1 and digits.startswith("0"):
            continue
        vowel = starts_with_vowel(int(digits))
        if vowel != (m.group(1).lower() == "az"):
            add("warning", "19", "a névelő a kiejtéshez igazodik: „az 5”, „az 1990-es”, de „a 2”, „a 100”", prose, m)
    # Rule 20: the AkH writes the per cent sign with no space. With percent_attached,
    # the shared linter warns on a space before % when no suffix follows (5 %).
    for m in SPACE_PERCENT.finditer(prose):
        add("warning", "20", TYPOGRAPHY["percent_message"], prose, m)
    # Rule 20: a space between a figure and a unit (5 km, EU style guide 10.3).
    for m in UNIT_NO_SPACE.finditer(prose):
        add("warning", "20", "tegyen szóközt a szám és a mértékegység közé: 5 km, 23 °C", prose, m)


NB = " "
SELF_TESTS = {
    "good": [
        "A 4.3. pont szerint az arány 48% volt. A 2.1. fejezet a 12%-os emelést írja le.",
        "A 4.3. lecke a tényekről szól. A 4.3. leckében példák vannak.",
        # Rules 14, 15, 17 and 18: active voice, past tense with a preverb, "Ön", ISO date with a suffix.
        "A közgyűlés 2024-03-12-én elfogadta a rendeletet. A rendelet 32 százalékos célt tűz ki. Ingyenes fiókra van szüksége.",
        "Ha Önnek kérdése van, hívjon minket. Elfogadták a tervet. A tervet a tanács fogadta el.",
        # Quotations: no word check inside quotes, nested quotes, a quote across lines.
        "A miniszter azt mondta: „Állítólag botrány; csak 3000 lakás épült, pl. Pécsen.”",
        "A jelentés így szól: „A »Teljesült« állapotú ígéretek száma öt.”",
        "A közlemény szerint: „A terv elkészült.\nA tanács májusban elfogadta.” A tanács 2025-06-02-án ülésezik.",
        "A miniszter azt mondta, hogy a terv „kész”.",
        # Valid uncertainty that a source states.
        "A jelentés szerint a terv többe kerülhet. A hivatal szerint az árak körülbelül 10%-kal nőttek.",
        "Az előrejelzés szerint a kormány 2027-ben elfogadhatja a tervet.",
        # Units next to words, money, numbers of four and five digits.
        "A szakasz 12,5 km hosszú. A zsák 1,5 kg. Az önkormányzat 40" + NB + "000 forintot és 5000 forintot költött.",
        "A költségvetés 2 milliárd forint. A bank 0,25 százalékponttal emelte a kamatot. A hőmérséklet 23 °C.",
        # Years, suffixes with a hyphen, section and table numbers, articles before figures.
        "A község 2024-ben 2 iskolát épített. Lásd a 3. leckét és az 5. táblázatot. Az 1990-es években kevesebb diák volt.",
        "A 6. §-ban és az 1. cikkben van. A 2023-as és a 2025-ös terv kész. Az 1000 forintos jegy új. A 100 forintos érme régi.",
        "A NATO-ban és az ENSZ-szel tárgyalt. Az ár 10%-os emelés után 5%-kal csökkent. A 2026/2027. tanév szeptemberben kezdődik.",
        # Hungarian letters, the typographic apostrophe, day suffixes.
        "Ősszel a tűzoltók 1-jén és 2-án gyakorlatot tartottak. Az ’56-os emlékmű a téren áll. Ütő és fűrész.",
        "A könyv Daniel O'Brien nevét említi. Az ügy azonosítója 123456.",
        "A kertészek holnap ültetik el a fákat.",
        # "végre" as a verbal prefix, "csak" without a figure, "állít" without "hogy".
        "A hivatal 2024-ben hajtotta végre a tervet. A tanács végrehajtja a döntést. Ezt csak Ön teheti meg.",
        "A város emlékművet állított fel. A katasztrófavédelem gyakorlatot tartott. Tetszik a terv.",
    ],
    # One check per text, so that each check is tested on its own.
    "bad": [
        ("Az arány 48 % volt.", [("warning", "20")]),
        ("Az arány 48\u00a0% volt.", [("warning", "20")]),
        ("Az út 4.8 km hosszú.", [("error", "20")]),
        ("A miniszter állítólag megkapta a jelentést.", [("warning", "4")]),
        ("Úgy hírlik, hogy a vezérigazgató eltitkolta a veszteséget.", [("warning", "4")]),
        ("Értesülések szerint a terv elkészült.", [("warning", "4")]),
        ("A miniszter azt állította, hogy a terv kész.", [("warning", "6")]),
        ("A miniszter állította, hogy a terv kész.", [("warning", "6")]),
        ("A miniszter beismerte, hogy a költségvetés hibás volt.", [("warning", "6")]),
        ("A cég a nyereségével dicsekedett.", [("warning", "6")]),
        ("A kormány pálfordulást hajtott végre.", [("warning", "6")]),
        ("Ez botrány és katasztrófa.", [("warning", "7")]),
        ("Csak 3000 lakás épült.", [("warning", "7")]),
        ("A kormány végre elfogadta a tervet.", [("warning", "7")]),
        ("Ennek ellenére a kormány elfogadta a tervet.", [("warning", "7")]),
        ("Amennyiben kérdése van, ezúton tájékoztatjuk.", [("warning", "8")]),
        ("A döntés a lakosok számára jelentős változást hoz.", [("warning", "8")]),
        ("A tanács javaslatot tett a változásra.", [("warning", "8")]),
        ("A kérelem jóváhagyásra került.", [("warning", "14")]),
        ("A kormány által elfogadott rendelet új.", [("warning", "14")]),
        ("A szabály kihirdettetik.", [("warning", "14")]),
        ("Ezt a levelet neked küldjük.", [("warning", "17")]),
        ("Az igénylő köteles benyújtani a kérelmet.", [("warning", "17")]),
        ("Szíveskedjen kitölteni az űrlapot.", [("warning", "17")]),
        ("Az önkormányzat, pl. Pécs, elfogadta a tervet.", [("error", "16")]),
        ("A terv kiterjed az iskolákra, utakra stb.", [("error", "16")]),
        ("A cég kb. 40 embert vett fel.", [("error", "16")]),
        ("A terv kész; a jelentés is.", [("error", "16")]),
        ("A terv – a jelentés szerint – kész.", [("error", "16")]),
        ("A program 2020–2024 között fut.", [("warning", "16")]),
        ("A tanács 2024. március 12-én ülésezett.", [("warning", "18")]),
        ("A tanács 2024. márc. 12-én ülésezett.", [("warning", "18")]),
        ("A tanács 2024. 03. 12-én ülésezett.", [("warning", "18")]),
        ("A tanács 2024. III. 12-én ülésezett.", [("warning", "18")]),
        ("A tanács 12/03/2024-én ülésezett.", [("warning", "18")]),
        ("A tanács 2024ben ülésezett.", [("warning", "19")]),
        ("A NATOban vita volt.", [("warning", "19")]),
        ("A kamat 10%os.", [("warning", "19")]),
        ("A szöget 3°kal növelték.", [("warning", "19")]),
        ("A feltétel a 6. §ban áll.", [("warning", "19")]),
        ("Ez a 1990-es évek terve.", [("warning", "19")]),
        ("Az 2024-es terv kész.", [("warning", "19")]),
        ("Az 100 forintos érme régi.", [("warning", "19")]),
        ('A miniszter azt mondta: "igen".', [("warning", "20")]),
        ("A tanács azt válaszolta: „nem“.", [("warning", "20")]),
        ("A tanács azt válaszolta: »nem«.", [("warning", "20")]),
        ("A tanács azt válaszolta: „ nem ”.", [("warning", "20")]),
        ("A kamat 1.9 százalék.", [("error", "20")]),
        ("A növekedés 5 %.", [("warning", "20")]),
        ("A növekedés 5 %-os.", [("warning", "20")]),
        ("A növekedés 5" + NB + "%.", [("warning", "20")]),
        ("A zsák 1.5kg.", [("error", "20")]),
        ("Az út 12km hosszú.", [("warning", "20")]),
        ("A városnak 40.000 lakosa van.", [("warning", "20")]),
        ("A városban 40 000 fa van.", [("warning", "20")]),
        ("A városban 5" + NB + "000 fa van.", [("warning", "20")]),
        ("A téren áll az '56-os emlékmű.", [("warning", "20")]),
        ("A tanács elnöke Kõvári Gábor.", [("warning", "20")]),
        # In italics (often a title), an error becomes a warning.
        ("A miniszter *végre; állítólag* elfogadta a tervet.", [("warning", "16"), ("warning", "7"), ("warning", "4")]),
    ],
}
