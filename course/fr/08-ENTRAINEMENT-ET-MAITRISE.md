# Leçon 8 : Entraînement quotidien et maîtrise

Toutes les règles.

## Entraînement quotidien (15 minutes)

1. **Lire (5 minutes).** Lisez un texte court écrit en français clair. La liste de [SOURCES.md](../../SOURCES.md) donne des sources gratuites.
2. **Réécrire (5 minutes).** Prenez un paragraphe d'un texte compliqué (un article de presse, un rapport officiel, un courriel de travail). Réécrivez-le en Français Simple.
3. **Vérifier (5 minutes).** Utilisez la liste ci-dessous. Lancez ensuite l'outil de vérification :

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py --lang fr mon-texte.md
   ```

   Une erreur est toujours une faute. Un avertissement montre un mot à vérifier : ce n'est pas toujours une faute. Un compte n'est pas un verdict.

4. **Une fois par semaine,** faites le même paragraphe en Simple English ([course/en/](../en/)). Comparez les deux versions. Elles doivent dire exactement la même chose.

## La liste de contrôle

- [ ] Chaque phrase répond à : qui, a fait quoi, quand, combien, selon qui ?
- [ ] Pas de motif que la source ne donne pas.
- [ ] Pas de conditionnel journalistique, pas de « selon certaines informations ».
- [ ] Chaque « environ », « au moins », « en 2023 » de la source est encore là.
- [ ] Pas de verbe ni d'adjectif qui juge (prétendre, avouer, échouer, désastre, enfin).
- [ ] Des mots courants. Les mots techniques sont expliqués une fois.
- [ ] Un mot pour une chose, du début à la fin.
- [ ] Des étiquettes choisies une fois et toujours utilisées de la même façon. Les noms établis. Les noms de personnes ne sont pas traduits.
- [ ] Pas de nominalisations en chaîne.
- [ ] Une information par phrase. Pas de phrase de plus de 25 mots, sauf si l'exactitude l'exige.
- [ ] Pas de point-virgule, pas de tiret comme ponctuation, pas de « p. ex. », « c.-à-d. » ou « etc. ».
- [ ] Voix active, sauf si la source ne nomme pas l'acteur. Passé composé ou présent, sauf si le sens de la source demande un autre temps. Pas de passé simple. Pas de subjonctif quand une autre tournure existe.
- [ ] Le vouvoiement pour le lecteur. Des dates ISO quand une date doit être exacte.
- [ ] Étiquettes accordées. Typographie française.

## Les niveaux

| Niveau | Vous savez |
|---|---|
| 1. Débutant | Trouver les problèmes d'un texte avec la liste de contrôle. |
| 2. Rédacteur | Réécrire un paragraphe sans problème de la liste en 10 minutes. |
| 3. Penseur | Écrire un premier jet qui passe la liste avec une ou deux corrections. |
| 4. Maître | Réécrire un texte officiel compliqué, garder chaque précision, et obtenir les mêmes faits en Français Simple et en Simple English. |

Un bon test pour le niveau 4 : donnez votre version et l'original à une autre personne. Vous pouvez aussi les donner à un agent d'IA avec la compétence (skill) Teknika ([skills/teknika/](../../skills/teknika/)). Demandez-lui la liste de chaque fait dans chaque texte. Les deux listes doivent être les mêmes.
