# Passe de vérification

Appliquer cette passe à chaque brouillon avant de le livrer. Les contrôles vont
du mécanique au jugement.

## Contrôles mécaniques (par recherche)

Chercher chaque motif dans le brouillon. Chaque occurrence hors bloc de code et
hors texte cité est une violation.

| Chercher | Violation | Correction |
|---|---|---|
| `que` suivi de `soit`, `ait`, `fasse`, `puisse`, `configuriez` | subjonctif (FR-3) | indicatif, ou `devoir` + infinitif |
| `a`, `ont`, `est`, `sont`, `avons`, `avez`, `a été`, `ont été`, `avait` + participe passé | temps composé (règle 3.4) | présent de l'indicatif : `a supprimé` → `supprime`, `ont échoué` → `échouent`, `est revenu` → `revient` |
| `-rait`, `-raient`, `il conviendrait`, `il serait souhaitable` | conditionnel (FR-4) | un fait, ou `devoir` |
| `, permettant`, `, offrant`, `, assurant`, `en utilisant` | participe présent ou gérondif (FR-5) | une nouvelle phrase avec un sujet réel |
| `est` / `sont` / `sera` + participe passé + `par` | passif avec agent (FR-7) | voix active |
| `procéder à`, `mise en œuvre de`, `la vérification de` | nominalisation (FR-6) | le verbe correspondant |
| `;` | point-virgule (règle 8.1) | deux phrases |
| `ex.`, `c.-à-d.`, `cf.`, `etc.` | abréviation (GR-6) | `par exemple`, `c'est-à-dire`, nommer les éléments |
| `au niveau de`, `permet de`, `afin de`, `robuste`, `notamment`, `simplement` | mot creux | supprimer, ou donner le fait |
| `si` / `lorsque` / `quand` en milieu de phrase | condition en fin (règle 5.4) | déplacer la condition au début, avec une virgule |
| `tu`, `toi`, `ton`, `ta` | tutoiement (FR-1) | vouvoiement |
| `supporter`, `librairie`, `digital`, `initier`, `impacter` | anglicisme (FR-11) | `prendre en charge`, `bibliothèque`, `numérique`, `lancer`, `avoir un effet sur` |
| `Etat`, `A partir de`, `Evitez` | accent absent sur une majuscule (FR-8) | `État`, `À partir de`, `Évitez` |

## Contrôles chiffrés

1. **Longueur de phrase.** Compter les mots de chaque phrase. Limite
   procédurale : 20 mots. Limite descriptive : 25 mots. Les notes suivent la
   limite descriptive. Les commandes entre accents graves, les nombres avec
   unité et les identifiants comptent pour un mot chacun (règle 8.6).
2. **Taille de paragraphe.** Six phrases au maximum (règle 6.6).
3. **Noms composés.** Toute chaîne de plus de trois mots se casse avec une
   préposition (règle 2.1).
4. **Instructions par phrase.** Une seule, sauf si les actions sont
   simultanées (règle 5.2).
5. **Formes verbales.** Chaque verbe est à l'infinitif, au présent de
   l'indicatif ou au futur de l'indicatif (règle 3.2). Le participe passé n'est
   qu'un adjectif (règle 3.3). Chaque fait daté est au présent, même quand la
   source le donne au passé composé. Le futur ne sert qu'à ce qui reste à
   faire.

## Contrôles de jugement

6. **Classement.** Chaque passage est clairement procédural ou clairement
   descriptif. Les procédures sont à l'infinitif, les descriptions ne le sont
   jamais.
7. **Voix.** Pour chaque phrase au passif : l'auteur de l'action est-il
   vraiment inconnu, et le passage est-il descriptif ? Sinon, passer à la voix
   active (règle 3.6).
8. **Place de la condition.** Chaque `si`, `lorsque` et `quand` se place devant
   son ordre, suivi d'une virgule (règle 5.4).
9. **Rotation de synonymes.** Un seul terme par concept dans tout le document
   (règles 1.11 et 9.4). Les termes retenus par défaut sont `s'assurer que`,
   `configuration`, `lancer`, `supprimer` et `afficher`. Tout autre membre de
   ces séries est une violation, sauf si le projet impose son propre terme.
10. **Avertissements.** L'ordre ou la condition vient en premier, le risque
    ensuite (règles 7.2 et 7.3).
11. **Grammaire complète.** Les articles sont présents, « que » est présent
    après « s'assurer », aucun style télégraphique (règles 4.2 et FR-12).
12. **Intouchables intacts.** Le code, les identifiants, les messages d'erreur
    cités et les noms propres sont inchangés. Aucun fait ne change, et aucune
    précision n'est inventée.

## Contrôle automatique

Le programme `evals/fr_lint.py` du dépôt compte les violations mécaniques de ce
tableau :

```
python3 evals/fr_lint.py --type procedural fichier.md
python3 evals/fr_lint.py --type descriptive fichier.md
```

Ce programme applique des expressions régulières, pas une analyse
grammaticale. Il sous-évalue le nombre réel de violations. Ses nombres sont
comparables entre deux textes. Ils ne sont pas un verdict de conformité.

## Quand vous signalez des violations (mode contrôle)

Pour chaque violation, donner trois éléments : le numéro de règle, le texte
fautif, la réécriture conforme.

Ne citer que les numéros de règle présents dans `SKILL.md`. Un numéro inventé
est précisément la faute que ce projet veut empêcher.

Terminer le rapport par cette phrase quand l'utilisateur demande la conformité :

> Aucun outil ne peut garantir la conformité au français rationalisé ou à
> ASD-STE100. La responsabilité finale revient au rédacteur. La norme ASD-STE100
> Issue 9 est un téléchargement gratuit sur asd-ste100.org. Le *Guide du
> français rationalisé* du GIFAS est un ouvrage publié.
