# Third-party files

Teklingo reuses files from two projects under the MIT licence. Each folder keeps its original `LICENSE` file with its copyright notices, as the MIT licence requires. We did not change these files. Our own notes about them are in [README.md](README.md) and in [skills/teknika/SKILL.md](skills/teknika/SKILL.md).

| Folder | Source | Commit | Copyright | Licence |
|---|---|---|---|---|
| [third_party/simple-english/](third_party/simple-english/) | [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | `300432a9e4c473229a7049ab61b8ca2522d9214c` | Copyright (c) 2026 AminBlg | [MIT](third_party/simple-english/LICENSE) |
| [third_party/simple-french/](third_party/simple-french/) | [quantumsheep/simple-french](https://github.com/quantumsheep/simple-french) | `f6b679498e8baf75d7d096dead3d6ac68d81ddb2` | Copyright (c) 2026 AminBlg, Copyright (c) 2026 Nathanael Demacon | [MIT](third_party/simple-french/LICENSE) |

Files taken from each project:

- **simple-english:** `skills/simple-english/SKILL.md` and `skills/simple-english/references/` (copied to the folder's root), `examples/before-after.md`, and `evals/ste_lint.py` with its word list `evals/slop.tsv` (both copied to `tools/`, because the linter reads the word list from its own folder).
- **simple-french:** `skills/simple-french/SKILL.md` and `skills/simple-french/references/` (copied to the folder's root), `examples/before-after.md`, and `evals/fr_lint.py` (copied to `tools/`).

## How these files differ from our own rules

The two projects write technical documentation, such as manuals and README files. They follow ASD-STE100, the controlled English of aircraft manuals, and the GIFAS *français rationalisé*. Our rules (in [rules/](rules/)) are for plain, factual texts for any reader. Where the two disagree, our rules win:

- **Spelling.** simple-english uses American spelling. Our Simple English uses British spelling (organisation, programme, licence).
- **Modal verbs.** simple-english bans "should", "would", "may", "might" and "could" in documents. Our rules allow them when a source uses them, because removing them can change what is true (rule 5).
- **Verb forms in French.** simple-french uses the infinitive for instructions ("Installer la pompe.") and the present for dated facts, even past ones. Our Français Simple uses the passé composé for past facts and the present for what is true now (rule 15).

Use the third-party files for their word lists, their checklists and their linters. Use our rules for the style itself. Do not install the two third-party `SKILL.md` files as skills next to ours. An agent that loads them alone applies their rules instead of ours (American spelling, no modal verbs).

Some copied files link to upstream files that are not copied here, for example `../evals/results/` in `third_party/simple-french/before-after.md`. Those links work only in the upstream repositories.

## Tools

`tools/ste_lint.py` and `tools/fr_lint.py` count mechanical problems with regular expressions: long sentences, semicolons, contractions, filler words. They only use the Python standard library. Their authors say it clearly: a count is not a verdict, and no tool can say that a text is plain.

Some counts do not apply to our rules. Ignore them:

- `ste_lint.py`: `banned_modal` for a modal verb that the source uses (rule 5), and `trailing_condition`.
- `fr_lint.py`: `temps_compose` (rule 15 asks for the passé composé), `conditionnel` for a verb such as « pourrait » that the source uses (rule 5), and `condition_en_fin`.

```sh
python3 third_party/simple-english/tools/ste_lint.py --type descriptive my-text.md
python3 -X utf8 third_party/simple-french/tools/fr_lint.py --type descriptive mon-texte.md
```

`-X utf8` makes Python read the file as UTF-8 on every system. `fr_lint.py` otherwise uses the system's default encoding, which can misread French accents on Windows.
