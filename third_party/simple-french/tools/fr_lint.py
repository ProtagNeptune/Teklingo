#!/usr/bin/env python3
"""Compteur déterministe de violations pour le français technique contrôlé.

Compte les violations mécaniques qu'une expression régulière peut détecter :
longueur de phrase, subjonctif, temps composés, participe présent, conditionnel,
passif, nominalisation, point-virgule, abréviations, mots creux, condition en fin
de phrase, rotation de synonymes, anglicismes, tutoiement.

Limite connue : ce programme applique des expressions régulières, pas une analyse
grammaticale. Il sous-évalue le nombre réel de violations et il peut mal découper
les phrases dans un markdown inhabituel. Les nombres de ce programme sont comparables entre deux textes passés
par la même version. Ils ne sont pas un verdict de conformité. Aucun outil ne peut
garantir la conformité au français rationalisé ou à ASD-STE100.

Usage :
  python3 fr_lint.py --type procedural fichier.md
  cat texte.md | python3 fr_lint.py --type descriptive -
  python3 fr_lint.py --self-test
"""
import json
import re
import sys

APOSTROPHE = re.compile(r"[’ʼ]")
ESPACE_INSECABLE = re.compile(r"[  ]")
POINT_VIRGULE = ";"
ABREVIATION = re.compile(
    r"(?<![\wéèêàâîôûç])(?:p\.\s?ex\.|ex\.|c\.-à-d\.|cf\.|etc\.)", re.I)
LIMITS = {"procedural": 20, "descriptive": 25}

LETTRE = r"[\wéèêëàâäîïôöûüùçœ'-]"
# Participes passés : -er (é/ée/és/ées), -ir (i/ie/is/ies), -re (u/ue/us/ues)
# et les irréguliers (mis/mise, écrit/écrite, ouvert/ouverte).
# Le radical exige deux lettres au minimum : sans cette contrainte, « a ni »
# et « a si » comptent comme des temps composés. Les participes courts
# légitimes sont énumérés à part.
PP_COURT = (r"(?:vus?|vues?|sus?|sue?s?|pus?|eus?|eue?s?|lus?|lue?s?|bus?"
            r"|crus?|crue?s?|dûs?|mis|mise|mises|dit|dits|dite|dites|fuis?)")
# Verbes qui prennent l'auxiliaire être au passé composé : liste fermée.
ETRE_PP = (r"(?:allée?s?|venue?s?|arrivée?s?|partie?s?|entrée?s?|sortie?s?"
           r"|montée?s?|descendue?s?|restée?s?|tombée?s?|née?s?|morte?s?"
           r"|retournée?s?|devenue?s?|revenue?s?)")
PP = (rf"{LETTRE}{{2,}}(?:ées|ée|és|é|ises|ise|ies|ie|is|ites|ite|its|it"
      rf"|ertes|erte|erts|ert|ues|ue|us|u|i)")
AVOIR = r"(?:a|ai|as|avons|avez|ont|avait|avais|avaient|aura|aurez|aurons|auront)"
# « a lieu », « a droit », « a priori » ne sont pas des temps composés.
PP_EXCLU = (r"(?!(?:lieu|lieux|droit|droits|priori|posteriori|milieu|jeu|feu|peu|bleu"
            r"|essieu|envie|vie|ici|aussi|ainsi|lui|celui|qui|ceci|demi|midi|merci"
            r"|tous|plus|jamais|mais|depuis|trois|mois|fois|avis|pays|toi|moi|soi|roi|loi|foi|quoi|oui|emploi)\b)")

SUBJONCTIF = re.compile(
    r"\b(?:qu'|que|quoique|bien\s+que|afin\s+que|pour\s+que|avant\s+que|"
    r"jusqu'à\s+ce\s+que|à\s+moins\s+que)\s+"
    rf"(?:{LETTRE}+\s+){{0,4}}?"
    r"(?:soit|soient|ait|aient|fasse|fassent|fassiez|puisse|puissent|puissiez|"
    r"doive|doivent|aille|aillent|vienne|viennent|sache|sachent|veuille|veuillent|"
    r"prenne|prennent|mette|mettent|soyez|ayez|configuriez|utilisiez|lanciez)\b", re.I)

TEMPS_COMPOSE = re.compile(
    rf"\b{AVOIR}\s+{PP_EXCLU}(?:été|{PP_COURT}|{PP})\b"
    rf"|\b(?:est|sont|était|étaient|sera|seront)\s+été\b"
    rf"|\b(?:est|sont|était|étaient)\s+{ETRE_PP}\b"
    rf"|\bs(?:'|e\s)(?:est|sont|était|étaient)\s+{PP}\b", re.I)

PARTICIPE_PRESENT = re.compile(
    r",\s*(?:en\s+)?(?:permettant|offrant|assurant|garantissant|facilitant|rendant|"
    r"créant|fournissant|améliorant|réduisant|entraînant|évitant|utilisant|proposant|"
    r"apportant|simplifiant|optimisant|augmentant|donnant|ajoutant|laissant)\b"
    rf"|\ben\s+(?!avant|pendant|instant|diamant){LETTRE}{{3,}}ant\b", re.I)

