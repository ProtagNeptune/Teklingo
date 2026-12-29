# Contributing to Teklingo

## Review an edition

You can suggest a correction without installing any tools. [Find your language’s review issue](https://github.com/ProtagNeptune/Teklingo/issues?q=is%3Aissue%20is%3Aopen%20label%3Aneeds-human%20%22Fluent%20review%20wanted%22%20in%3Atitle) and name the edition you read. Norwegian and Provençal Occitan each have two editions.

1. Link to the passage in the [edition README, rules or course](README.md#languages).
2. Quote the wording you would change, suggest a replacement and explain why it reads better.
3. For an exercise, compare the answer with the source. Check who did what, the figures, dates, units and any uncertainty or conditions.
4. For a linter problem, include a short example, the message you saw and what you expected.

A partial review helps. Say which files you read and which questions remain open. For Latin, we welcome readers experienced in Latin composition.

## Add or update an edition

Use the relevant parts of this checklist for your change. Before changing shared linter code, run the [verification commands](#verification-commands) and save the output for comparison.

- [ ] **Choose the scope.** Identify the written variety, script, spelling, style name and edition code. Follow the [language index](README.md#languages) for Teklingo’s European naming convention.
- [ ] **Check the sources.** Open each reference. Find guidance on plain writing for a general audience, grammar, spelling and typography. Include a freely available practice text. List the publisher and terms in [SOURCES.md](SOURCES.md). Link to publishers’ free editions under their terms. Write original examples and exercises.
- [ ] **Write the rules.** Create `rules/<STYLE-NAME>.md` with the same 20 rule numbers as [Simple English](rules/SIMPLE-ENGLISH.md). See [Italiano Chiaro](rules/ITALIANO-CHIARO.md) for examples of local choices. Cover established names in rule 12, tense and aspect in 15, and forms of address in 17. Keep full dates in `YYYY-MM-DD` format under rule 18. Use rules 19 and 20 for local grammar and typography. Show how to write labels, quotations, apostrophes, decimals, digit groups, units and percentages.
- [ ] **Build the course.** Add `course/<code>/README.md` and eight numbered lessons. Follow the [English course](course/en/README.md) for topics and navigation. Include exercises and answers in lessons 1 to 7 and a daily checklist in lesson 8. Mark invented examples and use fictional or generic organisations for invented figures.
- [ ] **Check the facts.** Preserve attribution, numbers, qualifications and uncertainty in every rewrite. If the meaning could change, make separate [fact lists](skills/teknika/SKILL.md#facts-as-statements) for the source and answer. Compare them with [the fact checker](tools/facts.py). Read the source again for every difference.
- [ ] **Add linter support.** Follow the [language module guide](tools/teklingo_langs/README.md). Register the code, rules filename, local terms and messages. Include passing and failing examples. Test quotations, uncertainty, numbers beside units, years, section and table numbers, diacritics and script changes. Use warnings for context-dependent choices. Reserve ignore comments for deliberate mistakes in examples and exercises.
- [ ] **Connect the edition.** Create `README.<code>.md` with the style, variety, writing guide and links to its rules and course. Link agents to [Teknika](skills/teknika/SKILL.md) and its [legal add-on](skills/teknika-addon/SKILL.md). Add the edition to the shared index and every root README’s language switcher. Update the skill metadata, descriptions, examples, counts and paths that change.
- [ ] **Review the legal guidance.** Check which jurisdictions the edition covers. Follow the [legal add-on guidance](#legal-add-on) below.
- [ ] **Verify and request review.** [Update the standalone skill](#update-the-standalone-skill) and run the checks again. Ask a fluent reader to check the README, rules, exercises and answers for natural language, tone and local conventions. Ask them to try the linter on everyday text. Summarise their feedback, any fixes and outstanding questions in the issue or pull request.

## Legal add-on

Keep jurisdiction-specific guidance in the [Teknika legal add-on](skills/teknika-addon/SKILL.md). The language of a text alone cannot identify the law that applies.

- Identify the jurisdiction and link to official sources you have read. If you find no additional rule, list the sources you checked.
- Explain what each writing precaution adds to the relevant numbered Teknika rules. Distinguish editorial advice from legal requirements.
- State the limits of the checks and flag gaps for a local legal specialist. Include the sources in [SOURCES.md](SOURCES.md).
- Keep additional linter checks behind `--legal`. They give warnings for human review.

## Update the standalone skill

Edit the original rules, courses, guides and tools. The [Teknika instructions](skills/teknika/SKILL.md) live beside the generated resources.
Run the following commands at the repository root and include the updated resources in your change.

```sh
python3 tools/bundle_teknika.py
python3 tools/bundle_teknika.py --check
```

The second command checks the files without writing them. Remove obsolete generated files that it reports after you check their paths.
To test an installation, copy the whole `skills/teknika` folder outside the repository. Run both self-tests below from its `resources` folder.

## Verification commands

Run these commands from the repository root with Python 3. If your Python 3 executable is named `python`, use that command in place of `python3`.

### Run both self-tests

```sh
python3 tools/teklingo_lint.py --self-test
python3 tools/facts.py --self-test
```

### Check one edition

This example uses Swedish. Substitute the code, README, rules file and course folder from the [language index](README.md#languages). The course pattern includes its index and all eight lessons.

```sh
python3 tools/teklingo_lint.py --lang sv README.sv.md rules/KLAR-SVENSKA.md "course/sv/*.md"
```

### Check automatic language detection

Omit `--lang` to check the project Markdown files by path. The quoted patterns let the linter expand the filenames. They exclude the unchanged upstream material in [third_party/](third_party/).

```sh
python3 tools/teklingo_lint.py "*.md" "rules/*.md" "course/*/*.md" "skills/*/*.md" "tools/teklingo_langs/*.md"
```

Compare the results for the edition with the explicit language check. Compare existing editions with your saved output. Resolve errors and read each new warning. Check internal links, heading anchors and lesson navigation.

## Submit a pull request

Describe what changed and link the relevant review issue. List the editions you checked, the commands you ran and any warnings or reviews still outstanding.
