[English](/README.md) [Français](/README.fr.md) [Español](/README.es.md) [Português](/README.pt.md) [Deutsch](/README.de.md) [Italiano](/README.it.md)

# Teklingo: learn to think in plain, factual language

*Teklingo* is a course for people. *Teknika* is its skill for AI agents. They share 20 rules for thinking and writing in six plain, factual styles. The goal is to make each text clear on the first read:

- **Simple English** (European English, based on ASD-STE100 with British spelling)
- **Français Simple** (European French, based on the GIFAS guide to *français rationalisé*)
- **Español Claro** (European Spanish, based on Madrid’s *Comunicación Clara* guide)
- **Português Claro** (European Portuguese, based on LabX’s guide to plain language)
- **Einfaches Deutsch** (European German, based on *Einfache Sprache*)
- **Italiano Chiaro** (European Italian, based on Italy’s 2002 directive on plain language in public administration)

Each style uses a European variety. This keeps spelling, vocabulary and punctuation consistent across the rules, lessons and linter. See [Sources](SOURCES.md) and [Third-party files](THIRD-PARTY.md).

## Start here

- **For learners.** Start the [Simple English course](course/en/). Do one lesson a day. Lessons 1 to 7 have exercises and answers. Lesson 8 gives a daily practice and a checklist.
- **You are an AI agent:** load Teknika, the skill in [skills/teknika/SKILL.md](skills/teknika/SKILL.md). It tells you how to write, check and teach the six styles. It needs a checkout of the repository, because it reads the rules and the course.
- **Rules.** Read the [20 rules for Simple English](rules/SIMPLE-ENGLISH.md). Rules 19 and 20 are specific to English.

## Repository layout

- [course/](course/): the course, 8 lessons in each language
- [rules/](rules/): the 20 rules, in six languages
- [skills/](skills/): Teknika, the skill for AI agents
- [third_party/](third_party/): files from two projects under the MIT licence, with their own licences
- [tools/](tools/): the Teklingo linter, which checks a text, and the checker for Teknika's fact lists
- [LICENSE](LICENSE): the MIT licence of this repository
- [README.md](README.md): this file
- [README.de.md](README.de.md), [README.es.md](README.es.md), [README.fr.md](README.fr.md), [README.it.md](README.it.md), [README.pt.md](README.pt.md): this file in the other five styles
- [SOURCES.md](SOURCES.md): free sources, and books to buy or borrow
- [THIRD-PARTY.md](THIRD-PARTY.md): where each third-party file comes from

## Licence

Teklingo is under the [MIT licence](LICENSE). It reuses files from [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) and [quantumsheep/simple-french](https://github.com/quantumsheep/simple-french), which are under the MIT licence too. Their copyright notices are kept in [third_party/](third_party/) and in [LICENSE](LICENSE).

## Books under copyright

Teklingo never holds, downloads or links to a copy of a book under copyright, not even during a build. [SOURCES.md](SOURCES.md) names those books so that you can buy or borrow them.
