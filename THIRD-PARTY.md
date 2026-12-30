# Third-party files

Teklingo reuses files from two projects under the MIT licence. Each folder keeps its original `LICENSE` file with its copyright notices, as the MIT licence requires. The [third-party folder](skills/teknika/resources/third_party/) contains the files listed below. Our own notes about them are in [README.md](README.md) and in [SKILL.md](skills/teknika/SKILL.md).

| Folder | Source | Commit | Copyright | Licence |
|---|---|---|---|---|
| [third_party/simple-english/](skills/teknika/resources/third_party/simple-english/) | [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) | `300432a9e4c473229a7049ab61b8ca2522d9214c` | Copyright (c) 2026 AminBlg | [MIT](skills/teknika/resources/third_party/simple-english/LICENSE) |
| [third_party/simple-french/](skills/teknika/resources/third_party/simple-french/) | [quantumsheep/simple-french](https://github.com/quantumsheep/simple-french) | `f6b679498e8baf75d7d096dead3d6ac68d81ddb2` | Copyright (c) 2026 AminBlg, Copyright (c) 2026 Nathanael Demacon | [MIT](skills/teknika/resources/third_party/simple-french/LICENSE) |

Teknika uses `guide.md` for each third-party `SKILL.md` so that agents load Teknika by default.
Its copies update references to these filenames and use a single final newline in Markdown files.

Files taken from each project:

- **simple-english:** `skills/simple-english/SKILL.md` and `skills/simple-english/references/` (copied to the folder's root), `examples/before-after.md`, and `evals/ste_lint.py` with its word list `evals/slop.tsv` (both copied to `tools/`, because the linter reads the word list from its own folder).
- **simple-french:** `skills/simple-french/SKILL.md` and `skills/simple-french/references/` (copied to the folder's root), `examples/before-after.md`, and `evals/fr_lint.py` (copied to `tools/`).

## How these files differ from our own rules

The two projects write technical documentation, such as manuals and README files. They follow ASD-STE100, the controlled English of aircraft manuals, and the GIFAS *français rationalisé*. Our rules (in [rules/](skills/teknika/resources/rules/)) are for plain, factual texts for any reader. Where the two disagree, our rules win:

- **Spelling.** simple-english uses American spelling. Our Simple English uses British spelling (organisation, programme, licence).
- **Modal verbs.** simple-english bans "should", "would", "may", "might" and "could" in documents. Our rules allow them when a source uses them, because removing them can change what is true (rule 5).
- **Verb forms in French.** simple-french uses the infinitive for instructions ("Installer la pompe.") and the present for dated facts, even past ones. Our Français Simple uses the passé composé for past facts and the present for what is true now (rule 15).

Use the third-party files for their word lists, their checklists and their linters. Use our rules for the style itself. Do not install the two third-party guides as skills next to ours. An agent that loads them alone applies their rules instead of ours (American spelling, no modal verbs).

Some copied files link to upstream files that are not copied here, for example `../evals/results/` in [before-after.md](skills/teknika/resources/third_party/simple-french/before-after.md). Those links work only in the upstream repositories.

## Tools

`tools/ste_lint.py` and `tools/fr_lint.py` count mechanical problems with regular expressions: long sentences, semicolons, contractions, filler words. They only use the Python standard library. Their authors say it clearly: a count is not a verdict, and no tool can say that a text is plain.

Some counts do not apply to our rules. Ignore them:

- `ste_lint.py`: `banned_modal` for a modal verb that the source uses (rule 5), and `trailing_condition`.
- `fr_lint.py`: `temps_compose` (rule 15 asks for the passé composé), `conditionnel` for a verb such as « pourrait » that the source uses (rule 5), and `condition_en_fin`.

```sh
python3 skills/teknika/resources/third_party/simple-english/tools/ste_lint.py --type descriptive my-text.md
python3 -X utf8 skills/teknika/resources/third_party/simple-french/tools/fr_lint.py --type descriptive mon-texte.md
```

`-X utf8` makes Python read the file as UTF-8 on every system. `fr_lint.py` otherwise uses the system's default encoding, which can misread French accents on Windows.

## Legal sources

The [Teknika legal guide](skills/teknika/legal.md) links to the publisher first. It also links to [local copies](skills/teknika/resources/third_party/legal-sources/) where a public archive could not serve the cited text. We retrieved these documents on 2026-12-15. Check the original for amendments and corrections.

Teklingo's MIT licence does not cover these source files. The text files identify their sources and reproduce the cited passages. We omitted site navigation, scripts and session data. We trimmed surrounding white space. The headings and English notes are ours.

| Publisher | Local copy | Source and reuse |
|---|---|---|
| Cour de cassation | [23-16.762, paragraphs 16 to 18](skills/teknika/resources/third_party/legal-sources/fr-23-16762.txt) and [25-81.031, paragraphs 9 and 10](skills/teknika/resources/third_party/legal-sources/fr-25-81031.txt) | The court publishes both decisions through [Judilibre](https://www.courdecassation.fr/conditions-generales-dutilisation-pour-la-reutilisation-des-donnees-issues-des-decisions-de-justice) under the [Licence Ouverte 2.0](https://www.data.gouv.fr/pages/legal/licences/etalab-2-0). |
| Bundesgerichtshof | [VI ZR 262/21](skills/teknika/resources/third_party/legal-sources/bgh-vi-zr-262-21.pdf) and [VI ZR 87/24](skills/teknika/resources/third_party/legal-sources/bgh-vi-zr-87-24.pdf) | The PDFs match the court's [2023 decision](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/VI_ZS/2021/VI_ZR_262-21.pdf?__blob=publicationFile&v=1) and [2024 decision](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/VI_ZS/2024/VI_ZR__87-24.pdf?__blob=publicationFile&v=1) byte for byte. See [section 5(1) UrhG](https://www.gesetze-im-internet.de/urhg/__5.html). |
| Areios Pagos | [Decision 594/2025](skills/teknika/resources/third_party/legal-sources/gr-594-2025.txt) | The extract covers article 920. See [Greek Law 2121/1993, article 2(5)](https://opi.gr/vivliothiki/nomos-2121-1993/). |
| Ukrainian courts | [Civil Code article 277](skills/teknika/resources/third_party/legal-sources/ua-civil-code-277.txt), [article 302](skills/teknika/resources/third_party/legal-sources/ua-civil-code-302.txt) and [Law on Information articles 29 to 31](skills/teknika/resources/third_party/legal-sources/ua-information-29-31.txt) | These are statutory extracts from court websites. The older copy of article 277 still includes repealed paragraph 3. See [Law 2811-IX, article 8(1)(3)](https://zakon.rada.gov.ua/laws/show/2811-20#Text). |
| Supreme Court of Ukraine | [Case 910/14711/24](skills/teknika/resources/third_party/legal-sources/ua-910-14711-24.txt) | We quote one sentence from the court's [news report](https://www.supreme.court.gov.ua/press/news/1998629/) to explain the distinction between linking to a report and adopting its contents. The court retains its rights in the report. |
