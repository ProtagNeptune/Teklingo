---
name: teknika
description: Write, rewrite, check or teach plain, factual text in Simple English, Français Simple, Español Claro, Português Claro, Einfaches Deutsch, Italiano Chiaro and 42 more European editions listed in LANGUAGES.md (20 mirrored rules). Use when asked for one of these styles, plain or neutral factual wording in a European language, a faithful pair of texts in two of these languages, or a lesson or exercise in any of these styles.
license: MIT
metadata:
  version: "2.0.0"
  languages: sq eu bs br bg ca hr cs da nl en et fo fi fr gl de el hu is ga it la lv lt lb mk mt cnr se nb nn pl pt oc-provenc-grclass oc-provenc-grmistr ro rm sco gd sr sk sl es sv uk cy fy
  based-on: AminBlg/SimpleEnglish (MIT), quantumsheep/simple-french (MIT)
---

# Teknika: plain, factual text in 48 European editions

Teknika is Teklingo's skill for AI agents. The course for people, in `course/`, teaches the same 20 rules.

Teklingo has 48 editions: plain, factual styles such as Simple English, Français Simple, Español Claro, Português Claro, Einfaches Deutsch and Italiano Chiaro. [LANGUAGES.md](LANGUAGES.md) lists all 48, with their codes. A reader who is not an expert, or whose first language is not the text's language, understands each text on one read. Each sentence states one fact that a source supports. Write each style's display name exactly as LANGUAGES.md gives it, with the same capitals and small letters: "Simple English", "Jasan bosanski".

Each edition has one rules file with the full rules and examples. The files are in `rules/` at the root of the repository: `rules/SIMPLE-ENGLISH.md`, `rules/FRANCAIS-SIMPLE.md` and 46 more. All the files have the same 20 numbered rules. The short rules below give English and French examples. The rules files give the examples for each language. Rules 15, 17, 19 and 20 differ most by language.

Before you write in a language, open two files: its entry in LANGUAGES.md, and its rules file. For each edition, LANGUAGES.md gives the rules file and the course folder. It also gives the tenses (rule 15), the form of address (rule 17) and short rules 19 and 20. Read the rules file before your first text in that language in a session. Never cite a rule number from memory: open the file. This skill expects a checkout of the repository. If you cannot open the rules file, use the short rules below and the entry in LANGUAGES.md. Say in your reply that you could not open the full rules. Then cite the short rule numbers below when you check a text. Without the course, teach from the short rules and write your own exercises, marked as invented.

## The 20 rules, short

Facts:

1. Write facts, with their source. Who did what, when, according to whom.
2. Numbers, not adjectives.
3. No motive or intention that the source does not state.
4. Nothing unverified. EN: no "reportedly", "allegedly", "is said to". FR: no journalistic conditional (« aurait »), no « selon certaines informations ». A condition or an uncertainty that the source states stays ("may", « pourrait »).
5. Keep every qualifier that makes the statement true ("about", "at least", "in 2023").

Words:

6. Neutral verbs: said, stated / dire, déclarer, indiquer. Never claimed, admitted / prétendre, avouer.
7. No words that judge: scandal, disaster, finally, only (on a figure), record (unless the source uses it about a figure) / scandale, désastre, enfin, seulement, record.
8. Everyday words, no filler. FR: no chains of nominalisations.
9. Explain a technical term at first use, in a few words.
10. One word, one meaning, for the whole text.
11. Fix key labels once and never vary them.
12. Established name in the page's language (NATO / OTAN). Never translate names of people. Titles stay as published.

Sentences:

13. One fact per sentence, at most 25 words. Accuracy wins over length.
14. Active voice, actor named. Passive only when the source does not say who acted. Never invent an actor.
15. EN: simple past for events, present for what is true now. FR: passé composé and present. No passé simple, no subjunctive when avoidable. LANGUAGES.md gives the tenses of each language.
16. No semicolons, no dashes as punctuation, no `e.g.` / `i.e.` / `etc.` / `p. ex.` / `c.-à-d.`
17. Address the reader directly, in the form that the language's rules file sets: "you" / « vous ». LANGUAGES.md gives the form of each language.
18. ISO dates (YYYY-MM-DD) when a date must be exact.

Language-specific:

- EN 19: no contractions. EN 20: British spelling (organisation, programme, licence).
- FR 19: labels agree with their noun (une promesse « Tenue »). FR 20: French typography (« », non-breaking space before `:` `;` `?` `!`, inside « », between thousands and before %, decimal comma: 1,9 %).
- Every other edition: rules 19 and 20 are in its entry in LANGUAGES.md, and in full in its rules file.

Text that is not yours stays as it is: quotes word for word, names of people, titles of documents, publishers, identifiers, URLs, code.

## Facts as statements

Before you write, and again after, list the facts as statements in a small logic notation. This list is for you. Show it only when a person asks for it. Readers never see it.

One statement holds one fact. Number them F1, F2, and so on.