# Le conditionnel et l'imparfait en -rait/-raient/-riez/-rions.
# « nous prions », « vous variez », « vous criez » sont des présents de
# l'indicatif dont le radical finit par r, pas des conditionnels.
COND_EXCLU = (r"(?:portrait|extrait|trait|attrait|retrait|abstrait|soustrait|distrait"
              r"|prions|priez|rions|riez|crions|criez|varions|variez|sourions|souriez)")
CONDITIONNEL = re.compile(
    rf"\b(?!{COND_EXCLU}\b){LETTRE}*r(?:ait|aient|iez|ions)\b", re.I)

PASSIF = re.compile(
    rf"\b(?:est|sont|était|étaient|sera|seront|a\s+été|ont\s+été)\s+{PP}\s+par\b", re.I)

NOMINALISATION = re.compile(
    r"\b(?:procéder\s+à|effectuer\s+(?:la|le|les|une|un)|réaliser\s+(?:la|le|les|une|un)|"
    r"faire\s+(?:la|une)\s+(?:vérification|validation|installation|configuration)|"
    r"mise\s+en\s+(?:œuvre|oeuvre|place)\s+(?:de|du|des|d')|"
    r"prise\s+en\s+compte\s+(?:de|du|des|d')|"
    r"(?:la|une)\s+(?:vérification|validation|configuration|installation|suppression|"
    r"création|modification|utilisation|activation|désactivation)\s+(?:de|du|des|d'))", re.I)


SLOP_FR = re.compile(
    r"\b(?:il\s+est\s+important\s+de\s+noter|il\s+convient\s+de|n'hésitez\s+pas|"
    r"au\s+niveau\s+de|en\s+termes\s+de|dans\s+le\s+cadre\s+de|afin\s+de|permet\s+de|"
    r"de\s+manière\s+transparente|sans\s+effort|simplement|facilement|robuste|"
    r"puissant|performant|clé\s+en\s+main|prêt\s+à\s+l'emploi|notamment|"
    r"plonger\s+dans|riche\s+en\s+fonctionnalités|s'avère|se\s+révèle|"
    r"tirer\s+parti|exploiter\s+la\s+puissance)\b", re.I)

# « si » conditionnel est suivi d'un déterminant ou d'un pronom. « si peu »,
# « si bien », « si rapide » sont des intensifs et ne sont pas des conditions.
DETERMINANT = (r"(?:le|la|les|l'|un|une|des|du|de|vous|il|elle|on|ce|cet|cette|ces"
               r"|votre|vos|leur|leurs|ils|elles|aucun|aucune|plusieurs|tout|toute"
               r"|toutes|tous|sqlpipe|la\s+commande)")
CONDITION_EN_FIN = re.compile(
    rf"\w[^.!?\n]{{3,}}\s(?:si\s+{DETERMINANT}\b|(?:lorsque|lorsqu'|quand)\s)", re.I)
# La règle 5.4 vise la condition placée après un ORDRE. « Le service s'arrête
# quand le port est fermé » est une description, pas une instruction : la
# proposition principale ne contient aucun ordre. Le contrôle ne se déclenche
# donc que si la phrase commence par un infinitif ou un impératif.
MOT_NON_VERBE = r"(?:notre|votre|autre|autres|chaque|entre|quatre|libre|propre|ordre)"
INSTRUCTION_DEBUT = re.compile(
    rf"^\W*(?!{MOT_NON_VERBE}\b)[\wéèêàâîôûç-]*(?:er|ir|re|oir|ez)\b", re.I)
DEBUT_CONDITION = re.compile(
    rf"^(?:si\s+{DETERMINANT}\b|(?:lorsque|lorsqu'|quand)\b)", re.I)

ANGLICISME = re.compile(
    r"\b(?:supporte(?:r|nt|z)?|supporté(?:e|s|es)?|librairie|digital(?:e|es|s)?|"
    r"initier|opportunité|impacter|packager|monitorer|checker|switcher)\b"
    r"|\badresser\s+(?:un|le|ce)\s+problème\b", re.I)

TUTOIEMENT = re.compile(r"\b(?:tu|toi)\b", re.I)

# Le groupe capturant porte un radical fixe : deux orthographes d'un même mot
# doivent donner un seul radical, sinon la rotation est comptée à tort.
ROTATION_SETS = [
    ("verification", re.compile(r"\b(vérifi|contrôl|valid|s'assur)", re.I)),
    ("configuration", re.compile(r"\b(configuration|paramètre|réglage|option)s?\b", re.I)),
    ("execution", re.compile(r"\b(lanc|exécut|démarr)", re.I)),
    ("suppression", re.compile(r"\b(supprim|efface|retir|détrui)", re.I)),
]


