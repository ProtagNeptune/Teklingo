"""Selge eesti keel (standard written Estonian in Estonia).

The word checks follow rules/SELGE-EESTI-KEEL.md. EKI's plain-language
checklist, Ametniku soovitussõnastik and Teatmik support the choices in
the rules. See .handoff/et.md for references and shared-linter limits.
"""

import re

CODE = "et"
RULES_FILENAME = "SELGE-EESTI-KEEL"

LEGAL_REVIEW = (
    ("süüdistatakse", "süüdi mõistetud"),
    "Kontrolli allikat, vastust ja menetluse etappi.",
)

WORDS = [
    ("4", r"väidetavalt|kuuldavasti|kuulduste\s+kohaselt|räägitakse,?\s+et|polevat"
          r"|olevat\s+(?:\w+\s+){0,3}\w+(?:nud|tud|dud)",
     "kontrolli, kas allikas on teada. Nimeta allikas või jäta väide välja"),
    ("6", r"väidab|väitis|väitnud|tunnistab|tunnistas|tunnistanud|kiitleb|kiitles|kiidelnud"
          r"|kukkus\s+läbi|kannapöör\w*",
     "kontrolli, kas tegusõna annab hinnangu. Vajadusel kirjuta „ütles“ või kirjelda tegevust"),
    ("7", r"skandaal\w*|katastroof\w*|häbiväär\w*|niinimetatu\w*|lõpuks|tohut\w*"
          r"|dramaatil\w*|rekord\w*|hoolimata|(?:vaid|kõigest)(?=\s+\d)",
     "kontrolli, kas sõna annab hinnangu. Esita arv või kirjuta, mida allikas ütleb"),
    ("8", r"teosta\w*\s+(?:kontroll\w*|mõõtmis\w*|järelevalve\w*)"
          r"|vi(?:i\w*|ia|is\w*|inud)\s+läbi\s+(?:kontroll\w*|mõõtmis\w*)"
          r"|ligikaudselt|olgu\s+märgitud,?\s+et|väärib\s+märkimist,?\s+et",
     "eelista tavalist sõna või jäta tarbetu väljend välja"),
    ("17", r"(?:taotlejal|kasutajal)\s+on\s+kohustus|taotlejal\s+palutakse",
     "kui annad juhise ühele lugejale, pöördu otse tema poole"),
]

# The shared boundary also matches after a hyphen or an apostrophe, so exclude
# case endings such as 5-st and François’st.
ABBREVIATIONS = r"(?<![-’'])(?:[nN]t|[sS]t|[jJ]ne|[jJ]ms)\.?"

MONTHS = (
    r"jaanuar|veebruar|märts|aprill|mai|juuni|juuli|august"
    r"|september|septembr|oktoober|oktoobr|november|novembr|detsember|detsembr"
)
DATES = [
    r"(?<![\d-])\d{1,2}([./-])\d{1,2}\1\d{4}(?![\d-])",
    r"\b\d{1,2}\.\s+(?:" + MONTHS + r")(?:il|is|l|s|i)?\s+\d{4}\b",
]

MESSAGES = (
    "tee semikooloni kohale lausepiir",
    "tee mõttekriipsu kohale lausepiir või kasuta koma",
    "kirjuta lühend välja, näiteks „näiteks“ või „ja nii edasi“",
    "kirjuta täpne kuupäev vormis AAAA-KK-PP",
)
RANGE_MESSAGE = "kirjuta vahemik sõnadega, näiteks „2020. aastast 2024. aastani“"
ITALIC_NOTE = " (kaldkirjas sõnastus võib olla pealkiri)"
SENTENCE_MESSAGE = "{count} sõna: jaga lause lühemateks lauseteks, kui täpsus seda lubab"  # rule 13
SUMMARY_MESSAGE = "Vead: {errors}. Hoiatused: {warnings}. Loendus ei ole otsus."

TYPOGRAPHY = {
    "quotes": "„“",
    "quote_message": "kasuta selles väljaandes jutumärke „…“",
    "quote_space_message": "jäta jutumärkide seest tühikud välja",
    "decimal_message": "kasuta kümnendmurrus koma, näiteks 2,4",
    "group_message": "kui see on vähemalt viiekohaline kogus, rühmita numbrid püsitühikuga (U+00A0): 24\u00a0500",
    "group_min_digits": 5,
    # The shared linter warns on the attached form too. See .handoff/et.md.
    "percent_message": "kirjuta protsendimärk arvu külge, ilma tühikuta: 2,4%",
    "percent_attached": True,
    "spelling": [
        (r"[^\W\d_]+(?<=[a-zõäöüšž])'[^\W\d_]+",
         "kui see on eesti ülakoma, kasuta kaarjat märki ’. Nime algkuju säilita"),
    ],
    "reference": r"alajaotis\w*|jaotis\w*|peatük\w*|paragrahv\w*|lõik\w*|punkt\w*|reeg\w*"
                 r"|tabel\w*|joonis\w*|versioon\w*|lisa\w*|kell(?:a)?|kl\.|§(?:-\w+)?"
                 r"|(?:(?:tellimus|arve|registri|isiku)?kood\w*|sihtnum\w*|telefon\w*)(?:\s+on)?|nr\.?",
    "list_join": r"ja|või|kuni",  # a reference word covers a list: 2.1 ja 2.2
    "quantity": r"meetr(?:it|i)|kilomeetr(?:it|i)|sekund(?:it|i)|minut(?:it|i)|liitr(?:it|i)"
                r"|ml|kW|euro(?:t)?|miljon(?:it|i)?|miljard(?:it|i)?|protsent(?:i)?|protsendipunkt(?:i)?",
}