| Notation | Meaning | Rule |
|---|---|---|
| `verb(actor, object, …)` | an action: `built(government, homes, figure=40000, by=2022-12-31)` | 1, 2 |
| `noun(object, …)` | a state: `target(homes, figure=100000)` | 1, 2 |
| `actor=?` | the source does not say who acted, so the passive stays: `opened(actor=?, bridge, in=2025-05-20)` | 14 |
| `according_to(source, P)` | a document states P: a report, a dataset, a ruling | 1, 3 |
| `said(person, P)` | a person or a body said P | 1, 3, 6 |
| `according_to(?, P)` | hearsay with no named source: "reportedly", « aurait » | 4 |
| `in=2023`, `by=2022-12-31`, `place=…` | a date, a deadline, a place | 5, 18 |
| `figure≈10%`, `figure≥3`, `figure≤5`, `figure=upto(5000)` | about, at least, at most, up to | 5 |
| `all(X)`, `most(X)`, `some(X)`, `none(X)`, `count(9, 13, X)` | all, most, some, none, 9 of the 13 | 5 |
| `not(P)` | P did not happen, or is not true. `not` covers only what is inside its brackets | 5 |
| `may(P)`, `if(C, P)` | an uncertainty or a condition that the source states | 4, 5 |
| `invented(P)` | an invented example, for teaching only | |

Rules for the list:

- A claim that is not an established fact sits inside `according_to(…)` or `said(…)` (rule 1). An established fact can stand alone.
- A motive or an intention sits inside `said(…)`, or inside `according_to(…)` when a document states it (rule 3). It never stands alone.
- Hearsay stays `according_to(?, …)`. Never write it as a fact (rule 4).
- Each qualifier of the source becomes an operator. "About 10%" is `figure≈10%`, never `figure=10%`.
- A condition or an uncertainty stays attached to the claim it qualifies: `may(rise(cost))`, not `rise(cost)`.
- `not` goes around exactly what the source denies. `not(met(government, all(targets)))` means that at least one target was missed. It is not `met(government, none(targets))`.
- Quotes stay in the source's language. For names, use one identifier per person, body or place, the same in every language: `nato` for NATO and OTAN (rule 12). Write numbers the same way in every language: `1.9` for 1.9 and 1,9.

Example (invented source): "An audit report says that the government built 40,000 homes by the 2022-12-31 deadline. The report gives a target of 100,000. The housing minister said that the pandemic delayed construction. The report also says that the government did not meet all its targets."

```
F1: according_to(audit_report, built(government, homes, figure=40000, by=2022-12-31))
F2: according_to(audit_report, target(homes, figure=100000))
F3: said(housing_minister, delayed(pandemic, construction))
F4: according_to(audit_report, not(met(government, all(targets))))
```

The French source « Un rapport d'audit indique que le gouvernement a construit 40 000 logements au plus tard à l'échéance du 2022-12-31 » gives the same F1. The identifiers do not depend on the language.

Use the list in three ways:

1. **Before you write,** list the facts of the source. Draft from the list. Each sentence carries one statement, or two that cannot be split (rule 13).
2. **After you write,** list the facts of your draft again, from the draft only. Do not copy the first list. Then compare the two lists:
   - a statement in the draft but not in the source: you added a fact. Remove it, or find its source.
   - a statement in the source but not in the draft: you lost a fact. Put it back, or say in your reply why you left it out.
   - the same statement with another operator: you changed a qualifier (`≈` became `=`, `most` became `all`, `not(… all …)` became `none`). Restore the source's operator.
   - the same statement without its `according_to(…)` or `said(…)`: you dropped the attribution. Put it back, unless the fact is established (rule 1).
3. **For a pair (two languages),** list the facts of each text separately, with the same identifiers. Then compare the lists. They must be the same.

`tools/facts.py` does the mechanical part of this. Write each list in a text file, one statement per line. `python3 tools/facts.py check list.txt` checks that each statement is well formed. `python3 tools/facts.py compare source.txt draft.txt` lists the facts added or lost, the qualifiers changed and the attributions dropped. It compares the statements as written, so use the same identifiers in both lists.

The comparison checks that a text says what its source says. It does not check that the source is right. When the two lists differ, read the source again before you change the text: the error can also be in your list. The list does not show judging words. Check rules 6 and 7 separately.

## Write or rewrite

1. **List the facts first,** as statements (see "Facts as statements" above): actor, action, date, figure, source, and each qualifier. This is the "thinking" step. Do not skip it.
2. **Draft from the list,** one fact per sentence, in order of time or importance.
3. **Self-check** against the checklist below.
4. **Compare** the fact list of your draft with the fact list of the source or the original ("Facts as statements", use 2). Every fact and qualifier of the original is in your version, and nothing is added. If the original states a judgement or a motive without a source, leave it out and say so in your reply.

## Write a pair (two languages)