def normalize(text):
    text = APOSTROPHE.sub("'", text)
    text = ESPACE_INSECABLE.sub(" ", text)
    return text


def strip_code(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", " CODESPAN ", text)  # un mot, règle 8.6
    text = re.sub(r"^#+\s.*$", " ", text, flags=re.M)  # titres exemptés (8.6)
    text = re.sub(r"https?://\S+", " URL ", text)
    return text


def sentences(text):
    text = re.sub(r"^\s*([-*]|\d+\.)\s+", "", text, flags=re.M)  # puces
    parts = re.split(r"(?<=[.!?:])\s+", text)
    return [p.strip() for p in parts if len(p.strip().split()) >= 2]


def lint(text, text_type):
    body = strip_code(normalize(text))
    sents = sentences(body)
    limit = LIMITS[text_type]
    lengths = [len(s.split()) for s in sents]
    counts = {}
    counts["phrase_trop_longue"] = sum(1 for n in lengths if n > limit)
    counts["point_virgule"] = body.count(POINT_VIRGULE)
    counts["abreviation"] = len(ABREVIATION.findall(body))
    counts["subjonctif"] = len(SUBJONCTIF.findall(body))
    counts["temps_compose"] = len(TEMPS_COMPOSE.findall(body))
    counts["participe_present"] = len(PARTICIPE_PRESENT.findall(body))
    counts["conditionnel"] = len(CONDITIONNEL.findall(body))
    counts["passif"] = len(PASSIF.findall(body))
    counts["nominalisation"] = len(NOMINALISATION.findall(body))
    counts["slop_fr"] = len(SLOP_FR.findall(body))
    counts["condition_en_fin"] = sum(
        1 for s in sents if INSTRUCTION_DEBUT.match(s)
        and CONDITION_EN_FIN.search(s) and not DEBUT_CONDITION.match(s))
    rotation = 0
    for _, rx in ROTATION_SETS:
        stems = {m.group(1).lower() for m in rx.finditer(body)}
        if len(stems) > 1:
            rotation += len(stems) - 1
    counts["rotation_synonymes"] = rotation
    counts["anglicisme"] = len(ANGLICISME.findall(body))
    counts["tutoiement"] = len(TUTOIEMENT.findall(body))
    words = max(1, len(body.split()))
    total = sum(counts.values())
    return {
        "type": text_type,
        "words": words,
        "sentences": len(sents),
        "mean_sentence_words": round(sum(lengths) / max(1, len(lengths)), 1),
        "longest_sentence_words": max(lengths, default=0),
        "violations": counts,
        "violations_total": total,
        "violations_per_100w": round(100.0 * total / words, 2),
    }


SLOP_FIXTURE = """Il est important de noter que notre solution robuste permet de gérer les
erreurs de manière transparente au niveau de la couche réseau, en offrant une prise en
compte de tous les cas ; vous devriez vérifier vos identifiants, et il conviendrait aussi
de contrôler la configuration, ex. le délai d'attente. Le fichier a été supprimé par le
service et tu dois attendre. Relancer l'exécution si le problème persiste. Il faut que vous
configuriez la librairie avant de procéder à la vérification des paramètres."""

CLEAN_FIXTURE = """Le service copie les tables Postgres vers S3. Il utilise un fichier de configuration.

Avant de lancer la commande, s'assurer que les identifiants AWS sont corrects.
Si les identifiants sont incorrects, S3 refuse le transfert."""


def self_test():
    slop = lint(SLOP_FIXTURE, "procedural")
    clean = lint(CLEAN_FIXTURE, "procedural")
    assert slop["violations"]["phrase_trop_longue"] >= 1, slop
    assert slop["violations"]["point_virgule"] == 1, slop
    assert slop["violations"]["abreviation"] >= 1, slop
    assert slop["violations"]["subjonctif"] >= 1, slop
    assert slop["violations"]["temps_compose"] >= 1, slop
    assert slop["violations"]["participe_present"] >= 1, slop
    assert slop["violations"]["conditionnel"] >= 2, slop
    assert slop["violations"]["passif"] >= 1, slop
    assert slop["violations"]["nominalisation"] >= 2, slop
    assert slop["violations"]["slop_fr"] >= 4, slop
    assert slop["violations"]["condition_en_fin"] >= 1, slop
    assert slop["violations"]["rotation_synonymes"] >= 2, slop
    assert slop["violations"]["anglicisme"] >= 1, slop
    assert slop["violations"]["tutoiement"] >= 1, slop
    assert clean["violations_total"] == 0, clean
    print("self-test OK:", slop["violations_total"],
          "violations dans le texte bavard, 0 dans le texte propre")


def main():
    args = sys.argv[1:]
    if "--self-test" in args:
        self_test()
        return
    text_type = "descriptive"
    if "--type" in args:
        text_type = args[args.index("--type") + 1]
    src = args[-1]
    text = sys.stdin.read() if src == "-" else open(src).read()
    print(json.dumps(lint(text, text_type), indent=2))


if __name__ == "__main__":
    main()
