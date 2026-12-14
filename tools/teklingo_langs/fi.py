"""Selkeä suomi (Finnish, standard written Finnish): the linter module.

The rules are in rules/SELKEA-SUOMI.md. The word lists and the typography
follow that file. It is based on the Institute for the Languages of Finland
(Kotimaisten kielten keskus, Kotus): Hyvän virkakielen ohjeita and the
Kielitoimiston ohjepankki.

Finnish quotation marks are ”…”: the same mark opens and closes the quote.
The shared linter masks them, so no word check below applies inside a quote.

Finnish adds case endings to words. Most word patterns end in \\w* so that
they match every form (väitti, väitetään, väitetysti).

Standard library only. MIT licence, like the rest of Teklingo.
"""
import re

CODE = "fi"
RULES_FILENAME = "SELKEA-SUOMI"

LEGAL_REVIEW = (
    ("syytetään", "syytettynä", "tuomittiin", "syyllistyi"),
    "Tarkista lähde, vastaus ja asian käsittelyvaihe.",
)

MONTH_STEMS = "tammi|helmi|maalis|huhti|touko|kesä|heinä|elo|syys|loka|marras|joulu"

WORDS = [
    # Hearsay. "kerrotaan" after a place (raportissa kerrotaan) names the
    # source, so it is not flagged.
    ("4", r"kuulemma|väitetään|väitettiin|väitetysti|väitetty\w*|väitety\w*|(?<!ssa\s)(?<!ssä\s)kerrotaan|(?<!ssa\s)(?<!ssä\s)kerrottiin|on\s+kerrottu"
          r"|tiettävästi|oletettavasti|ilmeisesti|lienee|lienevät|huhu(?:n|jen)\s+mukaan|huhutaan|huhuttiin"
          r"|vahvistamattom\w*|nimettömän\s+lähteen",
     "tarkista, onko tämä kuulopuhetta: nimeä lähde tai jätä väite pois"),
    ("6", r"väitti|väittää|väittävät|väittivät|väittänyt|väittäneet"
          r"|myön(?:si|sivät|tää|tävät|tänyt|täneet)\s*,?\s+että|tunnusti|tunnustivat|tunnustanut|tunnustaneet"
          r"|kehuskel\w*|kerskui|kerskuivat|kerskail\w*|leveili\w*|epäonnistu\w*|takinkään\w*|u-käännö\w*|u-käänn\w*",
     "tarkista, arvottaako verbi: kirjoita ”sanoi”, ”ei saavuttanut tavoitetta”, ”muutti kantaansa”"),
    ("7", r"valhe\w*|valehtel\w*|petos|petokse\w*|petturi\w*|petti|pettivät|\w*skandaal\w*|\w*katastrofi\w*"
          r"|häpeällis\w*|häpeälli\w*|niin\s+sanot\w*|niin\s+kutsut\w*|vihdoin\w*|viimein|lopultakin"
          r"|(?:vain|ainoastaan|pelkästään)(?=\s+(?:noin\s+|alle\s+|runsaat\s+|reilut\s+)?\d)"
          r"|huolimatta|massiivi\w*|dramaatti\w*|\w*ennätys\w*|\w*ennätyks\w*|jättimäi\w*|sokeer\w*|järkyttäv\w*"
          r"|fiasko\w*|farssi\w*|kohu\w*",
     "tarkista, arvottaako sana: anna luku tai tosiasia"),
    ("8", r"suoritt\w*|suoriti\w*|suoritet\w*|suorita\w*|toimenpi\w*|kyseis\w*|edellä\s+mainit\w*"
          r"|osalta|puitteissa|tiimoilta|informoi\w*|implementoi\w*|merkittäv\w*|huomionarvois\w*"
          r"|on\s+syytä\s+huomata|(?:tehdä|tekee|teki|tekivät|tekevät|tehnyt|tehneet|tehdään|tehtiin)\s+päätö\w*",
     "käytä tutumpaa sanaa tai verbiä: ”maksaa”, ei ”suorittaa maksu”"),
    ("14", r"toimesta|taholta",
     "kerro tekijä: ”ministeriö selvitti”, ei ”selvitettiin ministeriön toimesta”"),
    ("17", r"(?:hakija|hakijoide|asiakkaa|asiakkaide|käyttäjä|käyttäjie)n\s+"
           r"(?:tulee|pitää|on\s+(?:\w+t[äa]v[äa]|syytä|pakko))|asianomai\w*|allekirjoittanut",
     "puhuttele lukijaa: ”Lähetä hakemus” tai ”Voit lähettää hakemuksen”"),
]