The two texts say exactly the same thing: same attribution, figures, units, dates and qualifiers. Translate the facts, not the sentences. Then compare the fact lists of the two texts ("Facts as statements", use 3). A French text can need one more sentence to stay under 25 words. Use the established name in each language (rule 12), and apply each language's typography (rule 20 in LANGUAGES.md).

## Check a text

Report each problem as: rule number from the rules file, the exact text, a compliant rewrite. A judgement, a motive, an unattributed claim or a removed qualifier is a problem of accuracy (rules 1 to 7). A long sentence or a semicolon is a problem of style only. Say which kind each problem is. When a text has a source, compare the fact list of the source with the fact list of the text. Each difference that remains after you read the source again is a problem of accuracy (rules 1 to 5). Check rules 6 and 7 separately: the fact list does not show judging words.

Check the mechanical rules with the Teklingo linter first (standard library only):

```sh
python3 tools/teklingo_lint.py text.md
python3 tools/teklingo_lint.py --lang fr texte.md
```

`--lang` takes any code from LANGUAGES.md, such as `--lang es`, `--lang sv` or `--lang oc-provenc-grclass`. Without `--lang`, the linter guesses the language from the folder (`course/es/`) or the rules file's name. If the output shows broken characters, set the environment variable `PYTHONUTF8=1`.

An error is always a mistake. Errors cover rule 16 (semicolons, dashes used as punctuation, the abbreviations of each language), English rule 19 (contractions) and the rule-20 typography that is certain. That is French spaces, a missing Spanish ¿ or ¡, and a decimal point before a unit. In Greek, `;` is the question mark, so the linter does not count it as a semicolon. A warning shows a word or a pattern to check. Warnings cover rules 4, 6, 7, 8, 13 and 18, and some forms of rules 15, 17 and 19 in many languages. They also cover the rest of rule 20: spelling, quotation marks, digit groups, the space before %, and a dotted number that may be a decimal. Decide each one. The linter cannot check what needs the grammar of the sentence, such as the agreement of labels, verb aspect or initial mutations. Check these yourself, with the rules file. The third-party linters can also count problems:

```sh
python3 third_party/simple-english/tools/ste_lint.py --type descriptive text.md
python3 -X utf8 third_party/simple-french/tools/fr_lint.py --type descriptive texte.md
```

A count is not a verdict. No tool can say that a text is plain or fair. Say so when you report a count. The linters were written for technical manuals, so some counts do not apply to these rules. Ignore `banned_modal` (for a modal verb that the source uses) and `trailing_condition` in `ste_lint.py`. Ignore `temps_compose`, `conditionnel` (for a verb such as « pourrait » that the source uses) and `condition_en_fin` in `fr_lint.py`.

## Teach a person

The course has one folder for each edition, such as `course/en/` and `course/fr/`. LANGUAGES.md gives each folder. Each folder has the same 8 lessons. Lessons 1 to 7 have exercises and answers. Lesson 8 gives a daily practice and a checklist. When a person asks to learn or practise:

1. Ask which language, or use the language they write in.
2. Give one lesson's idea in a few sentences, then its exercises. Do not show the answers before they try.
3. Grade their answer against the rules, not against the course's exact words. Name the rule for each fix.
4. Give one new sentence of the same kind, from a real or plainly invented context, until they get two right in a row.
5. Then suggest the daily practice of lesson 8.

## Self-check before you deliver

- Each sentence answers who, did what, when, how much, according to whom (as far as the source allows).
- Search for judging words (rules 6 and 7) and for hearsay (rule 4): "reportedly", « aurait », and the forms that the language's rule 4 names.
- Each qualifier from the source is still there.
- Count the words of the three longest sentences. Split any over 25 unless accuracy needs it.
- Search for `;` (not in Greek, where it is the question mark), `—`, and the abbreviations that the language's rule 16 names. EN: `e.g.`, `i.e.`, `etc.`, and `'` in contractions and American spellings. FR: `p. ex.`, `c.-à-d.`.
- Check the items of the language's rules 19 and 20 in LANGUAGES.md. These include the agreement of labels, the spelling norm and its letters, the quotation marks, the decimal separator, the digit groups and the space before %.
- Exact dates are ISO dates (YYYY-MM-DD).

## When the third-party skills disagree

`third_party/simple-english/SKILL.md` and `third_party/simple-french/SKILL.md` are skills for technical documentation (ASD-STE100, français rationalisé). Use their word lists and checklists. Where they differ from these rules, these rules win: British spelling, not American. Modal verbs ("may", "could") stay when a source uses them (rule 5). French past facts use the passé composé, not the present tense that simple-french uses for them (simple-french uses the infinitive only for instructions). Use the third-party skills as they are only when a person asks for technical documentation or names ASD-STE100.

## Limits

These rules are for facts, explanations and instructions. They remove persuasion, so they do not fit marketing copy, literature or speeches. Say so, and offer them for the factual parts.

For factual writing that must hold up in law, such as statements about named people or bodies, also load the [legal add-on](../teknika-addon/SKILL.md). Use `--legal` for extra warnings about accusations and verdicts.