QUOTE_PAIRS = {"„": "“”"}

ABBREVIATION_ENDING = re.compile(
    r"(?<![\w-])[A-ZÕÄÖÜŠŽ]{2,}['’:](?:[aeiu]?(?:le|ga|st|sse|lt|ni|ks|l|s|d|t)|[aeiu])(?!\w)"
)
UNIT_WITHOUT_SPACE = re.compile(
    r"(?<![\w.,/-])\d+(?:,\d+)?(?:km|cm|mm|kg|mg|ml|kW|°C|€)(?![\w./'’-])"
)
FINAL_MARK_SPACE = re.compile(r"(?<=[\w%])[^\S\n]+[?!](?![?!])")


def extra_checks(line, prose, add):
    for match in ABBREVIATION_ENDING.finditer(prose):
        add("warning", "19", "kontrolli lühendi käänet. Kirjuta näiteks „KOV-ile“ või „KOVile“", prose, match)
    for match in UNIT_WITHOUT_SPACE.finditer(prose):
        add("warning", "20", "kui see on mõõtühik või rahaühik, jäta arvu järele tühik (2,4 km)", prose, match)
    for match in FINAL_MARK_SPACE.finditer(prose):
        add("warning", "20", "eemalda lause lõpumärgi eest tühik", prose, match)


SELF_TESTS = {
    "good": [
        "Volikogu kinnitas kava 2024-03-12. Kava kehtib kogu vallas. Esita vorm.",
        "Raporti järgi võib veetase tõusta. Kui veetase tõuseb, võib sild sulguda.",
        "Vaata jaotist 4.3 ja tabelit 1.2. Kood on 02450. Koosolek algab kell 10.30.",
        "Aruande järgi remontis vald 2025. aastal 2,4 km teed. Eelarve oli 24 500 eurot.",
        "Kott kaalub 2,5 kg. Eelarve oli 4800 eurot. 5-st kohast oli vaba kaks.",
        "Kasuta käibel olevat nime.",
        "Kontrolli andmeid KOV-ilt või KOVilt. Saada kirjeldus Riin Mõrevile ja Blacke’ile.",
        "Saada kiri François’le. François’st pole teateid. Viis kohta 5-st oli vaba.",
        "Kapis on šabloon, žetoon, õun, käpik, köis ja süsi.",
        "Minister ütles „See oli väidetavalt skandaal; nt eile“. Hiljem saatis ta kirja.",
        "Teates seisab „See olevat\nväidetavalt skandaal“. Komisjon luges teadet.",
        "Aruandes on näide „2,4%“. Aruande järgi muutus osakaal 2%-lt 3%-le.",
        "Aruande järgi kasvas töö hind 2,4%. Osakaal oli 30%.",
    ],
    "bad": [
        ("Minister olevat aruande saanud.", [("warning", "4")]),
        ("Väidetavalt oli aruanne valmis.", [("warning", "4")]),
        ("Direktor väitis, et nõukogu tegi kannapöörde.", [("warning", "6")]),
        ("Aruandes seisab „ootel“. Lõpuks valmis vaid 12 korterit.", [("warning", "7")]),
        ("Vald teostas mõõtmisi. Olgu märgitud, et mõõtmised lõppesid.", [("warning", "8")]),
        ("Amet teostab järelevalvet.", [("warning", "8")]),
        ("Amet viis läbi kontrolli.", [("warning", "8")]),
        ("Ligikaudselt pool tööst on tehtud.", [("warning", "8")]),
        ("Väärib märkimist, et töö lõppes.", [("warning", "8")]),
        ("Taotlejal on kohustus esitada vorm.", [("warning", "17")]),
        ("Sild on lahti; tee on suletud.", [("error", "16")]),
        ("Sild on – aruande järgi – lahti.", [("error", "16")]),
        ("Kava kehtis 2020–2024.", [("warning", "16")]),
        ("Nt vaata kava. See käib koolide, lasteaedade jms kohta.", [("error", "16")]),
        ("Töö hõlmab uksi, aknaid jne.", [("error", "16")]),
        ("Kava kehtib maal, st. väljaspool linna.", [("error", "16")]),
        ("Volikogu kinnitas kava 12.03.2024.", [("warning", "18")]),
        ("Volikogu kinnitas kava 12. märtsil 2024.", [("warning", "18")]),
        ("Saada vastus KOV’ile.", [("warning", "19")]),
        ("Saada vastus Blacke'ile.", [("warning", "20")]),
        ('Teate pealkiri on "Rada on vaba".', [("warning", "20")]),
        ("Teate pealkiri on „ Rada on vaba “.", [("warning", "20")]),
        ("Valla teatel on rada 2.4 km pikk.", [("error", "20")]),
        ("Aruande järgi on eelarve 24500 eurot.", [("warning", "20")]),
        ("Aruande järgi on eelarve 24 500 eurot.", [("warning", "20")]),
        ("Aruande järgi on eelarve 24.500 eurot.", [("warning", "20")]),
        ("Valla teatel on rada 2,4km pikk.", [("warning", "20")]),
        ("Aruande järgi kasvas töö hind 2,4 %.", [("warning", "20")]),
        ("Aruande järgi kasvas töö hind 2,4\u00a0%.", [("warning", "20")]),
        ("Kas rada on vaba ?", [("warning", "20")]),
    ],
}
