# Lesson 8: Daily practice and mastery

All rules.

## Daily practice (15 minutes)

1. **Read (5 minutes).** Read one short text written in plain English. The list in [SOURCES.md](../../SOURCES.md) gives free sources.
2. **Rewrite (5 minutes).** Take one paragraph from a complex text (a news article, an official report, a work email). Rewrite it in Simple English.
3. **Check (5 minutes).** Use the checklist below. Then run the linter:

   ```sh
   python3 skills/teknika/resources/tools/teklingo_lint.py my-text.md
   ```

   An error is always a mistake. A warning shows a word to check: it is not always a mistake. A count is not a verdict.

4. **Once a week,** do the same paragraph in Français Simple ([course/fr/](../fr/)). Compare the two versions. They must say exactly the same thing.

## The checklist

- [ ] Each sentence answers: who, did what, when, how much, according to whom?
- [ ] No motive that the source does not give.
- [ ] No "reportedly", "allegedly", "is said to".
- [ ] Every "about", "at least", "in 2023" from the source is still there.
- [ ] No verb or adjective that judges (claimed, admitted, failed, disaster, finally).
- [ ] Everyday words. Technical words explained once.
- [ ] One word for one thing, from start to end.
- [ ] Labels chosen once and used the same way. Established names. Names of people not translated.
- [ ] One fact per sentence. No sentence over 25 words, unless accuracy needs it.
- [ ] No semicolons, no dashes used as punctuation, no "e.g.", "i.e." or "etc.".
- [ ] Active voice, unless the source does not name the actor. Simple past or present, unless the source's meaning needs another tense.
- [ ] "You" for the reader. ISO dates when a date must be exact.
- [ ] No contractions. British spelling.

## Levels

| Level | You can |
|---|---|
| 1. Beginner | Find the problems in a text when you use the checklist. |
| 2. Writer | Rewrite a paragraph with no checklist problem in 10 minutes. |
| 3. Thinker | Write a first draft that passes the checklist with one or two fixes. |
| 4. Master | Rewrite a complex official text, keep every qualifier, and get the same facts in Simple English and Français Simple. |

A good test for level 4: give your version and the original to another person. You can also give them to an AI agent with the Teknika skill ([skills/teknika/](../../skills/teknika/)). Ask them to list every fact in each text. The two lists must be the same.