# Rule 16: always errors. Case-sensitive: [eE] matches both. "mm." and
# "ml." after a number are units (10 mm.), not abbreviations.
ABBREVIATIONS = (r"[eE]sim\.|[jJ]ne\.?|[yY]ms\.|[tT]ms\.|[yY]m\.|(?<!\d\s)(?<!\d )(?<!\d)[mM]m\."
                 r"|[nN]s\.|[tT]s\.|[vV]rt\.|[kK]s\.|[kK]ts\.|[hH]uom\.|[kK]o\.|[eE]m\.|(?<!\d\s)(?<!\d )(?<!\d)[mM]l\."
                 r"|[nN]\.(?=\s?\d)|[vV]\.(?=\s?\d{4})|[eE]tc\.")

# Rule 18: dates that are not ISO (3.4.2025, 3. huhtikuuta 2025, huhtikuun 3. päivänä 2025).
DATES = [
    r"\b\d{1,2}([/.])\d{1,2}\1\d{4}\b",
    r"\b\d{1,2}\.\s*(?:" + MONTH_STEMS + r")kuuta\s+\d{4}\b",
    r"\b(?:" + MONTH_STEMS + r")kuun\s+\d{1,2}\.\s*(?:päivä\w*\s+)?\d{4}\b",
]

MESSAGES = (
    "puolipiste: kirjoita kaksi virkettä",
    "ajatusviiva välimerkkinä: kirjoita kaksi virkettä tai käytä pilkkua",
    "lyhenne: kirjoita sanat kokonaan, esimerkiksi ”esimerkiksi” tai ”muun muassa”",
    "tarkka päivämäärä: kirjoita VVVV-KK-PP",
)
RANGE_MESSAGE = "aikaväli: kirjoita ”vuodesta 2020 vuoteen 2024”"
ITALIC_NOTE = " (kursiivilla: ohita varoitus, jos kyse on teoksen nimestä)"
SENTENCE_MESSAGE = "{count} sanaa: jaa virke, ellei tarkkuus vaadi sitä"  # rule 13
SUMMARY_MESSAGE = "Virheitä: {errors}. Varoituksia: {warnings}. Määrä ei ole tuomio."

TYPOGRAPHY = {
    "quotes": "””",
    "quote_message": "käytä suomalaisia lainausmerkkejä: ”…”",
    "quote_space_message": "poista välilyönnit lainausmerkkien sisäpuolelta: ”…”",
    "decimal_message": "käytä desimaalipilkkua, jos kyse on luvusta: 1,9",
    "group_message": "ryhmittele luvut tuhannesta alkaen kolmen numeron ryhmiin sitovalla välilyönnillä"
                     " (1 000, 40 000). Jos kyse on desimaaliluvusta, käytä pilkkua",
    # Kotus groups numbers from 1 000. Years and codes are not grouped.
    "group_min_digits": 4,
    "year_before": r"vuonna|vuodesta|vuoteen|vuoden|vuosi|vuosina|vuosien|vuodelle|vuodelta|vuosille|vuosiin|v\."
                   r"|postinumero\w*|numero\w*|koodi\w*",
    "percent_message": "kirjoita sitova välilyönti ennen %-merkkiä: 1,9 %",
    # A dotted number after these words is a reference (luku 4.3) or a time (kello 10.30).
    "reference": r"luku|luvu\w*|kohta|kohda\w*|kohdat|pykälä\w*|momentti\w*|taulukko\w*|taulukos\w*|taulukoi\w*"
                 r"|kuvio\w*|kuva|kuvan|kuvas\w*|liite|liitte\w*|versio\w*|sääntö\w*|säännö\w*|oppitunti\w*|oppitunni\w*"
                 r"|osio\w*|artikla\w*|postinumero\w*|klo|kello\w*|§",
    "list_join": r"ja|tai",  # a reference word covers a list: 2.1 ja 2.2
    "quantity": r"e|euro\w*|snt|sentti\w*|miljoon\w*|miljard\w*|prosent\w*|tuhat\w*|tuhan\w*|dollari\w*|kruunu\w*|kpl",
}

# A quote can wrap onto the next line of a paragraph.
QUOTE_PAIRS = {"”": "”", "»": "»«"}

