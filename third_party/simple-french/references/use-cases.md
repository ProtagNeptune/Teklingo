# Cas d'usage au-delà de la documentation

Le français rationalisé vient des manuels de maintenance aéronautique. Ses
propriétés - un sens par mot, phrases courtes, condition avant l'ordre -
valent pour tout texte où une erreur de lecture coûte cher. À la fin de
l'Issue 8 d'ASD-STE100, 64 % des utilisateurs enregistrés de la norme
travaillent hors de l'aéronautique et de la défense.

Chaque cas ci-dessous nomme le mode et les adaptations.

## Messages d'erreur et sortie de commande

Mode : procédural. C'est la cible la plus rentable. Un message d'erreur est une
instruction lue à deux heures du matin par un lecteur sous tension.

Schéma : dire l'état constaté. Quand la cause est connue, la donner. Donner
ensuite l'ordre qui corrige.

> **Avant :** Oups ! Une erreur est survenue lors de la tentative de connexion.
> Veuillez vérifier que vos identifiants sont correctement configurés et
> réessayer.
>
> **Après :** La connexion à la base échoue. Le mot de passe de l'utilisateur
> `app` est incorrect. Définir `DB_PASSWORD`, puis relancer la commande.

Le français produit par un modèle ajoute « Oups », « Veuillez » et une excuse.
Aucun des trois ne porte de fait. Les supprimer.

## Procédures d'exploitation et modes opératoires

Mode : procédural, proche du mode strict. C'est le terrain d'origine de la
langue contrôlée. Une procédure d'astreinte est un manuel de maintenance.

- Chaque étape à l'infinitif, une instruction par étape, conditions d'abord.
- Avertissements avant l'étape, ordre d'abord, risque ensuite.
- Limite de 20 mots appliquée sans exception. Un opérateur réveillé par une
  alerte lit chaque phrase une seule fois.

## Rapports d'incident et post-mortem

Mode : descriptif. Présent de l'indicatif seulement.

C'est le cas où le français dérive le plus. Le rapport d'incident français
emploie par défaut le passé composé et le conditionnel : « un incident aurait
affecté certains utilisateurs ». La doctrine interdit les deux formes, et une
chronologie au passé composé cache le moment des faits.

> **Avant :** Nous avons identifié un incident qui aurait pu affecter la
> capacité de certains utilisateurs à accéder au service.
>
> **Après :** Entre 14 h 02 et 14 h 31 UTC, 12 % des requêtes échouent. Un
> déploiement à 14 h 00 supprime l'étape de préchauffage du cache.

La langue contrôlée interdit l'atténuation. Le rapport dit ce qui est connu et
écrit « inconnu » pour le reste. Le résultat est plus honnête, parce que la
langue ne laisse plus de place au flou.

## Messages de commit et descriptions de fusion

Mode : corps descriptif, ligne de sujet à l'infinitif ou à l'impératif selon la
convention du projet. La convention existante correspond déjà à la doctrine :
une ligne de sujet courte, des faits simples dans le corps. Appliquer le
tableau des mots creux et la limite de 25 mots au corps. Supprimer « cette
demande de fusion vise à ».

## Journaux d'API et notes de version

Mode : descriptif. Une entrée, un changement, une phrase quand c'est possible.
Une entrée « Rupture : » suit le schéma d'avertissement, ordre d'abord :
« Mettre à jour les appels à `/v2/users`. Le champ `name` se divise en
`first_name` et `last_name`. »

## Instructions pour agents (prompts, AGENTS.md, skills)

Mode : procédural. Une invite système est une procédure exécutée par un lecteur
qui ne peut pas poser de question. C'est exactement le lecteur pour lequel la
langue contrôlée existe.

- Une instruction par phrase : chaque règle reste citable seule et devient
  difficile à n'appliquer qu'à moitié.
- Un mot, un sens : le modèle cesse de traiter « vérifier », « contrôler » et
  « valider » comme trois opérations différentes.
- Condition d'abord : « Si la compilation échoue, s'arrêter » vaut mieux qu'une
  condition finale, que les modèles laissent tomber.
- Pas de conditionnel : un modèle lit « il conviendrait de » comme une option.
  Écrire « devoir », ou supprimer la règle.

## Réponses types de support et pages d'état

Mode : descriptif, limite de 25 mots. Les lecteurs non natifs sont
majoritaires dans beaucoup de bases d'utilisateurs. Supprimer « nous vous prions de
bien vouloir nous excuser pour la gêne occasionnée ». Écrire : « L'API est
indisponible pendant 18 minutes. Les envois faits pendant cette période sont
enregistrés et seront traités aujourd'hui. »

## Préparation à la traduction et à la localisation

Mode : strict. La langue contrôlée sert aussi de pré-édition pour la traduction
automatique. Un sens par mot et une grammaire complète - articles, « que » -
suppriment la plus grande partie de l'ambiguïté de traduction.

Le français rationalisé existe pour cette raison précise : rendre la
documentation française traduisible vers le Simplified English sans retouche.
Si votre documentation est localisée, la langue contrôlée réduit le taux
d'erreur et le coût.

## Textes d'interface et états vides

Mode : procédural, limites de longueur strictes. Les boutons et les étiquettes
sont des noms techniques et sont exemptés. Le corps du texte suit les règles :
« Aucun projet. Créer un projet pour commencer. » À cette longueur, rien
d'autre ne survit.

## Là où la langue contrôlée ne convient pas

Pages de marketing, annonces de lancement, style de blog, écriture de marque.
La langue contrôlée supprime la persuasion par construction. Écrire ces textes
dans votre voix, puis appliquer ces règles à la documentation vers laquelle la
page renvoie.