# Rule 4: the conditional perfect (ministeri olisi saanut) can report hearsay.
# A condition can come before or after the conditional verb.
CONDITIONAL = re.compile(r"(?<![\w-])olisi(?:vat)?\s+(?:\w+\s+){0,2}?\w+(?:nut|nyt|neet)(?!\w)", re.I)
CONDITION_WORDS = re.compile(r"(?<![\w-])(?:jos|jollei|ellei|ellen|vaikka|kunpa|jospa|muuten)(?![\w-])", re.I)
SENTENCE_BREAK = re.compile(r"[.!?]\s")
CONDITIONAL_MESSAGE = "tarkista, kertooko konditionaali kuulopuheesta: nimeä lähde tai jätä väite pois"

# Rule 15: the perfect (on hyväksynyt) with a past year or date: use the
# imperfect (hyväksyi). Not when the year is a limit (vuodesta 2020 lähtien).
PERFECT = re.compile(r"(?<![\w-])(?:on|ovat|olen|olet|olemme|olette)\s+(?:jo\s+|myös\s+|nyt\s+|vielä\s+|ensin\s+)?"
                     r"\w+(?:nut|nyt|neet|ttu|tty)((?:\s+[^\s,.!?]+){0,6}?)\s+(vuonna\s+(?:19|20)\d{2}|(?:19|20)\d{2}-\d{2}-\d{2})"
                     r"(?![\w:-])(\s+\w+)?", re.I)
YEAR_LIMIT = {"lähtien", "alkaen", "asti", "saakka", "mennessä", "jälkeen"}
PERFECT_MESSAGE = "tapahtuma, jolla on aika: kirjoita imperfekti (”hyväksyi”, ei ”on hyväksynyt”)"

# Rule 17, case-sensitive: the polite "Te" with a capital inside a sentence.
POLITE = re.compile(r"(?<=[\w,] )(?:Te|Teidän|Teille|Teitä|Teillä|Teiltä|Teihin|Teissä|Teistä|Teidät)(?!\w)")
POLITE_MESSAGE = "sinuttele lukijaa: ”Voit lähettää hakemuksen”"

ENDINGS = r"n|ssa|ssä|sta|stä|lla|llä|lta|ltä|lle|ksi|na|nä|een|aan|ään|iin|ta|tä|tta|ttä|han|hin|hen|seen"
# Rule 19: an ending after an abbreviation read letter by letter, or after a
# number, takes a colon: EU:n, YK:ssa, 40:stä, 12 %:n. Warnings: an
# abbreviation read as a word takes its ending directly (SAFAssa).
ABBREVIATION_ENDING = re.compile(r"(?<![\w:’'-])[A-ZÅÄÖ]{2,}(?:" + ENDINGS + r")(?![\w'’:])")
ABBREVIATION_MESSAGE = ("liitä pääte kaksoispisteellä, jos lyhenne luetaan kirjain kerrallaan: ”EU:n”, ”YK:ssa”"
                        " (sanana luettava lyhenne: ”Naton”)")
NUMBER_ENDING = re.compile(r"(?<![\w.,:/-])\d+(?:,\d+)?(?:[  ]?%)?(?:" + ENDINGS + r"|aa|ää)(?![\w'’])")
NUMBER_MESSAGE = "liitä pääte numeroon tai %-merkkiin kaksoispisteellä: ”40:stä”, ”12 %:n”"

# Rule 20, warnings.
SPELLING = [
    (re.compile(r"(?<![\w,.-])\d+[  ]+(?:luku|luvu\w*|vuotia\w*|vuotis\w*|kertai\w*|kertais\w*|prosenttis\w*"
                r"|tuntis\w*|päiväi\w*|kuukautis\w*|kerroksi\w*)(?!\w)", re.I),
     "kirjoita yhdysmerkki numeron jälkeen: ”1990-luvulla”, ”3-vuotias”, ”15-prosenttinen”"),
    (re.compile(r"(?<![\w-])[A-ZÅÄÖ]{2,}[  ]+(?:maa|maat|maiden|maissa|maihin|maita|tuki|tuet|tuen|tukea|jäsen\w*"
                r"|kansalai\w*|raha\w*|sääntö\w*|säännö\w*|direktiivi\w*|asetu\w*|alue\w*|ohjelma\w*|hanke|hankkee\w*"
                r"|hankkei\w*|vaali\w*)(?!\w)"),
     "kirjoita yhdysmerkki lyhenteen jälkeen: ”EU-maat”, ”EU-tuki”"),
    (re.compile(r"\d+[  ]*-[  ]*%:?\w*"),
     "kirjoita sana auki: ”15-prosenttinen”, ei ”15-%:inen”"),
    (re.compile(r"\w+'\w+"),
     "käytä heittomerkkiä ’: ”raa’an”, ”Bordeaux’ssa”"),
]
QUOTE = re.compile(r"”[^”]*”")


def extra_checks(line, prose, add):
    for m in CONDITIONAL.finditer(prose):
        before = SENTENCE_BREAK.split(prose[:m.start()])[-1]
        after = SENTENCE_BREAK.split(prose[m.end():], maxsplit=1)[0]
        if not CONDITION_WORDS.search(before + after):
            add("warning", "4", CONDITIONAL_MESSAGE, prose, m)
    for m in PERFECT.finditer(prose):
        after = (m.group(3) or "").strip().lower()
        if after not in YEAR_LIMIT:
            add("warning", "15", PERFECT_MESSAGE, prose, m)
    for m in POLITE.finditer(prose):
        add("warning", "17", POLITE_MESSAGE, prose, m)
    for m in ABBREVIATION_ENDING.finditer(prose):
        add("warning", "19", ABBREVIATION_MESSAGE, prose, m)
    for m in NUMBER_ENDING.finditer(prose):
        add("warning", "19", NUMBER_MESSAGE, prose, m)
    for rx, message in SPELLING:
        for m in rx.finditer(prose):
            add("warning", "20", message, prose, m)
    for m in QUOTE.finditer(line):
        inner = m.group()[1:-1]
        if inner[:1].isspace() or inner[-1:].isspace():
            add("warning", "20", TYPOGRAPHY["quote_space_message"], line, m)


NB = " "
SELF_TESTS = {
    "good": [
        "Hän sanoi ”se oli\nskandaali” eilen.",  # a quote that wraps
        "Hän sanoi ”kyllä” ja ”skandaali”.",
        # Plain facts, ISO dates, a no-break space before % and in digit groups.
        "Valtuusto hyväksyi talousarvion 2024-03-12. Laki asettaa tavoitteeksi 32" + NB + "%. Tarvitset maksuttoman tilin.",
        "Tarkastuskertomuksen mukaan hallitus rakensi 40" + NB + "000 asuntoa. Tavoite oli 100" + NB + "000 asuntoa.",
        # A quote: no word check inside it.
        "Ministeri sanoi: ”Epäonnistuimme, ja se oli skandaali.”",
        "Raportti kutsuu suunnitelmaa ”fiaskoksi”. Raportissa kerrotaan, että työ jatkuu.",
        # Uncertainty that a source states.
        "Kunnan mukaan kustannukset voivat nousta. Suunnitelma voi maksaa enemmän.",
        # Units next to words, years, sections, tables, a time and a postcode.
        "Tie on 10" + NB + "km pitkä ja maksaa 1,9 miljoonaa euroa. Se valmistui vuonna 2024.",
        "Luku 4.3 ja taulukko 1.2 kertovat lähteen. Kokous alkaa kello 10.30. Postinumero 00100 on esimerkki.",
        "Hinta oli 5" + NB + "000 euroa vuonna 2023. Kirje lähti 2" + NB + "400 asukkaalle.",
        # The perfect without a past time, or with a year that is a limit.
        "Työttömyys on kasvanut vuodesta 2020 lähtien. Hallitus on asettanut tavoitteen vuodelle 2030.",
        "Yritys on toiminut kaupungissa 2010-03-01 alkaen.",
        # Finnish letters, colons before endings, hyphens, the apostrophe.
        "EU:n säännöt koskevat kaikkia EU-maita. YK:ssa on töissä asiantuntijoita. Naton kokous päättyi.",
        "Määrä nousi 40:stä 55:een. Ennuste on 12" + NB + "%:n kasvu ja 80" + NB + "km:n matka 1990-luvulla.",
        "Säännöt koskevat 3-vuotiaita lapsia ja 15-prosenttista liuosta. Bordeaux’ssa oli raa’an kylmä.",
        "Äänestys päättyi. Åsa ja Öljymäki ovat nimiä. Toimistossa on 3. kerros.",
        # Address, a real condition and a verb that means "granted".
        "Voit lähettää hakemuksen. Lähetä hakemus. Te voitte ilmoittautua yhdessä.",
        "Jos hallitus olisi tiennyt asiasta, se olisi toiminut toisin.",
        "Lautakunta olisi voinut pyytää uuden arvion, jos hakemus olisi muuttunut.",
        "Hakijoiden on hyvä varata matkaan 20 minuuttia.",
        "Kyselyn mukaan hakijoiden on vaikea täyttää lomaketta.",
        "Hallitus on kertonut, että valtuusto hyväksyi suunnitelman vuonna 2024.",
        "Ennusteessa puhutaan 3,5" + NB + "%:n kasvusta. Asia koskee 17:ää osallistujaa.",
        "Asunto 3a on tyhjä. Oven avain on 65 mm.",
        "Ministeriö kertoi, että se myönsi tukea 30 kunnalle.",
        # Nouns that look like hearsay forms: a claim (väite), a rumour (huhu).
        "Jos muutat sanaa, muutat väitettä. Raportti käsittelee huhua ja huhun leviämistä.",
    ],
    "bad": [
        ("Ministeri on kuulemma saanut raportin. Väitetään, että suunnitelma on valmis.", [("warning", "4")]),
        ("Huhujen mukaan väitetty lahjus maksettiin.", [("warning", "4")]),
        ("Lehden mukaan ministeri olisi tiennyt asiasta.", [("warning", "4")]),
        ("Ministeri olisi tiennyt asiasta. Jos tiedät lisää, kerro siitä.", [("warning", "4")]),
        ("Ministeri väitti, että budjetti oli väärä, ja myönsi, että virhe tapahtui.", [("warning", "6")]),
        ("Se oli skandaali. Puolue julkaisi vihdoin ohjelmansa. Vain 3" + NB + "% läpäisi kokeen.", [("warning", "7")]),
        ("Hakijan tulee suorittaa maksu kyseisen viraston kautta.", [("warning", "8"), ("warning", "17")]),
        ("Hakijoiden on toimitettava lomake.", [("warning", "17")]),
        ("Asia selvitettiin ministeriön toimesta.", [("warning", "14")]),
        ("Lähetämme päätöksen Teille huomenna.", [("warning", "17")]),
        ("Hallitus on hyväksynyt suunnitelman vuonna 2024.", [("warning", "15")]),
        ("Suunnitelma koskee kouluja; se koskee myös kirjastoja.", [("error", "16")]),
        ("Suunnitelma koskee esim. kyläkouluja.", [("error", "16")]),
        ("Paikalla oli mm. opettajia.", [("error", "16")]),
        ("Suunnitelma koskee – ministerin mukaan – kaikkia.", [("error", "16")]),
        ("Suunnitelma oli voimassa 2020–2024.", [("warning", "16")]),
        ("Laki hyväksyttiin 12.3.2024.", [("warning", "18")]),
        ("Laki tuli voimaan 1. heinäkuuta 2024.", [("warning", "18")]),
        ("Laki tuli voimaan heinäkuun 1. päivänä 2024.", [("warning", "18")]),
        ("Kustannus oli 1.9 miljoonaa euroa.", [("error", "20")]),
        ("Pussi painaa 1.5kg.", [("error", "20")]),
        ("Osuus oli 25%.", [("warning", "20")]),
        ("Se koskee 40000 kotitaloutta.", [("warning", "20")]),
        ("Se koskee 40 000 henkeä.", [("warning", "20")]),
        ("Hinta oli 5000 euroa.", [("warning", "20")]),
        ("Arvosana oli 8.3.", [("warning", "20")]),
        ('Ministeri sanoi "kyllä".', [("warning", "20")]),
        ("Hän sanoi ” ehkä ”.", [("warning", "20")]),
        ("EUn säännöt ja YKssa tehty työ.", [("warning", "19")]),
        ("Määrä nousi 40sta 55een.", [("warning", "19")]),
        ("Ennusteessa puhutaan 3,5" + NB + "%n kasvusta.", [("warning", "19")]),
        ("Asia koskee 17ää osallistujaa.", [("warning", "19")]),
        ("EU maat kokoontuivat.", [("warning", "20")]),
        ("Talo rakennettiin 1990 luvulla.", [("warning", "20")]),
        ("Liuos on 15-%:inen.", [("warning", "20")]),
        ("Raa'an sään vuoksi tapahtuma peruttiin.", [("warning", "20")]),
    ],
}
