---
name: teknika-addon
description: Use alongside Teknika to review factual writing about identifiable people or organisations, including public assessments, allegations, investigations and court reports. Gives editorial safeguards, jurisdiction-specific legal sources and their limits.
license: MIT
metadata:
  version: "1.3.0"
  requires: teknika
---

# Teknika legal add-on for factual reporting

Load [Teknika](../teknika/SKILL.md) first. Its 20 rules still apply. The add-on gives extra editorial safeguards for writing about identifiable people and organisations. Some go beyond what the law requires.

## How to use

1. Before drafting, check whether readers could recognise anyone and whether you can name them (general rule 11).
2. Identify the jurisdictions relevant to the publication and the people concerned. Language alone cannot determine which law applies. Use [Languages](#languages) to find a section and check its geographic scope. If it does not cover the publication, get local advice.
3. Write or check the text with Teknika. Apply the general safeguards and local guidance. Check current law, reporting restrictions and any election rules. Flag gaps for legal review.
4. For each problem, cite the relevant general or local rule and the Teknika rule it builds on. Withhold restricted details, including in examples and review notes.

This skill is not legal advice. These safeguards can support a legal defence. They cannot establish one on their own. Before publication, ask a lawyer in the place where the text is published.

Use the original source first. **Wayback** links to a dated capture, sometimes from the court’s own publication of the same decision. **Local PDF** and **Local extract** link to files in the [Teknika resources](../teknika/resources/THIRD-PARTY.md#legal-sources). An extract reproduces the cited passage. Copies can be incomplete or out of date. Check the original source for current law.

## Checking a draft

> **Windows agents:** If your agent runs without an attached console, launching `python3` may briefly open a terminal window. Use your host’s headless process option, such as `CREATE_NO_WINDOW`, and capture both standard output and standard error. Preserve the exit code so the agent can detect errors. In an existing terminal, use the commands as shown.

Run `python3 tools/teklingo_lint.py --legal --lang fr texte.md` from the [Teknika resources folder](../teknika/resources/). Replace the code and path for your edition. In all 48 editions, selected phrases about accusations or verdicts trigger a warning under rule L6. Check the source, the response and the stage of the case against rules 1, 2, 5 and 6 below.

A correct report can trigger a warning. The linter skips quotations it recognises and can miss quotation boundaries. Check quotes, restrictions and omissions yourself. A clean result cannot establish truth or legality.

Check general rule 8 by hand. Look for conditions and forecasts even without a modal verb. Examples include “if”, “likely”, “at risk of”, “on track”, “may”, “could”, « pourrait », « devrait » and « risque de ». Check what each expression means. “May appeal” can describe a legal right. “May win the appeal” predicts a possible outcome.

Build the draft fact list sentence by sentence. For rule 8, never borrow a source from the previous sentence. `tools/facts.py compare` can flag attribution lost between lists. It cannot see sentence boundaries or check the prose.

## General rules

These editorial safeguards apply across editions. The examples below are invented. Follow legal restrictions first, including anonymity and the required wording of formal replies. Each safeguard builds on the numbered Teknika rules.

1. **Attribute each accusation.** Say who made it, about whom, when and where, as far as the evidence allows. Check rule 11 before naming anyone. Cite a verifiable public source when safe. Check the evidence behind the accusation and document the public interest in reporting it. Protect confidential sources and anyone whose identity is restricted. If attribution would identify them, pause for review. Builds on Teknika rule 1.
2. **Distinguish a charge from a finding of guilt.** Write "The prosecutor charged X with fraud" when that is all the record shows. Identify the authority and its action. An accusation, arrest or investigation alone establishes no guilt. Builds on Teknika rules 1, 4 and 14.
3. **Keep every qualifier.** Keep the source's "suspected", "at least", "provisional" or "according to the first findings". A statement more absolute than its source says more than the writer can prove. Builds on Teknika rule 5. Adds: take extra care with qualifiers about a person's role or guilt.
4. **Use neutral verbs and no words that judge the person.** Describe acts, not character. No motive that the source does not state. Builds on Teknika rules 3, 6 and 7. Adds: several sections below treat the wording itself as part of the defence.
5. **Keep the reply with the accusation.** For a damaging claim, give the subject a fair chance to respond where safe. Note when and how you asked. Attribute each side’s account separately. Include any denial or response in the source. Say you sought comment and received no reply only when you can verify both points. Builds on Teknika rules 1 and 13.
6. **Respect the presumption of innocence.** Until a final judgment, write the stage of the case: investigated, arrested, charged, on trial, convicted at first instance, appeal pending. Builds on Teknika rules 1, 5 and 18. Keep the stage with any reference to the person, even when you omit the name.
7. **In the fact list, an accusation sits inside `said(…)` or `according_to(…)`.** Write `said(prosecutor, committed(x, fraud))`, never `committed(x, fraud)` on its own (see "Facts as statements" in Teknika). An unknown source (`?`) cannot substantiate an accusation or a forecast. Builds on Teknika rules 1 and 4. Adds: when the two lists are compared, a dropped attribution on an accusation is a legal risk, not only an accuracy problem.
8. **Give the source of every uncertainty.** Name the source in the same sentence as its condition, risk or forecast. “The audit office said that the plan may cost more.” Keep the degree of certainty. A possibility is weaker than an expectation. Keep the condition and qualifiers even if the sentence exceeds 25 words. In the fact list, put `may(…)` and `if(…)` inside `said(…)` or `according_to(…)` with a known source. If a statement of uncertainty implies misconduct, apply rules 1 to 7 too. Omit unsupported speculation even when someone else voiced it. Builds on Teknika rules 1, 4, 5 and 13.
9. **Show how you reached an assessment.** Distinguish the publisher’s rating from the evidence. For a promise, cite the original commitment. Give its author, scope and any deadline. Identify who was responsible for delivery. Distinguish an announcement, funding, a law taking effect and delivery. Explain the criterion. Give the dated evidence and compare figures on the same basis. Flag self-reported figures. Never assign a ministry’s actions to an individual or contractor without evidence. Builds on Teknika rules 1, 2, 5, 11, 14 and 18.
10. **Describe gaps in the evidence.** Say what you checked, what it covers and when you checked it. “We found no completion report in the register on 2026-12-01” leaves completion unresolved. To say the work remained unfinished, cite evidence of that. Keep `not(recorded(register, completion))` distinct from `not(completed(ministry, project))`. Builds on Teknika rules 1, 4 and 5.
11. **Decide whether anyone needs to be identified.** Check necessity, public interest and legal authority before naming or linking to a person. Consider what a photo, role, location and other details reveal together. Seek legal review before identifying children, victims, witnesses, suspects before charge and people with spent convictions. Omit identifying details when necessary. Use a safe role or the passive voice if identifying the actor would breach a restriction. Withhold the claim if attribution would still identify a protected person. Builds on Teknika rules 1, 5, 12 and 14.
12. **Check every version on its own.** Read headlines, captions, table entries, status cards and social previews separately and alongside images. Keep the source, date, stage, response and uncertainty needed to avoid a misleading impression. If they cannot fit, omit the claim. In translation, describe what the authority did. Keep the source language’s legal term in brackets when there is no exact equivalent. Never turn an audit finding into a criminal charge. Quote original words exactly and present translated paraphrases as indirect speech. Builds on Teknika rules 1, 4, 5, 9 and 12.
13. **Date and revisit the report.** Give an explicit cut-off date such as “as of 2026-12-01” for each status or case stage. Check again before republication. Follow up on delivery, dismissal, acquittal and appeals. Date material updates and distinguish them from corrections. Correct errors promptly and visibly wherever they appeared, including translations and previews. Log formal reply requests on receipt and route them immediately to the responsible editor. Check local deadlines and preserve the submitted wording. Builds on Teknika rules 1, 5, 15 and 18.

### Personal data

Apply general rule 11 when collecting, storing and publishing data. Check the rules for the publisher, purpose and jurisdiction. A public source or a journalism label alone cannot establish an exemption.

- Under the EU GDPR, check the [lawful basis, data minimisation and extra conditions for sensitive and criminal data (articles 5, 6, 9 and 10)](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2) ([Wayback](https://web.archive.org/web/20261208151504/https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2 "Captured 2026-12-08")). Article 10 normally requires official control or legal authorisation with appropriate safeguards for criminal offence data. Check national rules on journalism and freedom of expression under [article 85](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9) ([Wayback](https://web.archive.org/web/20261202191731/https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre9 "Captured 2026-12-02")).
- In the UK, check the [conditions for processing criminal offence data](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/criminal-offence-data/what-are-the-conditions-for-processing/) ([Wayback](https://web.archive.org/web/20261004121134/https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/criminal-offence-data/what-are-the-conditions-for-processing/ "Captured 2026-10-04")). The [Data Protection Act 2018, schedule 2, paragraph 26](https://www.legislation.gov.uk/ukpga/2018/12/schedule/2/paragraph/26) ([Wayback](https://web.archive.org/web/20261211124817/https://www.legislation.gov.uk/ukpga/2018/12/schedule/2/paragraph/26 "Captured 2026-12-11")) limits the journalism exemption to specified provisions. Check the publication purpose, reasonable belief in the public interest and reasonable belief that compliance would conflict with that purpose.

Checked on 2026-12-15 against the GDPR text published by CNIL, UK legislation and the UK Information Commissioner’s guidance. Ask a local specialist which exceptions apply.

## Languages

The sections follow the order of the [language index](../teknika/resources/README.md#languages). Each gives the jurisdiction, sources, editorial guidance and limits. Read the check notes for gaps and indirect sources.

<!-- section: sq -->

### Shqipe e qartë (`sq`)

**Where:** Albania and Kosovo, for standard written Albanian. For publication governed by North Macedonian law, see the North Macedonia section.

**Law:**
- [Albanian Criminal Code, Law No. 7895/1995, arts. 119–120](https://qbz.gov.al/pdf/d9d21cd7a92558947c0fc51f8c0d68e55df27b59a488c67a563c307fe553e957.pdf#page=42) ([Wayback](https://web.archive.org/web/20261127080012/https://qbz.gov.al/pdf/d9d21cd7a92558947c0fc51f8c0d68e55df27b59a488c67a563c307fe553e957.pdf#page=42 "Captured 2026-11-27")): It punishes intentional insult and deliberate dissemination of information known to be false that harms honour and dignity.
- [Albanian Law No. 8/2026, art. 17](https://qbz.gov.al/pdf/5b4e5d2a1c3aa995f308a9e85733af1966b083aa49d2ff9afb98a3fb15f41843.pdf#page=7) ([Wayback](https://web.archive.org/web/20261215123259/https://qbz.gov.al/pdf/5b4e5d2a1c3aa995f308a9e85733af1966b083aa49d2ff9afb98a3fb15f41843.pdf#page=7 "Captured 2026-12-15")): The art. 120 exemption covers employed or self-employed journalists registered and recognised under applicable law, regardless of nationality or place of work, who publish in good faith through public media or platforms. Good faith requires reasonable factual grounds and compliance with journalistic ethics and professional rules as well as the conditions below. Opinions and criticism fall outside art. 120 unless they convey objectively false assertions expressly or by implication.
- [Albanian Civil Code, arts. 617, 625 and 647/a, Official Publications Centre, 2014 edition](https://iktk.gov.al/wp-content/uploads/2025/06/Kodi_Civill-2014_i_azhornuar-1.pdf) ([Wayback](https://web.archive.org/web/20260106085651/https://iktk.gov.al/wp-content/uploads/2025/06/Kodi_Civill-2014_i_azhornuar-1.pdf "Captured 2026-01-06")) provides for court-ordered rebuttal of inaccurate, incomplete or misleading information and compensation for non-material harm to honour, personality or reputation. Factors include professional ethics, accurate quotation, public interest and steps to mitigate harm.
- [Kosovo Civil Law Against Defamation and Insult, No. 02/L-65, arts. 3–9 and 12–13](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=2503) ([Wayback](https://web.archive.org/web/20260810132721/https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=2503 "Captured 2026-08-10")): It sets civil liability and defences. It protects fair and accurate reports of specified proceedings and publications and provides a right of reply.

**Writing rules:**
- Save the evidence behind each harmful claim and document the reasonable checks you made before publishing it. Builds on Teknika rules 1, 4. Adds: Kosovo law recognises responsible public-interest reporting, and Albania's journalist exemption requires reasonable verification efforts.
- In Albania, check the journalist’s status and record the main purpose of the report and the evidence available at publication. Builds on Teknika rules 1, 4. Adds: The main aim must be to inform the public on matters of general interest. The journalist must have made reasonable checks and neither known nor reasonably been able to know the facts were false.
- When reporting a Kosovo proceeding, identify the official source and retain its limits and the stage of the case. Builds on Teknika rules 1, 4, 5. Adds: Fair and accurate reporting of specified proceedings and documents can be protected.
- Describe conduct without demeaning language. Builds on Teknika rules 6, 7. Adds: Insult can create liability apart from a factual accusation.
- Log notices and reply requests immediately. Builds on Teknika rules 1, 5. Adds: To retain Albania’s art. 120 exemption, act without delay when the affected person or competent authorities give notice of manifestly false or clearly inaccurate facts. Issue a rebuttal or clarification, remove the material or disable access. Kosovo’s periodic media have a separate statutory reply process under art. 13.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the applicable jurisdiction before you publish.

**Checked:** 2026-12-14. Opened the Albanian Criminal Code incorporating Law 8/2026, the amending act, the Official Publications Centre’s 2014 Civil Code and the Kosovo Official Gazette text. The current Albanian Civil Code portal did not display the provisions. Later civil amendments could not be excluded.

<!-- section: eu -->

### Euskara Argia (`eu`)

**Where:** Spain (Basque Country and Navarre). Basque is a regional language. This edition follows standard Basque (*euskara batua*) and the clear-language guidance of the Basque Institute of Public Administration (IVAP) as used in the Basque Country and Navarre, so this section covers the law of Spain. If French law applies, see the [French section](#français-simple-fr).

**Law:**
- [Ley Orgánica 10/1995, del Código Penal, arts. 205 to 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205 "Captured 2026-12-14")): Defines criminal *calumnia* (imputing a crime knowingly falsely or with reckless disregard for truth, exempt if proved true under art. 207) and serious criminal *injuria* (injury to dignity, noting art. 173.4, where factual imputations are serious only if made knowingly falsely or with reckless disregard for truth, and truth is a defence under art. 210 for public officials acting in office or administrative offences).
- [Ley Orgánica 1/1982, de protección civil del derecho al honor, art. 7.7](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196) ([Wayback](https://web.archive.org/web/20261211211312/https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196 "Captured 2026-12-11")): Treats factual imputations or value judgements that injure a person's dignity by damaging reputation or attacking self-esteem as unlawful civil interference with the right to honour.
- For the right of correction under [Ley Orgánica 2/1984, arts. 1 to 3](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248) ([Wayback](https://web.archive.org/web/20261211150021/https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248 "Captured 2026-12-11")), see the [Spanish section](#español-claro-es). The seven-calendar-day period for sending a correction runs from publication. The usual three-day publication period runs from receipt, with special rules for infrequent publications and broadcasts.
- See the [Spanish section](#español-claro-es) for the limits of neutral reporting under STC 171/2004.

**Writing rules:**
- Verify every factual claim against objective data before publishing, and never present rumours, speculation or unverified accusations as facts. Builds on Teknika rules 1, 4. Adds: Under Código Penal arts. 205 and 208 and STC 171/2004 FJ 4, reckless disregard for truth or lack of prior verification removes constitutional protection.
- When reporting a third party's accusation, name the speaker explicitly and reproduce the statement faithfully without adding editorial weight or reworking it into your own claim. Builds on Teknika rules 1, 5, 6. Adds: Spanish constitutional doctrine (*reportaje neutral*, STC 171/2004 FJ 3) protects reporting third-party accusations only when the speaker is named and the publisher acts as a faithful transmitter.
- Avoid insulting expressions, judging adjectives and value judgements that attack a person's dignity. Builds on Teknika rules 2, 6, 7. Adds: Both Código Penal art. 208 and LO 1/1982 art. 7.7 protect dignity against degrading expressions as well as false factual imputations.
- Forward correction requests immediately to the publication director. Preserve both the challenged text and the request. Builds on Teknika rules 1, 5. Adds: a person or body may seek to correct reported facts about them that they consider inaccurate and whose disclosure could harm them. Check the Spanish deadlines above.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened BOE consolidated texts for Ley Orgánica 10/1995 (Código Penal arts. 205 to 210), Ley Orgánica 1/1982 (art. 7.7) and Ley Orgánica 2/1984 (arts. 1 to 3), and the Constitutional Court judgment database for STC 171/2004. All sources opened and are in force.

<!-- section: bs -->

### Jasan bosanski (`bs`)

**Where:** Bosnia and Herzegovina (standard Bosnian as written in Bosnia and Herzegovina, as `README.bs.md` states). Defamation law is enacted at entity and district level (Federation of Bosnia and Herzegovina, Republika Srpska and Brčko District), not by a single state-level defamation statute.

**Law:**
- [Federation of Bosnia and Herzegovina: *Zakon o zaštiti od klevete Federacije Bosne i Hercegovine*, arts. 5 to 8 and 10](https://www.parlament.ba/data/dokumenti/press-kutak/zakon_o_zastiti_od_klevete_federacije_bih_hr.pdf#page=3) ([Wayback](https://web.archive.org/web/20251124191241/https://parlament.ba/data/dokumenti/press-kutak/zakon_o_zastiti_od_klevete_federacije_bih_hr.pdf#page=3 "Captured 2025-11-24")): Sets civil liability for false factual statements harming the reputation of a natural or legal person (art. 6), bars claims by public bodies while letting public officials sue privately (art. 5), exempts opinion, substantial truth and reasonable publication assessed on good faith, professional standards and objective reporting of others' words (art. 7), and weighs correction requests and published corrections in damages (arts. 8 and 10).
- [Brčko District: *Zakon o zaštiti od klevete Brčko distrikta Bosne i Hercegovine* (Official Gazette of BD 14/03), arts. 5 to 8](https://skupstinabd.ba/3-zakon/ba/Zakon%20o%20zas--titi%20od%20klevete/000%2014-03%20Zakon%20o%20zas--titi%20od%20klevete.pdf#page=4) ([Wayback](https://web.archive.org/web/20250115075744/https://skupstinabd.ba/3-zakon/ba/Zakon%20o%20zas--titi%20od%20klevete/000%2014-03%20Zakon%20o%20zas--titi%20od%20klevete.pdf#page=4 "Captured 2025-01-15")): Sets the same civil defamation framework for Brčko District, including the public-body bar (art. 5), exemptions for opinion, substantial truth and reasonable publication (art. 7), and the correction mitigation rule (art. 8).
- [Republika Srpska (civil): *Zakon o zaštiti od klevete* (Official Gazette of RS 37/01), arts. 5 to 6, reproduced in Constitutional Court of Bosnia and Herzegovina decision U-21/23 (2024-01-18), para. 11](https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=9) ([Wayback](https://web.archive.org/web/20250513043322/https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=9 "Captured 2025-05-13")): Sets civil liability for false reputation-damaging statements and exempts opinion, substantial truth and reasonable publication weighing good faith, professional standards, accurate reporting of others' words and public vs private significance.
- [Republika Srpska (criminal): *Krivični zakonik Republike Srpske* (Official Gazette of RS 64/17 through 73/23), arts. 208a, 208b and 208g, reviewed in Constitutional Court of Bosnia and Herzegovina decision U-21/23 (2024-01-18), dispositif and para. 10](https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=6) ([Wayback](https://web.archive.org/web/20250513043322/https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=6 "Captured 2025-05-13")): Criminalises knowingly communicating a reputation-damaging falsehood about a clearly identified person (art. 208a) and disclosing harmful personal or family matters of no legitimate interest (art. 208b, where truth cannot be proved), with an exclusion in journalism or public activity when expression shows no intent to disparage, truth is proved, or reasonable grounds existed (art. 208g). The Constitutional Court upheld arts. 208a to 208đ under BiH Constitution art. II/3.h and European Convention on Human Rights art. 10, and repealed art. 280a.

**Writing rules:**
- Verify every factual claim about a named person or organisation before publishing, and never spread a claim you know is false. Builds on Teknika rules 1, 4, 5. Adds: All three civil Acts require substantial truth or reasonable publication, and Republika Srpska Criminal Code art. 208a makes knowing falsehood a criminal offence.
- When reporting what another person said, keep the account objective and accurate, and name the speaker. Builds on Teknika rules 1, 5, 6. Adds: FBiH art. 7(2), Brčko art. 7(2) and RS civil art. 6 list objective, accurate reporting of others' words as a key reasonableness factor.
- Separate opinion from verifiable fact, and avoid disparaging wording in criticism. Builds on Teknika rules 4, 6, 7. Adds: Opinion is exempt under all three civil Acts, while RS Criminal Code art. 208g requires the manner of expression to show no intent to disparage.
- Leave out personal and family details that serve no legitimate public interest. Builds on Teknika rules 3, 7. Adds: All three civil Acts weigh private life against public significance, and RS Criminal Code art. 208b bars proving truth for unjustified private or family disclosures.
- Act promptly on factual correction requests and publish clear corrections when an error is shown. Builds on Teknika rules 1, 4. Adds: FBiH and Brčko arts. 8 and 10 link damages to correction requests and published corrections.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Bosnia and Herzegovina before you publish.

**Checked:** 2026-12-14. Opened the FBiH Defamation Protection Act PDF on `parlament.ba`, the Brčko District Bosnian PDF on `skupstinabd.ba`, and Constitutional Court of BiH decision U-21/23 on `ustavnisud.ba` (reproducing RS civil arts. 3, 5 and 6 and RS Criminal Code arts. 208a to 208đ). Did not rely on unofficial consolidation `paragraf.ba`.

<!-- section: br -->

### Brezhoneg Sklaer (`br`)

**Where:** France (Brittany), for Breton in Peurunvan spelling.

**Law:** Follow the [French legal sources and safeguards](#français-simple-fr) for publication governed by French law. They cover defamation, privacy, the presumption of innocence and reply deadlines.
- [Cour de cassation, 21-16.156, para. 7](https://www.legifrance.gouv.fr/juri/id/JURITEXT000045802293) ([Wayback](https://web.archive.org/web/20260403184939/https://www.legifrance.gouv.fr/juri/id/JURITEXT000045802293 "Captured 2026-04-03")) applies the good-faith test in civil proceedings. In [23-16.762, paras. 16–18](https://www.legifrance.gouv.fr/juri/id/JURITEXT000051283974) ([Local extract](../teknika/resources/third_party/legal-sources/fr-23-16762.txt "Retrieved 2026-12-15")), the court held that a bare allegation of defamation did not justify the requested online removal without hearing the authors. The judge had to find the content manifestly unlawful.

**Writing rules:**
- Preserve who said what, the stage of proceedings and all qualifiers when translating a report. Builds on Teknika rules 1, 4 and 5. Check that the translated headline makes no stronger allegation than the source.
- Document the public interest and the basis for each claim. Use measured wording and avoid personal attacks. Builds on Teknika rules 1, 3, 6 and 7. Check the full good-faith test in the French section.
- Include the response and promptly forward formal reply requests to the editor. Builds on Teknika rules 1 and 5. Check the [French section](#français-simple-fr) for separate print and online deadlines.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Read the statutes and decisions on Légifrance. Also checked the Service Public guides to [diffamation](https://www.service-public.gouv.fr/particuliers/vosdroits/F32079) ([Wayback](https://web.archive.org/web/20261212104725/https://www.service-public.gouv.fr/particuliers/vosdroits/F32079 "Captured 2026-12-12")) and [injure](https://www.service-public.gouv.fr/particuliers/vosdroits/F32077) ([Wayback](https://web.archive.org/web/20261204224842/https://www.service-public.gouv.fr/particuliers/vosdroits/F32077 "Captured 2026-12-04")).

<!-- section: bg -->

### Ясен български (`bg`)

**Where:** Bulgaria, for standard Bulgarian in Cyrillic.

**Law:**
- [Bulgarian Criminal Code, arts. 146–148a](https://justice.government.bg/home/normdoc/1589654529) ([Wayback](https://web.archive.org/web/20261026144250/https://justice.government.bg/home/normdoc/1589654529 "Captured 2026-10-26")): It punishes insult and defamation, exempts a defendant who proves the disclosed fact or accusation true, and covers use of unlawfully obtained Interior Ministry archive information.
- [Obligations and Contracts Act, art. 45](https://portal.justice.government.bg/home/normdoc/2121934337) ([Wayback](https://web.archive.org/web/20261215123931/https://portal.justice.government.bg/home/normdoc/2121934337 "Captured 2026-12-15")): It requires compensation for harm caused by fault and presumes fault until the contrary is proved.
- [Constitutional Court, Decision No. 7 of 1996, case No. 1/1996](https://www.constcourt.bg/bg/act-1816) ([Wayback](https://web.archive.org/web/20260613160841/https://www.constcourt.bg/bg/act-1816 "Captured 2026-06-13")): The court holds that constitutional protection of expression allows limits to protect honour and good name while preserving public criticism.

**Writing rules:**
- Save evidence that can establish the truth of each damaging fact you publish. Builds on Teknika rules 1, 4. Adds: Art. 147(2) makes proof of truth a defence.
- When reporting a suspected crime, name the source and give the exact stage of proceedings. Builds on Teknika rules 1, 4, 5. Adds: Keep an accusation distinct from any final finding of guilt.
- Describe the public act at issue in neutral words. Builds on Teknika rules 3, 6, 7. Adds: Check the wording for humiliation even when the person holds office.
- Check how a source obtained any Interior Ministry archive material before using it. Builds on Teknika rules 1, 4. Adds: Art. 148a covers disclosure based on unlawfully obtained archive information.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Bulgaria before you publish.

**Checked:** 2026-12-14. Opened both statutes on the Justice Ministry portal and Decision No. 7 on the Constitutional Court site.

<!-- section: ca -->

### Català Planer (`ca`)

**Where:** Catalonia, Spain, for the Central Catalan standard. For France see the [French section](#français-simple-fr). This guide does not cover Andorran law.

**Law:**
- [Spanish Constitution, arts. 20(1)(d), 20(4) and 24(2)](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20) ([Wayback](https://web.archive.org/web/20261214102435/https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20 "Captured 2026-12-14")): It protects verified information and the presumption of innocence, with limits on freedom of information to protect rights such as honour, privacy and image.
- [Criminal Code, Organic Law 10/1995, arts. 205, 207, 208 and 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205 "Captured 2026-12-14")): These provisions cover accusations of crime made with knowledge of falsity or reckless disregard for truth, serious insults subject to art. 173(4), and separate truth defences.
- [Civil Protection of Honour, Organic Law 1/1982, arts. 7(7) and 8](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7) ([Wayback](https://web.archive.org/web/20261211211312/https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7 "Captured 2026-12-11")): It protects against statements of fact and judgements that harm dignity through damage to reputation or self-esteem, subject to statutory exceptions.
- For correction deadlines, exceptions and neutral reporting, follow the [Spanish section](#español-claro-es).
- [Constitutional Court, STC 6/1988, ground 5](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947) ([Wayback](https://web.archive.org/web/20260509223926/https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947 "Captured 2026-05-09")): The court requires prior checking against objective information and excludes presenting rumours as facts.

**Writing rules:**
- Check a damaging statement against objective evidence before publication. Builds on Teknika rules 1, 4. Adds: Keep the records you checked and the result of each check.
- Name the authority and give the exact stage of a criminal case. Builds on Teknika rules 1, 4, 5. Adds: State a finding of guilt only to the extent supported by the court record.
- Describe the conduct in neutral terms and check what the whole passage implies. Builds on Teknika rules 5, 6, 7. Adds: Proof of truth has different limits for accusations of crime and for insults.
- Send correction requests to the editor promptly and preserve the challenged wording. Builds on Teknika rules 1, 5. Adds: The statutory process has short deadlines for requests and publication.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened the BOE texts of the Constitution and three organic laws, and the Constitutional Court's STC 6/1988.

<!-- section: hr -->

### Jasan hrvatski (`hr`)

**Where:** Croatia, for standard Croatian in Latin script.

**Law:**
- [Criminal Code, NN 125/2011, arts. 147 and 149–151](https://narodne-novine.nn.hr/clanci/sluzbeni/2011_11_125_2498.html) ([Wayback](https://web.archive.org/web/20261206223606/https://narodne-novine.nn.hr/clanci/sluzbeni/2011_11_125_2498.html "Captured 2026-12-06")): It punishes insult and the communication to another person of knowingly false factual claims capable of harming someone's honour or reputation.
- [Criminal Code amendment, NN 126/2019, arts. 11–12](https://narodne-novine.nn.hr/clanci/sluzbeni/2019_12_126_2529.html) ([Wayback](https://web.archive.org/web/20260610090139/https://narodne-novine.nn.hr/clanci/sluzbeni/2019_12_126_2529.html "Captured 2026-06-10")): It repealed the shaming offence in art. 148 and revised art. 148a, which excludes unlawfulness for insult in specified settings when justified.
- [Media Act, NN 59/2004, arts. 21–23 and 40–42](https://narodne-novine.nn.hr/clanci/sluzbeni/2004_05_59_1324.html) ([Wayback](https://web.archive.org/web/20261123153743/https://narodne-novine.nn.hr/clanci/sluzbeni/2004_05_59_1324.html "Captured 2026-11-23")): It sets media liability, exemptions including faithful official reporting and good-faith publication on justified grounds, and a right to seek correction.

**Writing rules:**
- Keep the evidence for each damaging fact and record any checks made before publication. Builds on Teknika rules 1, 4. Adds: A publisher relying on a media exemption must establish its conditions.
- Record why publishing the information serves a justified public interest. Builds on Teknika rules 1, 3. Adds: Check good faith and public interest alongside the evidence.
- Check every headline and edit against the official document or proceeding it describes. Builds on Teknika rules 4, 5. Adds: The faithful-report exemption depends on keeping the original meaning.
- Describe conduct without humiliating labels. Builds on Teknika rules 6, 7. Adds: Insult can raise a separate issue even when the facts are accurate.
- Send correction requests to the editor and record the date of receipt. Builds on Teknika rules 1, 5. Adds: The Media Act sets conditions and deadlines for corrections.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Croatia before you publish.

**Checked:** 2026-12-14. Opened Narodne novine texts of the Criminal Code, its 2019 and 2025 amendments, the Media Act and the 2026 European Media Freedom Act implementation law.

<!-- section: cs -->

### Srozumitelná čeština (`cs`)

**Where:** Czechia. The edition uses standard written Czech for a general audience in Czechia.

**Law:**
- [Nejvyšší soud (Supreme Court), 8 Tdo 681/2018, paras. 30 to 35](https://sbirka.nsoud.cz/sbirka/5812/) ([Wayback](https://web.archive.org/web/20240813232626/https://sbirka.nsoud.cz/sbirka/5812/ "Captured 2024-08-13")): Sets out criminal defamation (*pomluva*) under Act No. 40/2009 Sb. (*trestní zákoník*), § 184(1), as communicating a verifiable false factual statement capable of seriously damaging a person's standing, including when true details are combined with false ones so that the overall message conveyed is false.
- [Nejvyšší soud (Supreme Court), 8 Tdo 148/2014](https://sbirka.nsoud.cz/sbirka/7171/) ([Wayback](https://web.archive.org/web/20251105140208/https://sbirka.nsoud.cz/sbirka/7171/ "Captured 2025-11-05")): Intent, including indirect intent, must extend to falsity and the capacity to cause serious reputational harm. The Supreme Court agreed that the journalist lacked that intent on these facts. Failure to check an allegation does not by itself establish intent.
- [Ústavní soud (Constitutional Court), II. ÚS 577/13, paras. 18, 25 to 29 and 37](https://nalus.usoud.cz/Search/GetText.aspx?sz=2-577-13) ([Wayback](https://web.archive.org/web/20221006133002/https://nalus.usoud.cz/Search/GetText.aspx?sz=2-577-13 "Captured 2022-10-06")): Weighs freedom of expression (Charter of Fundamental Rights and Freedoms art. 17, European Convention on Human Rights art. 10) against personality rights (Charter art. 10, ECHR art. 8) and the presumption of innocence (Charter art. 40(2), ECHR art. 6(2)), requiring publishers not to label an unconvicted suspect as guilty and to show reasonable grounds, proportionate verification (which may include seeking comment and publishing the response) and good faith.

**Writing rules:**
- Check the overall impression as well as each detail. Builds on Teknika rules 1, 5. Adds: Under 8 Tdo 681/2018, combining true and invented details can convey a false factual allegation. Criminal liability also requires intent and the capacity for serious reputational harm.
- Never present a suspect or accused person as guilty before a final court conviction, and attribute every charge or suspicion to the named authority or filing. Builds on Teknika rules 1, 4, 6. Adds: Under II. ÚS 577/13, the constitutional presumption of innocence limits how private publishers report ongoing criminal proceedings.
- Check damaging claims using reasonable steps available to you. Omit claims you have reason to doubt. Builds on Teknika rules 1, 4. Adds: Under II. ÚS 577/13, reasonable grounds, proportionate checks and good faith matter in the civil assessment even if information later proves false. The criminal test for intent is separate.
- Include the affected person's response when you seek their comment during verification or when the source provides it. Builds on Teknika rules 1, 5, 6. Adds: II. ÚS 577/13 para. 37 states that when a publisher asks the affected person for their view, that position should also be published.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Czechia before you publish.

**Checked:** 2026-12-14. Opened the official Supreme Court database (8 Tdo 681/2018 and 8 Tdo 148/2014) and the official Constitutional Court NALUS database (II. ÚS 577/13). The e-Sbírka pages for Acts 40/2009, 89/2012 and 46/2000 Sb. returned no readable provisions. This account relies on the judgments.

<!-- section: da -->

### Dansk Klarsprog (`da`)

**Where:** Denmark, for standard Danish as written in Denmark.

**Law:**
- [Criminal Code, consolidation No. 1294 of 2025, §§ 267–271 and 275](https://www.retsinformation.dk/api/pdf/251053#page=60) ([Wayback](https://web.archive.org/web/20261215124416/https://www.retsinformation.dk/api/pdf/251053#page=60 "Captured 2026-12-15")): It covers statements and other acts capable of harming honour and sets a reasonable-occasion test that weighs truth or factual basis, good faith and a legitimate interest.
- [Media Liability Act, consolidation No. 914 of 2014, §§ 36–40](https://www.retsinformation.dk/api/pdf/143047#page=7) ([Wayback](https://web.archive.org/web/20230328115316/https://www.retsinformation.dk/api/pdf/143047#page=7 "Captured 2023-03-28")): It requires covered media to carry qualifying replies to factual information capable of causing significant harm unless its accuracy is beyond doubt.

**Writing rules:**
- Record the legitimate interest that gives you a reason to publish the accusation. Builds on Teknika rules 1, 3. Adds: The reason for publishing forms part of the reasonable-occasion test.
- Save the evidence or sufficient factual basis used in good faith before publication. Builds on Teknika rules 1, 4, 5. Adds: A named source alone does not establish a sufficient factual basis.
- Give the stage and outcome of the criminal case, including a final acquittal. Builds on Teknika rules 1, 4, 5. Adds: Section 269(3) bars proof of the alleged criminal act after a final acquittal.
- Record and promptly route any formal reply request. Builds on Teknika rules 1, 5. Adds: Covered media must publish qualifying replies without undue delay and with appropriate prominence.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Denmark before you publish.

**Checked:** 2026-12-14. Opened the Criminal Code, its 2026 amendments Nos. 263, 358, 764 and 766, and the Media Liability Act on Retsinformation.

<!-- section: nl -->

### Helder Nederlands (`nl`)

**Where:** The Netherlands, for Dutch as written in the Netherlands.

**Law:**
- [Criminal Code, BWBR0001854, arts. 261–262 and 266–267](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0001854/2026-07-01_0/xml/BWBR0001854_2026-07-01_0.xml) ([Wayback](https://web.archive.org/web/20261215101915/https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0001854/2026-07-01_0/xml/BWBR0001854_2026-07-01_0.xml "Captured 2026-12-15")): It defines deliberate defamatory accusation, knowing falsehood and simple insult, with enhanced penalties for specified targets including officials during or in connection with lawful duties.
- [Civil Code, Book 6, BWBR0005289, arts. 6:162 and 6:167](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0005289/2026-12-09_0/xml/BWBR0005289_2026-12-09_0.xml) ([Wayback](https://web.archive.org/web/20261215124620/https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0005289/2026-12-09_0/xml/BWBR0005289_2026-12-09_0.xml "Captured 2026-12-15")): It establishes liability for attributable wrongful acts and allows courts to order correction of inaccurate or misleading factual publications.
- [Hoge Raad, ECLI:NL:HR:2023:275, paragraph 3.3.2](https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:HR:2023:275) ([Wayback](https://web.archive.org/web/20261215124858/https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:HR:2023:275 "Captured 2026-12-15")) concerned statements about a person and a company. The court assessed good faith at the time of publication. Documents obtained later did not establish it.

**Writing rules:**
- Verify a specific accusation and record why the public interest requires disclosing it. Builds on Teknika rules 1, 4. Adds: Art. 261(3) recognises necessary defence or both good-faith belief in truth and a public-interest need.
- Keep criticism of public duties within what the public issue requires. Builds on Teknika rules 3, 6, 7. Adds: Art. 266 covers public speech, writing or images, words or acts in the person's presence, and writing or images sent or handed to them.
- Check whether the words target an official during or in connection with lawful duties, or a public body or institution. Builds on Teknika rules 1, 6, 7. Adds: Art. 267 can enhance penalties for these targets and excepts members of general representative bodies from the official category.
- Check the impression made by the whole factual publication, including omissions in the headline or caption. Builds on Teknika rules 4, 5. Adds: A Dutch court can order rectification for a misleading presentation as well as an inaccurate fact.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Netherlands before you publish.

**Checked:** 2026-12-14. Opened the government's consolidated XML for both codes. The reader-facing Criminal and Civil Code pages on wetten.overheid.nl did not expose the statutory text. On 2026-12-15 checked the Supreme Court decision on Rechtspraak.

<!-- section: en -->

### Simple English (`en`)

**Where:** England and Wales (United Kingdom). The README gives the variety as European English with British spelling. Scotland and Northern Ireland have their own defamation laws (the Scots and Scottish Gaelic sections cover Scotland). Ireland and Malta also have their own laws. For statements in or authorised by the Senedd, check the [Welsh section](#cymraeg-clir-cy).

**Law:**
- [Defamation Act 2013, section 1 (Serious harm)](https://www.legislation.gov.uk/ukpga/2013/26/section/1) ([Wayback](https://web.archive.org/web/20261207184252/https://www.legislation.gov.uk/ukpga/2013/26/section/1 "Captured 2026-12-07")): a statement is defamatory only if its publication has caused or is likely to cause serious harm to the claimant's reputation. For a body that trades for profit, serious harm means serious financial loss.
- [Defamation Act 2013, section 2 (Truth)](https://www.legislation.gov.uk/ukpga/2013/26/section/2) ([Wayback](https://web.archive.org/web/20261203054636/https://www.legislation.gov.uk/ukpga/2013/26/section/2 "Captured 2026-12-03")): it is a defence to show that the imputation conveyed by the statement is substantially true.
- [Defamation Act 2013, section 3](https://www.legislation.gov.uk/ukpga/2013/26/section/3) ([Wayback](https://web.archive.org/web/20261128013037/https://www.legislation.gov.uk/ukpga/2013/26/section/3 "Captured 2026-11-28")). The defence covers an opinion whose basis the statement indicates. An honest person must have been able to hold it on existing facts or a qualifying earlier privileged statement. The defence fails if the claimant shows the defendant did not hold the opinion. For another author’s opinion, the test is whether the publisher knew or should have known the author did not hold it.
- [Defamation Act 2013, section 4](https://www.legislation.gov.uk/ukpga/2013/26/section/4) ([Wayback](https://web.archive.org/web/20261128013149/https://www.legislation.gov.uk/ukpga/2013/26/section/4 "Captured 2026-11-28")). The statement must concern a matter of public interest or form part of one that does. The defendant must reasonably have believed publication was in the public interest. The court considers all the circumstances, including the specific rule for disputes below.
- [Defamation Act 2013, section 17 (Short title, extent and commencement)](https://www.legislation.gov.uk/ukpga/2013/26/section/17) ([Wayback](https://web.archive.org/web/20261023074420/https://www.legislation.gov.uk/ukpga/2013/26/section/17 "Captured 2026-10-23")): the Act extends to England and Wales only.
- [Contempt of Court Act 1981, section 2](https://www.legislation.gov.uk/ukpga/1981/49/section/2) ([Wayback](https://web.archive.org/web/20261128012023/https://www.legislation.gov.uk/ukpga/1981/49/section/2 "Captured 2026-11-28")). Strict liability concerns communications to the public or a section of it while proceedings are active. Publication must create a substantial risk of seriously impeding or prejudicing the course of justice in those proceedings.
- [Section 4 of the same Act](https://www.legislation.gov.uk/ukpga/1981/49/section/4) ([Wayback](https://web.archive.org/web/20260720014349/https://www.legislation.gov.uk/ukpga/1981/49/section/4 "Captured 2026-07-20")) concerns strict liability for contempt. It protects fair, accurate, contemporaneous reports of public legal proceedings published in good faith, subject to its conditions. A court may postpone reporting.
- [Defamation Act 1996, section 14](https://www.legislation.gov.uk/ukpga/1996/31/section/14) ([Wayback](https://web.archive.org/web/20260914020534/https://www.legislation.gov.uk/ukpga/1996/31/section/14 "Captured 2026-09-14")) gives absolute privilege in defamation to fair, accurate, contemporaneous reports of public proceedings before qualifying courts. After a legally required postponement, publish as soon as practicable once permitted to meet the timing test.
- In [*Bloomberg LP v ZXC*, 2022 UKSC 5, paragraph 146](https://supremecourt.uk/uploads/uksc_2020_0122_judgment_3c186a67d7.pdf#page=49) ([Wayback](https://web.archive.org/web/20250515181144/https://supremecourt.uk/uploads/uksc_2020_0122_judgment_3c186a67d7.pdf#page=49 "Captured 2025-05-15")), the Supreme Court set out a starting point for privacy. Before charge, a person under criminal investigation generally has a reasonable expectation of privacy about that investigation. Assess the circumstances of the case.
- [Sexual Offences (Amendment) Act 1992, section 1](https://www.legislation.gov.uk/ukpga/1992/34/section/1) ([Wayback](https://web.archive.org/web/20261208112758/https://www.legislation.gov.uk/ukpga/1992/34/section/1 "Captured 2026-12-08")) applies from the allegation of a covered offence. Subject to exceptions, it bars publication during the complainant’s lifetime of details likely to identify them as the complainant.
- [Children and Young Persons Act 1933, section 49](https://www.legislation.gov.uk/ukpga/Geo5/23-24/12/section/49) ([Wayback](https://web.archive.org/web/20261115130630/https://www.legislation.gov.uk/ukpga/Geo5/23-24/12/section/49 "Captured 2026-11-15")) generally protects children involved in youth court proceedings and appeals from identification while under 18. In other covered criminal proceedings, check for [directions under section 45 of the Youth Justice and Criminal Evidence Act 1999](https://www.legislation.gov.uk/ukpga/1999/23/section/45) ([Wayback](https://web.archive.org/web/20261130164058/https://www.legislation.gov.uk/ukpga/1999/23/section/45 "Captured 2026-11-30")).
- [Serafin v Malkiewicz and others, 2020 UKSC 23](https://caselaw.nationalarchives.gov.uk/uksc/2020/23) ([Wayback](https://web.archive.org/web/20261107213645/https://caselaw.nationalarchives.gov.uk/uksc/2020/23 "Captured 2026-11-07")), paragraphs 74 to 76. Failing to invite comment can defeat the public-interest defence. The Supreme Court declined to make an invitation a strict requirement.

**Writing rules:**
- Write only the meaning you can prove. Check what each sentence implies about a person, not only what it says, and hold a document for that meaning. Builds on Teknika rules 1, 2 and 5. Adds: the truth defence protects the imputation that the statement conveys.
- Report an opinion only with its author and the facts it rests on. Builds on Teknika rules 1 and 3. Adds: the honest opinion defence needs the statement to indicate the basis of the opinion.
- Keep a dated note of the sources you checked before you publish. Builds on Teknika rules 1 and 18. Adds: under section 4, the court asks whether the belief that publication was in the public interest was reasonable in all the circumstances.
- Ask for comment and give the reply alongside the allegation. Record when and how you asked. Builds on Teknika rule 1. This helps show what you did to check the account.
- Give each side’s account accurately and impartially. Builds on Teknika rules 1 and 6. Section 4(3) concerns a dispute to which the claimant was a party. For a qualifying account, the court disregards omitted verification of the imputation when assessing reasonable belief in the public interest of publication.
- Check whether proceedings are active and whether any order restricts reporting. Describe the stage reached without implying guilt from a charge. Builds on Teknika rules 1, 4 and 5. This reduces the risk of prejudicing proceedings.
- Check automatic restrictions as well as court orders. Review pre-charge identification and combinations of details such as school and photograph. Privilege in defamation does not lift reporting restrictions. Builds on Teknika rules 1, 5 and 14.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in England and Wales before you publish.

**Checked:** 2026-12-14. Read sections 1 to 4 and 17 of the Defamation Act 2013 and sections 2 and 4 of the Contempt of Court Act 1981 on legislation.gov.uk. Checked *Serafin* on Find Case Law. On 2026-12-15 checked the additional statutes linked above, section 4 and the UK Supreme Court judgment in *Bloomberg*.

<!-- section: et -->

### Selge eesti keel (`et`)

**Where:** Estonia. The edition uses standard written Estonian as used in Estonia.

**Law:**
- [Võlaõigusseadus (Law of Obligations Act), §§ 1046 and 1047, Riigi Teataja English translation of 2025-11-25](https://www.riigiteataja.ee/public-api/api/v1/en/akt/525112025001/blob-html) ([Wayback](https://web.archive.org/web/20261215125138/https://www.riigiteataja.ee/public-api/api/v1/en/akt/525112025001/blob-html "Captured 2026-12-15")) covers undue value judgements and harmful factual disclosures. Section 1046 requires weighing competing rights and interests. Section 1047(4) allows the affected person to demand refutation or correction of incorrect information at the publisher’s expense even if disclosure was lawful.
- [Supreme Court, March 2023 case-law overview, case 2-21-5449/19, p. 6](https://www.riigikohus.ee/sites/default/files/elfinder/ylevaated/2023/RK_praktika_03_2023.pdf#page=6) ([Wayback](https://web.archive.org/web/20260416210828/https://www.riigikohus.ee/sites/default/files/elfinder/ylevaated/2023/RK_praktika_03_2023.pdf#page=6 "Captured 2026-04-16")) explains how the court assesses an implied factual allegation that damages reputation, including what the publisher knew, how the claim was checked, who must prove truth and how competing rights are weighed.

**Writing rules:**
- Check implied claims as carefully as express ones. Keep evidence of the facts and your checks. Builds on Teknika rules 1, 4. Adds: Section 1047(2) puts proof of truth on the publisher for defamatory or economically harmful facts. Under § 1047(3), a legitimate interest of the publisher or recipient coupled with verification proportionate to the potential harm can justify disclosure.
- Do not leave out context or qualifiers that make a factual statement complete and accurate. Builds on Teknika rule 5. Adds: Section 1047(1) covers misleading or incomplete facts that infringe personality rights or interfere with economic or professional activity. The publisher can show they neither knew nor should have known of the inaccuracy or omission.
- Avoid inappropriate value judgements, judging words and unstated motives about a named person or body. Builds on Teknika rules 3, 6, 7. Adds: Section 1046(1) covers defamation by inappropriate value judgement and weighs the type, cause and motive of the interference.
- Publish a clear retraction or correction promptly if a published factual statement turns out to be wrong. Builds on Teknika rules 1, 4. Adds: Under § 1047(4), the affected party can demand retraction or correction at the publisher's expense regardless of whether disclosure was unlawful. Prompt action is an editorial precaution.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Estonia before you publish.

**Checked:** 2026-12-14. Opened the Riigi Teataja translation for 2025-11-21 to 2026-06-29 and the Supreme Court’s official overview. The current consolidation did not display the provisions, so later amendments could not be excluded.

<!-- section: fo -->

### Greitt føroyskt (`fo`)

**Where:** The Faroe Islands (standard written Faroese, as `README.fo.md` states). Criminal defamation is governed by a Faroese parliamentary Act (criminal law was transferred from Denmark to the Faroe Islands), while civil compensation for non-pecuniary harm to honour applies under a Danish Royal Decree extending the Danish Liability in Damages Act to the Faroe Islands.

**Law:**
- [Faroese Penal Code (*Revsilógin*, *Løgtingslógarkunngerð nr. 8 frá 20.02.2024 um revsing*), §§ 267 to 271](https://logir.fo/Logtingslogarkunngerd/8-fra-20-02-2024-um-revsing-Revsilogin) ([Wayback](https://web.archive.org/web/20260303200817/https://www.logir.fo/Logtingslogarkunngerd/8-fra-20-02-2024-um-revsing-Revsilogin "Captured 2026-03-03")): Faroese Act penalising degrading words or allegations liable to harm public reputation (§ 267) and allegations made against better knowledge or without reasonable grounds (§ 268), exempting allegations proved true or made in good faith under a duty to speak or to protect an evident public, own or third-party interest (§ 269), penalising improperly degrading wording or groundless offensive remarks even if truth is proved (§ 270), and barring proof of a criminal act after a final acquittal (§ 271).
- [Danish Royal Decree extending the Liability in Damages Act to the Faroe Islands (*Anordning nr. 582 af 23. juni 2008 om ikrafttræden for Færøerne af lov om erstatningsansvar*), § 26](https://logir.fo/Anordning/582-fra-23-06-2008-om-ikrafttraeden-for-Faeroerne-af-lov-om-erstatningsansvar) ([Wayback](https://web.archive.org/web/20260221165247/https://logir.fo/Anordning/582-fra-23-06-2008-om-ikrafttraeden-for-Faeroerne-af-lov-om-erstatningsansvar "Captured 2026-02-21")): Danish law in force in the Faroe Islands requiring anyone responsible for an unlawful infringement of another person's honour, privacy, liberty or person to pay compensation for non-pecuniary harm (*tort*).
- [Faroese Media Liability Act, 45/2006, §§ 34 and 36 to 40](https://logir.fo/Logtingslog/45-fra-16-05-2006-um-fjolmidlaabyrgd-sum-broytt-vid-logtingslog-nr-30-fra-30-april) ([Wayback](https://web.archive.org/web/20250916081356/https://logir.fo/Logtingslog/45-fra-16-05-2006-um-fjolmidlaabyrgd-sum-broytt-vid-logtingslog-nr-30-fra-30-april "Captured 2025-09-16")) requires good media practice. In covered media, the person concerned may request a reply to factual information that could cause substantial financial or other harm. This right does not apply if the information is accurate beyond doubt. Send the written request to the editor within four weeks of publication. Separate rules apply to broadcast advertising.

**Writing rules:**
- Never make or spread a reputation-damaging accusation unless you can prove it true or have reasonable grounds to believe it true at publication. Builds on Teknika rules 1, 4, 5. Adds: *Revsilógin* § 268 raises penalties when an allegation is spread against better knowledge or without reasonable grounds.
- When reporting an unproved allegation in good faith, tie it clearly to a duty to inform or an evident public interest and name the source. Builds on Teknika rules 1, 4. Adds: *Revsilógin* § 269(1) exempts good-faith allegations only where the speaker had a duty to speak or rightly protected an evident public or legitimate interest.
- Keep wording neutral and measured even when a damaging statement is true. Builds on Teknika rules 6, 7. Adds: Under *Revsilógin* § 270, an improperly degrading form or lack of reasonable cause can still be punished even if truth is proved.
- Never repeat an accusation of a crime after a court has finally acquitted the person. Builds on Teknika rules 4, 5. Adds: *Revsilógin* § 271 bars proving a criminal act after a final acquittal in the Kingdom of Denmark or abroad.
- Avoid unnecessary attacks on honour or private life, which also trigger civil damages. Builds on Teknika rules 3, 7. Adds: Danish Royal Decree no. 582/2008 § 26 imposes civil compensation (*tort*) for unlawful infringements of honour or privacy in the Faroe Islands.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Faroe Islands before you publish.

**Checked:** 2026-12-14. Opened *Revsilógin* (8/2024), *Anordning nr. 582/2008* and *Løgtingslóg nr. 45/2006 um fjølmiðlaábyrgd* as amended in 2021 on `logir.fo`.

<!-- section: fi -->

### Selkeä suomi (`fi`)

**Where:** Finland, for standard written Finnish.

**Law:**
- [Criminal Code, 39/1889, ch. 24 §§ 8–10](https://www.finlex.fi/fi/lainsaadanto/1889/39-001#chp_24) ([Wayback](https://web.archive.org/web/20261207185729/https://www.finlex.fi/fi/lainsaadanto/1889/39-001#chp_24 "Captured 2026-12-07")): It penalises harmful false information or insinuation, other disparagement and certain disclosures of private life, with exceptions for specified public-interest expression.
- [Act 460/2003 on freedom of expression in mass media, §§ 8 to 11](https://www.finlex.fi/fi/lainsaadanto/2003/460/muutoshistoria/20250410) ([Wayback](https://web.archive.org/web/20261215125930/https://www.finlex.fi/fi/lainsaadanto/2003/460/muutoshistoria/20250410 "Captured 2026-12-15")) covers replies and corrections. Individuals with reasonable grounds to feel offended can reply in specified media. Individuals, organisations, foundations and authorities can seek correction of inaccurate information about them or their activities. An exception applies if the error is so minor that correction is clearly unnecessary. Submit either request to the responsible editor within 14 days of publication in the form required by § 11.

**Writing rules:**
- Check the facts and what the headline, caption or juxtaposition implies. Builds on Teknika rules 1, 4, 5. Adds: A false insinuation can be defamatory even without an explicit accusation.
- Focus public criticism on the conduct and keep wording within what the circumstances justify. Builds on Teknika rules 3, 6, 7. Adds: Other disparagement can be an offence even without a false factual assertion.
- Check why each piece of private information is necessary for the matter of public importance. Builds on Teknika rules 1, 5. Adds: Even accurate private information can trigger liability.
- Route reply and correction requests promptly and keep the original coverage. Builds on Teknika rules 1, 5. Adds: The media statute supplies different conditions and a procedure for each request.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Finland before you publish.

**Checked:** 2026-12-14. Opened both Finlex statutes, including the consolidated text of each act.

<!-- section: fr -->

### Français Simple (`fr`)

**Where:** France. This edition uses European French. This section does not cover the laws of other French-speaking countries. See also [Swiss federal law](#rumantsch-simpel-rm) and [Luxembourg](#kloert-lëtzebuergesch-lb).

**Law:**
- [Loi du 29 juillet 1881, art. 29](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419790) ([Wayback](https://web.archive.org/web/20250330215823/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419790 "Captured 2025-03-30")) defines *diffamation* as alleging a fact that harms a person’s or body’s honour or reputation. Repeating it, expressing doubt or omitting the name can still expose the writer to liability if readers can identify the subject. An abusive expression imputing no fact can be *injure*. [Articles 30–33](https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006070722) ([Wayback](https://web.archive.org/web/20250307131911/https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006070722 "Captured 2025-03-07")) cover public offences. [Code pénal, arts. R621-1 and R621-2](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165410) ([Wayback](https://web.archive.org/web/20241205234552/https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165410 "Captured 2024-12-05")) cover non-public defamation and unprovoked non-public insult.
- [Article 35](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044568131) ([Wayback](https://web.archive.org/web/20240809194119/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044568131 "Captured 2024-08-09")) generally allows proof of truth. It excludes private life except for offences against minors listed in Code pénal arts. 222-23 to 222-32 and 227-22 to 227-27. Proof must cover the allegation in its entirety ([Cour de cassation, 99-85.528](https://www.legifrance.gouv.fr/juri/id/JURITEXT000007068987/) ([Wayback](https://web.archive.org/web/20240612161951/https://www.legifrance.gouv.fr/juri/id/JURITEXT000007068987/ "Captured 2024-06-12"))). Under [art. 55](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033975064) ([Wayback](https://web.archive.org/web/20241227133708/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033975064 "Captured 2024-12-27")), a defendant invoking truth must formally serve the specified facts, document copies and witness details within ten days after service of the summons.
- [Cour de cassation, 10-11.784](https://www.legifrance.gouv.fr/juri/id/JURITEXT000023741937) ([Wayback](https://web.archive.org/web/20240527063340/https://www.courdecassation.fr/decision/60796bc39ba5988459c49b1a "Captured 2024-05-27 on the court website")) distinguishes good faith from proof of truth. Under [22-84.763, para. 12](https://www.legifrance.gouv.fr/juri/id/JURITEXT000048059181) ([Wayback](https://web.archive.org/web/20231006172910/https://www.courdecassation.fr/decision/64f6ce5ad97cb2d9697f0a0b "Captured 2023-10-06 on the court website")) and [25-81.031, paras. 9–10](https://www.legifrance.gouv.fr/juri/id/JURITEXT000054218132) ([Local extract](../teknika/resources/third_party/legal-sources/fr-25-81031.txt "Retrieved 2026-12-15")), courts first consider public interest and a sufficient factual basis, corresponding to legitimate purpose and serious inquiry. When both are present, they judge restraint in wording and absence of personal animosity less strictly.
- [Code civil, art. 9-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006419316) ([Wayback](https://web.archive.org/web/20250113235427/https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006419316 "Captured 2025-01-13")) allows a judge to order a correction or other measures when someone is publicly presented as guilty before any conviction for acts under investigation or judicial inquiry.
- [Press law, art. 13](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419687) ([Wayback](https://web.archive.org/web/20250225021831/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419687 "Captured 2025-02-25")) requires the publication director to print qualifying replies from people named or identified in a newspaper or periodical. Dailies normally have three days from receipt. During election periods they have 24 hours, with delivery at least six hours before printing. Other periodicals must use the first issue after the second day following receipt. Placement, type and length rules apply.
- For online services, [Law 2004-575, article 1-1 III](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000049568614) ([Wayback](https://web.archive.org/web/20240913011307/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000049568614 "Captured 2024-09-13")) gives a named or designated person three months from public availability to request a reply. The publication director must insert a qualifying reply within three days of receipt. The [decree of 2007-10-24, article 1](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006269123) ([Wayback](https://web.archive.org/web/20241208121153/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006269123 "Captured 2024-12-08")) excludes its procedure when the service lets users respond directly to the message concerning them.
- [Press law, article 39 quinquies](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419789) ([Wayback](https://web.archive.org/web/20250115223120/https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419789 "Captured 2025-01-15")) prohibits disclosing the identity or identifiable image of a victim of *agression sexuelle* or *atteinte sexuelle* through any medium. This provision does not apply when the victim has given written consent.
- [Conseil constitutionnel, 2011-131 QPC, paras. 5–7](https://www.legifrance.gouv.fr/cons/id/CONSTEXT000024062332) ([Wayback](https://web.archive.org/web/20261003091930/https://www.conseil-constitutionnel.fr/decision/2011/2011131QPC.htm "Captured 2026-10-03 on the court website")) struck down the blanket ban on proving facts more than ten years old. See also the [Breton section](#brezhoneg-sklaer-br) for civil good faith and online removal decisions.

**Writing rules:**
- Record the public interest, the evidence for each damaging allegation and what you checked before publication. Builds on Teknika rules 1 and 4. Keep dated copies so an editor can check the full meaning readers will take from the text.
- Use measured language and avoid personal attacks. Keep the source’s qualifiers and attribute any uncertainty. Builds on Teknika rules 3, 4, 5, 6 and 7. A question, conditional verb or insinuation can still convey a factual accusation.
- Omit unnecessary identifying or private details. Seek legal review before including intimate facts. Builds on Teknika rules 1 and 5. Even a true allegation may fall within article 35’s private-life restriction. Verify written consent and check other restrictions before disclosing details covered by article 39 quinquies.
- Give the source and stage of criminal proceedings in both headline and text. Builds on Teknika rules 1, 4, 5 and 18. Distinguish an investigation, a first conviction and a pending appeal.
- Give the person’s account alongside the allegation. Log any formal reply request and forward it immediately to the publication director. Builds on Teknika rules 1 and 5. Distinguish pre-publication comment from a formal reply. Check the rules for each medium separately.
- Cite a source for every statement about the person. Report uncertainty only when a named source states it, as in “selon le rapport, le coût pourrait augmenter”. Never use the journalistic conditional (“le ministre aurait”) to imply an unverified allegation. Builds on Teknika rules 1, 4 and 5.
- As an editorial safeguard, pass the story to another writer if you have a personal dispute or competing interest. Builds on Teknika rules 3, 6 and 7. The writer’s relationship to the subject can matter when a court assesses good faith.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Read the statutes and decisions on Légifrance. On 2026-12-15 checked article 39 quinquies and the online reply provisions linked above.

<!-- section: gl -->

### Galego Claro (`gl`)

**Where:** Galicia, Spain, for standard Galician.

**Law:**
- [Spanish Constitution, arts. 20(1)(d), 20(4) and 24(2)](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20) ([Wayback](https://web.archive.org/web/20261214102435/https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20 "Captured 2026-12-14")): It protects verified information and the presumption of innocence, with limits on freedom of information to protect rights such as honour, privacy and image.
- [Criminal Code, Organic Law 10/1995, arts. 205, 207, 208 and 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205 "Captured 2026-12-14")): These provisions cover accusations of crime made with knowledge of falsity or reckless disregard for truth, serious insults subject to art. 173(4), and separate truth defences.
- [Civil Protection of Honour, Organic Law 1/1982, arts. 7(7) and 8](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7) ([Wayback](https://web.archive.org/web/20261211211312/https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7 "Captured 2026-12-11")): It protects against statements of fact and judgements that harm dignity through damage to reputation or self-esteem, subject to statutory exceptions.
- For correction deadlines, exceptions and neutral reporting, follow the [Spanish section](#español-claro-es).
- [Constitutional Court, STC 6/1988, ground 5](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947) ([Wayback](https://web.archive.org/web/20260509223926/https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947 "Captured 2026-05-09")): The court requires prior checking against objective information and excludes presenting rumours as facts.

**Writing rules:**
- Check a damaging statement against objective evidence before publication. Builds on Teknika rules 1, 4. Adds: Keep the records you checked and the result of each check.
- Name the authority and give the exact stage of a criminal case. Builds on Teknika rules 1, 4, 5. Adds: State a finding of guilt only to the extent supported by the court record.
- Describe the conduct in neutral terms and check what the whole passage implies. Builds on Teknika rules 5, 6, 7. Adds: Proof of truth has different limits for accusations of crime and for insults.
- Send correction requests to the editor promptly and preserve the challenged wording. Builds on Teknika rules 1, 5. Adds: The statutory process has short deadlines for requests and publication.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened the BOE texts of the Constitution and three organic laws, and the Constitutional Court's STC 6/1988.

<!-- section: de -->

### Einfaches Deutsch (`de`)

**Where:** Germany. This edition uses European German. This section does not cover the laws of other German-speaking countries. See also [Swiss federal law](#rumantsch-simpel-rm) and [Luxembourg](#kloert-lëtzebuergesch-lb).

**Law:**
- [Strafgesetzbuch (StGB), § 185 Beleidigung](https://www.gesetze-im-internet.de/stgb/__185.html) ([Wayback](https://web.archive.org/web/20261128042501/https://www.gesetze-im-internet.de/stgb/__185.html "Captured 2026-11-28")): insult is a criminal offence, with a higher penalty when it is public or spread as content.
- [StGB, § 186 Üble Nachrede](https://www.gesetze-im-internet.de/stgb/__186.html) ([Wayback](https://web.archive.org/web/20261205135020/https://www.gesetze-im-internet.de/stgb/__186.html "Captured 2026-12-05")): asserting or spreading a fact about another person that can bring them into contempt is punishable "wenn nicht diese Tatsache erweislich wahr ist".
- [StGB, § 187 Verleumdung](https://www.gesetze-im-internet.de/stgb/__187.html) ([Wayback](https://web.archive.org/web/20261209112115/https://www.gesetze-im-internet.de/stgb/__187.html "Captured 2026-12-09")): asserting or spreading an untrue fact against better knowledge carries a higher penalty.
- [StGB, § 188](https://www.gesetze-im-internet.de/stgb/__188.html) ([Wayback](https://web.archive.org/web/20261121030419/https://www.gesetze-im-internet.de/stgb/__188.html "Captured 2026-11-21")) increases penalties for qualifying public, assembly or disseminated offences against a political figure, including at local level. The motive must relate to the person’s public position and the act must be capable of substantially hindering their public work.
- [StGB, § 190 Wahrheitsbeweis durch Strafurteil](https://www.gesetze-im-internet.de/stgb/__190.html) ([Wayback](https://web.archive.org/web/20261115024934/https://www.gesetze-im-internet.de/stgb/__190.html "Captured 2026-11-15")): a final conviction proves the truth of an alleged offence. A final acquittal before the statement excludes the proof of truth.
- [StGB, § 192](https://www.gesetze-im-internet.de/stgb/__192.html) ([Wayback](https://web.archive.org/web/20261115024707/https://www.gesetze-im-internet.de/stgb/__192.html "Captured 2026-11-15")) allows punishment under § 185 even for a proven fact if the wording or circumstances amount to an insult.
- [StGB, § 193 Wahrnehmung berechtigter Interessen](https://www.gesetze-im-internet.de/stgb/__193.html) ([Wayback](https://web.archive.org/web/20261115024947/https://www.gesetze-im-internet.de/stgb/__193.html "Captured 2026-11-15")): statements made to safeguard legitimate interests are punishable only if the form or the circumstances show an insult.
- [Bundesverfassungsgericht, Beschluss vom 10. November 1998, 1 BvR 1531/96](https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/1998/11/rs19981110_1bvr153196.html) ([Wayback](https://web.archive.org/web/20260104115211/https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/1998/11/rs19981110_1bvr153196.html "Captured 2026-01-04")), paragraphs 52 to 56: a person who states negative facts about others has duties of care ("Sorgfaltspflichten"). The duties are stricter for the media than for private persons. If the duties were met, a claim later found untrue is lawful at the time it was made. A person who cannot support a claim with facts ("Belegtatsachen") is treated as if the claim were untrue.
- [Bundesgerichtshof, Urteil vom 20. Juni 2023, VI ZR 262/21](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/VI_ZS/2021/VI_ZR_262-21.pdf?__blob=publicationFile&v=1) ([Local PDF](../teknika/resources/third_party/legal-sources/bgh-vi-zr-262-21.pdf "Retrieved 2026-12-15")) (ECLI:DE:BGH:2023:200623UVIZR262.21.0), headnote: reporting a suspicion about an identifiable person needs a minimum of evidence. It must not present the person as already proven guilty ("Vorverurteilung"). A statement of the person must normally be requested before publication.
- In [Bundesgerichtshof, VI ZR 87/24, pages 14 and 15](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/VI_ZS/2024/VI_ZR__87-24.pdf?__blob=publicationFile&v=1#page=14) ([Local PDF](../teknika/resources/third_party/legal-sources/bgh-vi-zr-87-24.pdf#page=14 "Retrieved 2026-12-15")), the public had a legitimate interest in a report about suspected police violence. That interest did not outweigh the officer’s personality rights in the identifiable photograph at that stage.

**Writing rules:**
- Hold evidence for each negative fact about a person, and name it. Builds on Teknika rules 1 and 2. Adds: a claim that you cannot support with facts is treated as untrue.
- When you report a suspicion, say that it is a suspicion, who holds it and what evidence they give. Never write as if the person were already convicted. Builds on Teknika rules 1, 4 and 5. Adds: the Federal Court of Justice forbids a prejudging account of a suspicion.
- Weigh the need to identify the person separately from the public interest in the incident. Check whether a role suffices and whether the photograph still identifies them. Builds on Teknika rules 1 and 14.
- Ask the person or body for a statement before you publish, and report it next to the suspicion. Builds on Teknika rule 1. Adds: the request is normally required for reporting a suspicion.
- Write "convicted" only after a final judgment, and give the court and the date. After an acquittal, never repeat the accusation as true. Builds on Teknika rules 1, 5 and 18. Adds: under § 190, a final judgment settles the truth of an alleged offence.
- Use no insulting words, also when a statement is justified. Builds on Teknika rules 6 and 7. Adds: under § 193, the form of a statement made for legitimate interests can still make it an insult.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Germany before you publish.

**Checked:** 2026-12-14. Opened gesetze-im-internet.de for §§ 185, 186, 187, 188, 190, 192, 193 and 194 StGB. Opened the decision of the Bundesverfassungsgericht on its own site and the judgment of the Bundesgerichtshof on its own site. Not opened: the press laws of the Länder, which set the right of reply ("Gegendarstellung"). They are not listed. On 2026-12-15 checked VI ZR 87/24 on the court’s site.

<!-- section: el -->

### Σαφή Ελληνικά (`el`)

**Where:** Greece, for Standard Modern Greek in monotonic spelling.

**Law:**
- [Law 5090/2024, arts. 53–54, 136(a) and 138](https://api.et.gr/apiLAW/1/2024/5090/pdf#page=21) ([Wayback](https://web.archive.org/web/20261215130354/https://api.et.gr/apiLAW/1/2024/5090/pdf#page=21 "Captured 2026-12-15")): From 2024-05-01 it repealed Penal Code arts. 362 and 367 and revised arts. 361 and 363. Art. 361 requires a purpose to insult. Art. 363 covers knowingly asserting or spreading a false fact before a third party where the fact could harm honour or reputation. Public officials and employees who learn allegations about the parties in the course of their duties in civil, criminal or administrative proceedings do not count as third parties for this purpose.
- [Civil Code, Presidential Decree 456/1984, arts. 57, 59, 914, 920 and 932](https://www.ministryofjustice.gr/wp-content/uploads/2019/10/%CE%91%CF%83%CF%84%CE%B9%CE%BA%CF%8C%CF%82-%CE%9A%CF%8E%CE%B4%CE%B9%CE%BA%CE%B1%CF%82.pdf) ([Wayback](https://web.archive.org/web/20261004130758/https://www.ministryofjustice.gr/wp-content/uploads/2019/10/%CE%91%CF%83%CF%84%CE%B9%CE%BA%CF%8C%CF%82-%CE%9A%CF%8E%CE%B4%CE%B9%CE%BA%CE%B1%CF%82.pdf "Captured 2026-10-04")): Art. 57 allows a person to seek an end to unlawful interference with personality rights and prevent repetition. Arts. 59, 914 and 932 address redress for moral harm and damages for unlawful, culpable harm.
- [Supreme Civil and Criminal Court, Decision 594/2025](https://www.areiospagos.gr/nomologia/apofaseis_DISPLAY.asp?apof=594_2025&cd=X3DISV49WTQBCXB81T08V40Q55G2ES) ([Local extract](../teknika/resources/third_party/legal-sources/gr-594-2025.txt "Retrieved 2026-12-15")): Art. 920 damages require false reports asserted or spread knowingly or negligently, a real danger to an individual’s or legal entity’s credit, profession or prospects, and resulting damage.
- [Piraeus Court of Appeal, Decision 576/2026](https://www.efeteio-peir.gr/?p=16535) ([Wayback](https://web.archive.org/web/20261012091956/https://www.efeteio-peir.gr/?p=16535 "Captured 2026-10-12")): It confirms the repeal dates and distinguishes the current criminal provisions from the civil rules applied to the 2022 statements at issue.
- [Piraeus Court of Appeal, Decision 611/2025](https://www.efeteio-peir.gr/?p=14968) ([Wayback](https://web.archive.org/web/20260610211532/https://www.efeteio-peir.gr/?p=14968 "Captured 2026-06-10")) rejected a defence under former art. 367(1)(c) in a civil insult claim concerning court filings. It also rejected the argument that arts. 361(2) and 308(4) had absorbed that defence.
- [Greek Constitution, art. 14(5)](https://www.hellenicparliament.gr/vouli-ton-ellinon/to-politevma/syntagma/article-14/) ([Wayback](https://web.archive.org/web/20261028074218/https://www.hellenicparliament.gr/vouli-ton-ellinon/to-politevma/syntagma/article-14/ "Captured 2026-10-28")): An affected person has a right of reply. Inaccurate reporting requires full and immediate correction. For insulting or defamatory coverage the outlet must immediately publish or broadcast the reply.

**Writing rules:**
- Check each factual charge and keep the evidence used before publication. Builds on Teknika rules 1, 4. Adds: Negligent false reporting can engage art. 920 even where knowledge of falsity under art. 363 cannot be shown.
- Name the court or authority and state the current stage of the case. Builds on Teknika rules 1, 4, 5. Adds: Keep an accusation, a charge and a court finding distinct in the headline and text.
- Describe the conduct in neutral terms and document why the detail matters. Builds on Teknika rules 6, 7. Adds: Check for a purpose to insult under art. 361. Do not rely on former art. 367 as a public-interest defence for new reporting.
- Record and immediately route a correction or reply request from the person covered. Builds on Teknika rules 1, 5. Adds: Art. 14(5) gives the person a right of reply and requires action by the outlet.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Greece before you publish.

**Checked:** 2026-12-14. Opened Law 5090/2024, the Ministry of Justice’s Civil Code, the Constitution and all three decisions. Both Piraeus cases concerned conduct before 2024-05-01. They do not settle every civil justification for later reporting.

<!-- section: hu -->

### Közérthető magyar (`hu`)

**Where:** Hungary, for Hungarian as written in Hungary.

**Law:**
- [Criminal Code, Act C of 2012, §§ 226–229 and 231(2)](https://njt.jog.gov.hu/jogszabaly/2012-100-00-00) ([Wayback](https://web.archive.org/web/20261118181937/https://njt.jog.gov.hu/jogszabaly/2012-100-00-00 "Captured 2026-11-18")): It covers defamation and insult, limits proof of truth to justified disclosures, and exempts insult against law-enforcement or civilian national security service members from the usual private-motion requirement.
- [Civil Code, Act V of 2013, §§ 2:44–45](https://njt.jog.gov.hu/jogszabaly/2013-5-00-00) ([Wayback](https://web.archive.org/web/20261204122025/https://njt.jog.gov.hu/jogszabaly/2013-5-00-00 "Captured 2026-12-04")): It protects personality rights and reputation, including against true facts presented in a false light, and limits interference in public debate.
- [Act CIV of 2010 on Freedom of the Press and the Fundamental Rules of Media Content, § 12](https://njt.jog.gov.hu/jogszabaly/2010-104-00-00) ([Wayback](https://web.archive.org/web/20261212003612/https://njt.jog.gov.hu/jogszabaly/2010-104-00-00 "Captured 2026-12-12")): It entitles a person to request a published correction for false factual assertions or true facts presented in a false light.
- [Constitutional Court, Order 3310/2025 (X. 22.) AB](https://media.alkotmanybirosag.hu/2025/01/15szam_alairt_jav.pdf#page=39) ([Wayback](https://web.archive.org/web/20261215130501/https://media.alkotmanybirosag.hu/2025/01/15szam_alairt_jav.pdf#page=39 "Captured 2026-12-15")): The court declined to admit a challenge to the public-affairs exceptions in §§ 226(3) and 227(3).

**Writing rules:**
- Keep proof for each damaging fact and record the public or legitimate interest that justifies disclosing it. Builds on Teknika rules 1, 4. Adds: Section 229 allows proof of truth only where that interest justified the disclosure.
- Check what a reader would infer from the selection, wording and order of true facts. Builds on Teknika rules 3, 5, 6. Adds: The Civil Code also covers a true fact placed in a false light.
- Focus on public conduct and keep personal and family details out unless the law permits their use. Builds on Teknika rules 1, 6, 7. Adds: The public-affairs exceptions have limits tied to dignity, medium and context.
- Preserve the original wording and send a correction request to the responsible editor promptly. Builds on Teknika rules 1, 5. Adds: Section 12 sets deadlines that depend on the medium.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Hungary before you publish.

**Checked:** 2026-12-14. Opened the three acts on the National Legislation Database and the Constitutional Court order.

<!-- section: is -->

### Skýr íslenska (`is`)

**Where:** Iceland (standard written Icelandic, as `README.is.md` states).

**Law:**
- [Constitution no. 33/1944, arts. 71 and 73](https://www.althingi.is/lagas/nuna/1944033.html) ([Wayback](https://web.archive.org/web/20261106155223/https://www.althingi.is/lagas/nuna/1944033.html "Captured 2026-11-06")) protects privacy and freedom of expression. Statutory restrictions to protect others’ rights or reputation must be necessary and consistent with democratic traditions.
- [General Penal Code no. 19/1940, ch. XXV](https://www.althingi.is/altext/lagasofn/nuna/1940019.html) ([Wayback](https://web.archive.org/web/20231028031022/https://www.althingi.is/altext/lagasofn/nuna/1940019.html "Captured 2023-10-28")) covers insults and damaging imputations, including repetition (arts. 234–235). Article 236 addresses knowing falsehood and public allegations made without probable grounds for believing them true. A court may declare improper remarks null and void at the injured party’s request (art. 241).
- [Tort Liability Act no. 50/1993, art. 26(1)(b)](https://www.althingi.is/lagas/nuna/1993050.html) ([Wayback](https://web.archive.org/web/20260831135801/https://www.althingi.is/lagas/nuna/1993050.html "Captured 2026-08-31")) allows compensation for non-pecuniary harm from an unlawful infringement of honour.
- [Media Act no. 38/2011, arts. 25, 26 and 36](https://www.althingi.is/lagas/nuna/2011038.html) ([Wayback](https://web.archive.org/web/20260918160014/https://www.althingi.is/lagas/nuna/2011038.html "Captured 2026-09-18")) protects sources who request anonymity at licensed or registered outlets, subject to statutory exceptions. Media providers must observe accuracy and objectivity in news and news-related content. Factual errors harming legitimate interests can trigger a prompt, prominent, free reply or equivalent remedy. Article 36 lists grounds for refusal and requires notice of refusal within three days of the request.
- [European Court of Human Rights, *Halldórsson v. Iceland*, no. 44322/13, 4 July 2017, paras. 19–20 and 49–56](https://hudoc.echr.coe.int/app/conversion/docx/pdf?filename=CASE+OF+HALLD%C3%93RSSON+v.+ICELAND.pdf&id=001-174996&library=ECHR&logEvent=False#page=7) ([Wayback](https://web.archive.org/web/20261215130530/https://hudoc.echr.coe.int/app/conversion/docx/pdf?filename=CASE+OF+HALLD%C3%93RSSON+v.+ICELAND.pdf&id=001-174996&library=ECHR&logEvent=False#page=7 "Captured 2026-12-15")) found no violation of Article 10. Iceland’s Supreme Court had declared the remarks null and void and awarded damages. The report as a whole implied criminal conduct. The journalist had not documented the basis for the allegation or shown that he sought the subject’s account as the broadcaster’s rules required.

**Writing rules:**
- Report only the procedural stage the source confirms. Builds on Teknika rules 4, 5 and 6. In *Halldórsson*, confirmation that a transaction was under investigation did not establish that the person had been charged or convicted.
- Keep evidence for serious allegations. Protect confidential sources and attribute the published account to an identifiable public record or outlet where possible. Builds on Teknika rules 1 and 4. Do not disclose a protected identity to satisfy a naming rule. Source protection leaves the need for verification in place.
- Seek the person’s account before publication and include any relevant reply. Refer formal requests for a reply to the editor immediately. Builds on Teknika rules 1, 6 and 7. These are separate steps before and after publication.
- Read headlines, summaries and captions alongside the visuals and text. Builds on Teknika rules 4, 5 and 7. The combined presentation can suggest an accusation that the evidence does not support.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in Iceland before you publish.

**Checked:** 2026-12-14. Read the four statutes in Alþingi’s legislation collection and the judgment on HUDOC. The Icelandic Supreme Court’s reasoning of 15 November 2012 is quoted in paragraph 20 of the European Court’s judgment.

<!-- section: ga -->

### Gaeilge Shoiléir (`ga`)

**Where:** Ireland, for standard Irish as written in Ireland.

**Law:**
- [Defamation Act 2009, No. 31 of 2009, ss. 6, 12, 16, 20–22, 26–26A and 30](https://revisedacts.lawreform.ie/eli/2009/act/31/revised/en/html) ([Wayback](https://web.archive.org/web/20260610055154/https://revisedacts.lawreform.ie/eli/2009/act/31/revised/en/html "Captured 2026-06-10")): It defines civil defamation, sets a serious-harm threshold for bodies corporate, provides defences and allows offers to make amends and correction orders.
- [Defamation (Amendment) Act 2026, No. 2 of 2026, ss. 6, 11 and 12](https://www.irishstatutebook.ie/eli/2026/act/2/enacted/en/pdf) ([Wayback](https://web.archive.org/web/20260618135446/https://www.irishstatutebook.ie/eli/2026/act/2/enacted/en/pdf "Captured 2026-06-18")): It introduced the corporate threshold, replaced the fair-publication defence and abolished the common-law Reynolds defence for causes of action accruing on or after commencement.
- [Commencement Order, S.I. No. 61 of 2026, art. 2](https://www.irishstatutebook.ie/eli/2026/si/61/made/en/pdf) ([Wayback](https://web.archive.org/web/20260614134338/https://www.irishstatutebook.ie/eli/2026/si/61/made/en/pdf "Captured 2026-06-14")): It brought these amendments into force on 2026-03-01.

**Writing rules:**
- Keep evidence that supports the material substance of each defamatory imputation. Builds on Teknika rules 1, 4, 5. Adds: The defendant must prove truth in all material respects to rely on section 16.
- Record why publication serves a public interest and keep the enquiries and checks you made in good faith. Builds on Teknika rules 1, 3, 4. Adds: Section 26 links reasonable belief in the public interest to enquiries and checks.
- When reporting a dispute, name each side and give any available reply fairly and in context. Builds on Teknika rules 1, 5, 6. Adds: Section 26(3) treats an accurate and impartial account differently when assessing verification.
- Mark attributed opinion as opinion and identify the facts it rests on. Builds on Teknika rules 1, 4, 7. Adds: Honest opinion has separate factual-basis and public-interest requirements.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Ireland before you publish.

**Checked:** 2026-12-14. Opened the Law Reform Commission's revised 2009 Act, the enacted 2026 Act and commencement order in English, and the eISB amendments index. The Irish-language page for the 2009 Act did not open.

<!-- section: it -->

### Italiano Chiaro (`it`)

**Where:** Italy. This edition uses European Italian. This section does not cover the laws of other Italian-speaking countries. For Switzerland see [Swiss federal law](#rumantsch-simpel-rm).

**Law:**
- [Codice penale, art. 595](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art595) ([Wayback](https://web.archive.org/web/20261215130619/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art595 "Captured 2026-12-15")) covers damage to another’s reputation in communication with several people. Attributing a specific fact and using the press or other means of publicity carry higher penalties.
- [Article 594](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art594) ([Wayback](https://web.archive.org/web/20261215130708/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art594 "Captured 2026-12-15")) on *ingiuria* was repealed. Direct insults can still attract civil penalties under [Decreto legislativo 7/2016, art. 4](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-01-15;7~art4) ([Wayback](https://web.archive.org/web/20261215130804/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2016-01-15;7~art4 "Captured 2026-12-15")).
- [Article 596](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art596) ([Wayback](https://web.archive.org/web/20261215130912/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art596 "Captured 2026-12-15")) limits proof of truth as a defence in its own right. For a specific fact, proof is always admissible in criminal proceedings if it concerns a public official’s duties, criminal proceedings against the subject over that fact are pending or begin, or the complainant formally requests a finding on truth. The manner of expression can itself fall under article 595(1). [Article 51](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art51) ([Wayback](https://web.archive.org/web/20251017110607/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398:1~art51 "Captured 2025-10-17")) separately excludes punishment for exercising a right, including lawful reporting.
- [Legge 47/1948, art. 8](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-08;47~art8) ([Wayback](https://web.archive.org/web/20260305143132/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-08;47~art8 "Captured 2026-03-05")) requires the director or responsible person at a newspaper, periodical or press agency to publish qualifying statements or corrections free of charge. It covers published images and attributed acts, thoughts or statements considered damaging to dignity or untrue. The reply must contain no potentially criminal material. Publication deadlines and format rules apply.
- [Costituzione, art. 27](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:costituzione:1947-12-27~art27) ([Wayback](https://web.archive.org/web/20260607085642/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:costituzione:1947-12-27~art27 "Captured 2026-06-07")) provides that the accused is not considered guilty until a conviction is final.
- [Corte costituzionale, judgment 150/2021, §§ 4.2–4.3, 6.2 and operative part](https://www.cortecostituzionale.it/scheda-pronuncia/2021/150) ([Wayback](https://web.archive.org/web/20261118092234/https://www.cortecostituzionale.it/scheda-pronuncia/2021/150 "Captured 2026-11-18")), [published in the Gazzetta Ufficiale](https://www.gazzettaufficiale.it/eli/id/2021/07/14/T-210150/s1) ([Wayback](https://web.archive.org/web/20260518030559/https://www.gazzettaufficiale.it/eli/id/2021/07/14/T-210150/s1 "Captured 2026-05-18")), invalidated [article 13 of the Press Law in full, see update 4](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-08;47~art13) ([Wayback](https://web.archive.org/web/20260903165457/https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-08%3B47~art13 "Captured 2026-09-03")). Article 595(3) remains applicable. Imprisonment for defamation through the press or other publicity is reserved for exceptionally grave cases. A journalist invoking the right to report on a mistaken belief in truth must have been free of fault in checking sources.
- [Corte di cassazione, Sezioni Unite civili, 13200/2025, principle reproduced by the Perugia Court of Appeal, p. 6](https://ca-perugia.giustizia.it/cmsresources/cms/documents/NOTIZIARIO_CIVILE-LAVORO_GIUGNO_2025.pdf#page=6) ([Wayback](https://web.archive.org/web/20260221115420/https://ca-perugia.giustizia.it/cmsresources/cms/documents/NOTIZIARIO_CIVILE-LAVORO_GIUGNO_2025.pdf#page=6 "Captured 2026-02-21")) addresses reports based on judicial decisions. Falsely describing a suspect as formally accused can defeat the reporting defence unless the context unequivocally changes that meaning.

**Writing rules:**
- Check each factual allegation in its source before publication and keep the source. Builds on Teknika rules 1 and 4. Attribution alone does not establish that you checked it with due care.
- Match the source’s procedural term, such as *indagato*, *imputato* or *condannato in primo grado*. Builds on Teknika rules 1, 5 and 18. Identify any pending appeal and distinguish a first conviction from a final one.
- Give the person’s reply beside the statement it answers and send formal correction requests promptly to the editor. Builds on Teknika rule 1. This editorial placement does not replace the publication procedure in article 8.
- Use neutral wording even for proven facts. Builds on Teknika rules 6 and 7. The manner of expression can independently damage reputation.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in Italy before you publish.

**Checked:** 2026-12-14. Read the legislation on Normattiva and judgment 150/2021 on the Constitutional Court’s site. Checked the published principle of 13200/2025 in the Perugia Court of Appeal’s June 2025 bulletin. The full Cassation judgment was unavailable.

<!-- section: la -->

### Latina Plana (`la`)

**Where:** No single jurisdiction. The edition teaches Classical Latin. The law that applies depends on the publication and the jurisdictions involved.

**Law:**
- No jurisdiction has a defamation law specific to this written variety.

**Writing rules:**
- No extra rule. Teknika rules 1 to 7 cover factual writing in this edition. Apply the legal section for the jurisdiction that governs the publication.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the applicable jurisdiction before you publish.

**Checked:** 2026-12-14. Checked the edition's Classical Latin scope and the Holy See's description of official Latin usage in [Latina Lingua](https://www.vatican.va/content/benedict-xvi/en/motu_proprio/documents/hf_ben-xvi_motu-proprio_20121110_latina-lingua.html) ([Wayback](https://web.archive.org/web/20261212191637/https://www.vatican.va/content/benedict-xvi/en/motu_proprio/documents/hf_ben-xvi_motu-proprio_20121110_latina-lingua.html "Captured 2026-12-12")).

<!-- section: lv -->

### Skaidra latviešu valoda (`lv`)

**Where:** Latvia. The edition uses standard written Latvian as used in Latvia.

**Law:**
- [Civillikums (Civil Law), art. 2352¹](https://likumi.lv/ta/id/90220) ([Wayback](https://web.archive.org/web/20260711234347/https://likumi.lv/ta/id/90220 "Captured 2026-07-11")): Entitles a person to seek a court-ordered retraction of statements injuring honour and dignity unless the distributor proves they are true, requires retraction in the press or replacement of a document containing false statements, and provides for monetary compensation set by the court.
- [Krimināllikums (Criminal Law), art. 157](https://likumi.lv/ta/id/88966-kriminallikums) ([Wayback](https://web.archive.org/web/20261215074044/https://likumi.lv/ta/id/88966-kriminallikums "Captured 2026-12-15")): Criminalises intentional public dissemination of knowingly false, disgraceful fabrications about another person (*neslavas celšana*), with a higher penalty in mass media (arts. 156 and 158 were repealed from 2009-12-23).
- [Likums "Par presi un citiem masu informācijas līdzekļiem" (Press Law), arts. 7 and 21](https://likumi.lv/ta/id/64879-par-presi-un-citiem-masu-informacijas-lidzekliem) ([Wayback](https://web.archive.org/web/20260524200834/https://likumi.lv/ta/id/64879-par-presi-un-citiem-masu-informacijas-lidzekliem "Captured 2026-05-24")): Prohibits publishing materials that violate the presumption of innocence when covering court proceedings or injure natural or legal persons' honour and dignity (art. 7), and gives natural and legal persons a right to demand retraction of false statements or an apology (art. 21).
- [Augstākās tiesas Senāts (Supreme Court Senate), SKC-41/2005 (2005-01-26)](https://www.at.gov.lv/downloadlawfile/3565) ([Wayback](https://web.archive.org/web/20260516181341/https://at.gov.lv/downloadlawfile/3565 "Captured 2026-05-16")) and [Senate case-law index](https://at.gov.lv/lv/tiesu-prakse/judikaturas-nolemumu-arhivs/civillietu-departaments/klasifikators-pec-lietu-kategorijam/privatas-dzives-goda-cienas-un-reputacijas-aizskarums) ([Wayback](https://web.archive.org/web/20260611203230/https://www.at.gov.lv/lv/tiesu-prakse/judikaturas-nolemumu-arhivs/civillietu-departaments/klasifikators-pec-lietu-kategorijam/privatas-dzives-goda-cienas-un-reputacijas-aizskarums "Captured 2026-06-11")): Applies European Convention on Human Rights art. 10 alongside Constitution art. 100 and Civil Law art. 2352¹, distinguishes verifiable factual statements (*ziņas*) from opinions (*viedoklis*), shields good-faith reporting of public-interest facts reasonably believed true at publication, and confirms that art. 2352¹ also protects legal persons' reputations and covers grossly offensive opinions aimed solely at insulting.

**Writing rules:**
- Verify every factual statement about a natural or legal person before publishing, and keep proof that it was true or that you had full good-faith grounds to believe it true at publication. Builds on Teknika rules 1, 4. Adds: Under Civil Law art. 2352¹ and SKC-41/2005, the distributor bears the burden of proving factual statements true unless shielded by good-faith public-interest reporting.
- Keep verifiable facts clearly separate from opinions, and avoid grossly insulting wording aimed at offending a person or body. Builds on Teknika rules 2, 6, 7. Adds: SKC-41/2005 and the Senate's case law distinguish factual claims from opinions while holding grossly offensive opinions unlawful under art. 2352¹.
- Never publish statements that breach the presumption of innocence when reporting court proceedings, and do not publish pre-trial investigation material without official written permission. Builds on Teknika rules 1, 4, 6. Adds: Press Law art. 7 expressly forbids both breaches in media reporting.
- Retract false factual statements promptly in the same format and prominence if you cannot prove them true. Builds on Teknika rules 1, 5. Adds: Press Law art. 21 gives natural and legal persons a right to require retraction within seven days of review if the outlet lacks proof of truth.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Latvia before you publish.

**Checked:** 2026-12-14. Opened likumi.lv (Civillikums art. 2352¹, Krimināllikums art. 157 and Press Law arts. 7 and 21, all in force) and at.gov.lv (Supreme Court Senate judgment SKC-41/2005 DOCX and Senate case-law index). All sources opened.

<!-- section: lt -->

### Aiški lietuvių kalba (`lt`)

**Where:** Lithuania (standard written Lithuanian, as `README.lt.md` states).

**Law:**
- [Civil Code of the Republic of Lithuania (*Lietuvos Respublikos civilinis kodeksas*), art. 2.24](https://e-seimas.lrs.lt/rs/actualedition/TAIS.107687/TdLiDFwebm/) ([Wayback](https://web.archive.org/web/20261215131007/https://e-seimas.lrs.lt/rs/actualedition/TAIS.107687/TdLiDFwebm/ "Captured 2026-12-15")): Lets a person demand retraction and damages for false statements that harm honour or dignity, presumes such statements false until the publisher proves truth, gives a two-week right of free retraction in mass media (art. 2.24(2)), holds media liable when they refuse to name an anonymous source (art. 2.24(5)), exempts false statements about a public figure's state or public work only if the publisher proves good faith (art. 2.24(6)), and extends these rules to legal entities' business reputation (art. 2.24(8)).
- [Criminal Code of the Republic of Lithuania (*Lietuvos Respublikos baudžiamasis kodeksas*), art. 154](https://e-seimas.lrs.lt/rs/actualedition/TAIS.111555/KEfloHCTmH/) ([Wayback](https://web.archive.org/web/20261215131052/https://e-seimas.lrs.lt/rs/actualedition/TAIS.111555/KEfloHCTmH/ "Captured 2026-12-15")): Penalises spreading false information through a mass medium that can humiliate a person or undermine trust in them, or falsely accusing a person of an intentional crime (*šmeižimas*).
- [Supreme Court of Lithuania (*Lietuvos Aukščiausiasis Teismas*), civil case no. e3K-3-37-781/2024 (2024-03-14), paras. 31 to 33](https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=ee6d9aea-270d-4595-9879-31bf2d31de2f) ([Wayback](https://web.archive.org/web/20261215131148/https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=ee6d9aea-270d-4595-9879-31bf2d31de2f "Captured 2026-12-15")): Confirms that Civil Code art. 2.24 protects legal entities' business reputation and separates verifiable factual statements (*žinia*) from subjective opinions (*nuomonė*).
- [Supreme Court of Lithuania (*Lietuvos Aukščiausiasis Teismas*), civil case no. e3K-7-41-943/2023 (2023-04-20), paras. 108 to 109 and 131](https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=9b6c0ab4-5a80-4a27-8c15-6cccf21b3ab4) ([Wayback](https://web.archive.org/web/20261215131240/https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=9b6c0ab4-5a80-4a27-8c15-6cccf21b3ab4 "Captured 2026-12-15")): Applies Civil Code art. 2.24(6) together with European Court of Human Rights case law on European Convention on Human Rights art. 10, assessing good faith by how closely the published text matches primary sources and requiring criticism not to aim at humiliation.

**Writing rules:**
- Name the primary source of every factual claim about a named person or organisation, and keep the claim faithful to that source. Builds on Teknika rules 1, 4, 5. Adds: Civil Code art. 2.24(1) presumes damaging claims false until proved true, and Supreme Court case e3K-7-41-943/2023 tests good faith against primary sources.
- Separate verifiable facts from opinions, and never present an opinion or an unproved allegation of a crime as a fact. Builds on Teknika rules 4, 6. Adds: Civil Code art. 2.24 and Criminal Code art. 154 target false factual statements and false accusations of intentional crimes.
- Keep criticism of a public figure focused on their state or public work, with no humiliating wording. Builds on Teknika rules 6, 7. Adds: Civil Code art. 2.24(6) covers only state or public activity, and case e3K-7-41-943/2023 excludes criticism aimed at humiliating the person.
- Apply the same factual care to companies and other legal entities as to named individuals. Builds on Teknika rules 1, 5. Adds: Civil Code art. 2.24(8) extends retraction and damages claims to a legal entity's business reputation.
- Keep records of who supplied any anonymous claim, and publish a prompt retraction if a factual error is shown. Builds on Teknika rules 1, 4. Adds: Civil Code art. 2.24(2) creates a two-week right of retraction in media, and art. 2.24(5) makes media liable for anonymous false claims when they refuse to name the source.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Lithuania before you publish.

**Checked:** 2026-12-14. Opened Seimas consolidated Civil Code (valid 2026-12-09 to 2027-10-31), Seimas consolidated Criminal Code (valid 2026-07-03 to 2027-06-30), and both Supreme Court of Lithuania decisions on Liteko. Could not open the TAR Civil Code PDF on `e-tar.lt` (HTTP 403 Cloudflare challenge) or the consolidated Law on the Provision of Information to the Public (*Visuomenės informavimo įstatymas*) on `e-seimas.lrs.lt` (no consolidated text link exposed).

<!-- section: lb -->

### Kloert Lëtzebuergesch (`lb`)

**Where:** Luxembourg. The edition uses standard written Luxembourgish as used in Luxembourg.

**Law:**
- [Code pénal, arts. 443 to 444 and 446 to 449](https://data.legilux.public.lu/eli/etat/leg/code/penal/20251219/fr/html) ([Wayback](https://web.archive.org/web/20261214152802/https://data.legilux.public.lu/filestore/eli/etat/leg/code/penal/20251219/fr/html/eli-etat-leg-code-penal-20251219-fr-html.html "Captured 2026-12-14")): Criminalises malicious attribution of a specific fact harming the honour or standing of a person or constituted body (*calomnie* and *diffamation*, arts. 443 to 444, 446), public insult (*injure*, art. 448) and malicious disclosure of provable facts solely to harm (*divulgation méchante*, art. 449), restricts proof of private-life facts to a judgment or authentic instrument while suspending *calomnie* actions during pending criminal proceedings (art. 447), and provides media defences for due diligence with sufficient grounds and overriding public interest or clearly marked faithful third-party quotes (art. 443, consolidation effective 2025-12-19, also verified in [official XML](https://data.legilux.public.lu/filestore/eli/etat/leg/code/penal/20251219/fr/xml/eli-etat-leg-code-penal-20251219-fr-xml.xml) ([Wayback](https://web.archive.org/web/20261215131506/https://data.legilux.public.lu/filestore/eli/etat/leg/code/penal/20251219/fr/xml/eli-etat-leg-code-penal-20251219-fr-xml.xml "Captured 2026-12-15"))).
- [Loi du 8 juin 2004 sur la liberté d'expression dans les médias, arts. 11 to 13, 16, 21 and 36](https://data.legilux.public.lu/eli/etat/leg/loi/2004/06/08/n4/jo/fr/html) ([Wayback](https://web.archive.org/web/20261215131545/https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2004/06/08/n4/jo/fr/html/eli-etat-leg-loi-2004-06-08-n4-jo-fr-html.html "Captured 2026-12-15")): Requires spontaneous correction of inaccurate factual presentations (art. 11), protects the presumption of innocence against publicly presenting a person under investigation as guilty before final conviction (arts. 12 to 13), protects honour and reputation (art. 16), defines media liability (art. 21), and grants a free right of reply (*droit de réponse*, art. 36) to any named or implicitly designated person or body.

**Writing rules:**
- Check every specific factual allegation about a person or constituted body with documented diligence, and publish only when you have sufficient grounds for truth and an overriding public interest. Builds on Teknika rules 1, 4. Adds: Under Code pénal art. 443 and 449, even provable facts can be unlawful if disclosed solely to harm without public or private interest, and media defences require diligence and overriding public interest.
- When quoting a third party's damaging statement, mark it clearly as a quotation, name the speaker and include it only if the public has an overriding interest in knowing the quote. Builds on Teknika rules 1, 5, 6. Adds: Both Code pénal art. 443 and Media Law art. 13 set those three exact conditions for the faithful-quote defence.
- Never present a person who is under investigation or judicial inquiry as guilty before a final conviction. Builds on Teknika rules 4, 5, 6. Adds: Media Law art. 12 allows urgent court-ordered corrections and damages for any breach of the presumption of innocence.
- Do not include private-life allegations unless backed by a court judgment or authentic public instrument, and never use insulting labels. Builds on Teknika rules 1, 6, 7. Adds: Code pénal art. 447 bars ordinary proof for private-life facts, and art. 448 penalises public insult separately.
- Correct any inaccurate factual statement spontaneously as soon as you learn of the error. Builds on Teknika rules 1, 4. Adds: Media Law art. 11 imposes an affirmative duty to publish a spontaneous correction, alongside the statutory right of reply in art. 36.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Luxembourg before you publish.

**Checked:** 2026-12-14. Opened official Legilux HTML and XML consolidations of the Code pénal (effective 2025-12-19) and the official Journal officiel HTML of the Law of 2004-06-08 on data.legilux.public.lu. The interactive legilux.public.lu consolidated viewer for the 2004 Media Law returned a JavaScript-only shell, so post-2004 amendments to the 2004 Media Law were not opened directly.

<!-- section: mk -->

### Јасен македонски (`mk`)

**Where:** North Macedonia, for standard Macedonian in Cyrillic.

**Law:**
- [Law on Civil Liability for Insult and Defamation, Official Gazette No. 251/2022, arts. 6–10, 12–13 and 26](https://slvesnik.com.mk/Issues/f42e17c5726e4545859991e55606982e.pdf#page=4) ([Wayback](https://web.archive.org/web/20260422014041/https://slvesnik.com.mk/Issues/f42e17c5726e4545859991e55606982e.pdf#page=4 "Captured 2026-04-22")): It replaced the 2012 law and sets civil liability and defences for insult and defamation, plus remedies including a reply, denial or correction.

**Writing rules:**
- Record the proof or reasonable grounds for a factual statement that could harm a person or body. Builds on Teknika rules 1, 4. Adds: Keep enough evidence to show what you had reason to believe before publication.
- Record the public interest before publishing an accusation of crime, and identify the authority and stage of the case. Builds on Teknika rules 1, 4, 5. Adds: Under art. 9(5), the defence also requires truth or reasonable grounds for belief.
- Use neutral language about conduct and check that headlines preserve the evidence and qualifiers. Builds on Teknika rules 5, 6, 7. Adds: Editorial changes can affect who is responsible for a defamatory statement.
- Record when you receive a reply, denial or correction request and route it promptly. Builds on Teknika rules 1, 5. Adds: Arts. 12–13 set separate procedures for withdrawal, apology and reply.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in North Macedonia before you publish.

**Checked:** 2026-12-14. Opened the 2022 Official Gazette text and checked the Ministry of Justice entry.

<!-- section: mt -->

### Malti Ċar (`mt`)

**Where:** Malta (standard written Maltese in Malta, as `README.mt.md` states).

**Law:**
- [Media and Defamation Act, Chapter 579 (Act XI of 2018, as amended by Legal Notice 175 of 2025), arts. 3 to 7, 11, 15 and 16](https://legislation.mt/eli/cap/579/eng/pdf) ([Wayback](https://web.archive.org/web/20260610005507/https://legislation.mt/eli/cap/579/eng/pdf "Captured 2026-06-10")): Sets civil defamation rules requiring serious reputational harm or serious financial loss for a for-profit body (art. 3(4)), provides defences of substantial truth (art. 4(1)), honest opinion stating its factual basis (art. 4(2) to (4)) within public-figure or public-interest limits (art. 4(5)), and publication on a matter of public interest including impartial dispute reporting (art. 5), weighs pre-publication due diligence and prompt corrections in damages (art. 11), grants a free statutory right of reply for factual misrepresentation within one month (art. 15), and creates liability for knowing or negligent false trade libel damaging a business or property (art. 16).

**Writing rules:**
- Check that every damaging factual imputation is substantially true, and remove any unproved extra claim that could still cause serious reputational harm. Builds on Teknika rules 1, 4, 5. Adds: Media and Defamation Act art. 4(1) protects substantial truth, but unproved imputations defeat the defence if they still cause serious harm.
- Separate opinion clearly from fact, and state the existing or privileged facts on which any reported opinion rests. Builds on Teknika rules 1, 6, 7. Adds: Art. 4(2) to (4) requires an honest opinion to indicate its factual basis and be one an honest person could hold.
- Leave out private-life details that have no real bearing on a person's public duties, office, profession or trade, unless a matter of general public interest requires them. Builds on Teknika rules 3, 7. Adds: Art. 4(5) bars enquiry into the truth of private-life matters unrelated to public functions or general public interest.
- When reporting a public-interest dispute, give an accurate and impartial account of all sides, and verify claims carefully before publishing. Builds on Teknika rules 1, 4, 6. Adds: Art. 5 protects reasonable public-interest publication and impartial dispute reporting, and art. 11 weighs due diligence before publication.
- Check statements about a business or property with due diligence, and publish a prompt factual reply or correction if facts were misrepresented. Builds on Teknika rules 1, 2, 5. Adds: Art. 16 creates liability for false statements damaging a business when due diligence would have shown falsity, and art. 15 gives a statutory right of reply for factual errors.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Malta before you publish.

**Checked:** 2026-12-14. Opened the official consolidated PDF of the Media and Defamation Act (Cap. 579, amended by L.N. 175 of 2025) on `legislation.mt`.

<!-- section: cnr -->

### Jasan crnogorski (`cnr`)

**Where:** Montenegro (standard Montenegrin as written in Montenegro, as `README.cnr.md` states).

**Law:**
- [Media Law (*Zakon o medijima*, *Službeni list Crne Gore* 54/2024), arts. 4, 38, 45 to 48, 52 and 61 to 65](https://wapi.gov.me/download-preview/cc005aca-4b08-4d6a-b0b5-8d127d2382bc?version=1.0) ([Wayback](https://web.archive.org/web/20250424063056/https://wapi.gov.me/download-preview/cc005aca-4b08-4d6a-b0b5-8d127d2382bc?version=1.0 "Captured 2025-04-24")) ([Official Gazette record 54/2024](https://www.sluzbenilist.me/propisi/370152) ([Wayback](https://web.archive.org/web/20261215131628/https://www.sluzbenilist.me/propisi/370152 "Captured 2026-12-15"))): Requires journalists to verify the origin, truth and completeness of information with due journalistic care before publication (art. 38), sets civil liability and exemptions for faithful official reports, public-interest quotes or interviews without manifest insult or defamation, and reasonable belief in public interest (arts. 45 to 46), bars identifying anyone as an offender or guilty before a final judgment (art. 47), requires objective court reporting and publication of final acquittals on request (art. 48), limits honour-harming content to true public-interest reporting (art. 52), grants a free right of reply and correction within 30 days (arts. 61 to 65), and requires interpretation in line with the European Convention on Human Rights (art. 4).
- [Law on Obligations (*Zakon o obligacionim odnosima*), arts. 205 to 207 and 210a](https://wapi.gov.me/download-preview/aa9064ee-4c85-4ded-ab20-6b51d78c9514?version=1.0) ([Wayback](https://web.archive.org/web/20261215131706/https://wapi.gov.me/download-preview/aa9064ee-4c85-4ded-ab20-6b51d78c9514?version=1.0 "Captured 2026-12-15")): Imposes liability for material damage caused by injuring honour or knowingly or negligently spreading false statements, exempting an unaware speaker acting in a serious interest (art. 205), and protects honour and reputation as personality rights giving rise to equitable compensation for non-material harm (arts. 206 to 207 and 210a).

**Writing rules:**
- Check the origin, truth and completeness of every factual claim before publishing, and name the source. Builds on Teknika rules 1, 4, 5. Adds: Media Law art. 38 makes pre-publication verification a statutory duty, and art. 46 ties exemption from damages to due journalistic care and reasonable grounds.
- Never call a suspect or accused person a perpetrator or guilty before a final court decision. Builds on Teknika rules 4, 6, 7. Adds: Media Law art. 47 bars designating anyone as the perpetrator of an offence or declaring them guilty before a final judgment.
- Report court proceedings objectively and accurately, and publish a final acquittal or dropped charge when requested or known. Builds on Teknika rules 1, 5, 6. Adds: Media Law art. 48 requires objective court reporting and gives an acquitted person 30 days to request publication of the outcome.
- When quoting another medium or an interviewee on a public-interest matter, keep attribution clear and remove manifest insults or clear defamation. Builds on Teknika rules 1, 6, 7. Adds: Media Law art. 46(1)(2) withholds the quotation exemption where parts of a quote or interview contain manifest insults or defamation.
- Keep reputation-harming reports accurate and tied to a genuine public interest, and publish required replies or corrections promptly without added commentary. Builds on Teknika rules 1, 4, 5. Adds: Media Law art. 52 limits honour-harming content to accurate public-interest reporting, and arts. 61 to 65 grant a free right of reply and correction.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Montenegro before you publish.

**Checked:** 2026-12-14. Opened the Ministry of Culture and Media PDF of the 2024 Media Law on `wapi.gov.me`, its Official Gazette record on `sluzbenilist.me`, and the government preview PDF of the Law on Obligations on `wapi.gov.me`. Could not open the `data.gov.me` mirror of the Media Law (SSL EOF error) or the direct Official Gazette PDFs for the 2024 and 2026 Law on Obligations amendments.

<!-- section: se -->

### Čielga davvisámegiella (`se`)

**Where:** Norway, Sweden and Finland (the shared written Northern Sámi standard used in all three countries, as `README.se.md` states).

**Law:**
- **Norway:** See also the [Bokmål section](#klarspråk-på-bokmål-nb).
  - [Tort Liability Act (*Lov om skadeserstatning*, LOV-1969-06-13-26), § 3-6 a](https://lovdata.no/dokument/NL/lov/1969-06-13-26/KAPITTEL_3#%C2%A73-6a) ([Wayback](https://web.archive.org/web/20261203135745/https://lovdata.no/dokument/NL/lov/1969-06-13-26/KAPITTEL_3#%C2%A73-6a "Captured 2026-12-03")): Sets civil liability for negligently making a statement liable to harm another person's honour or reputation, and exempts a statement justified on a freedom-of-expression balance weighing adequate factual basis, degree of harm, opportunity to respond, public interest or other good reason, and diligent good faith.
  - [Supreme Court of Norway (*Høyesteretts ankeutvalg*), HR-2025-1005-U (2025-05-30), paras. 21 and 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=4) ([Wayback](https://web.archive.org/web/20261215131734/https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=4 "Captured 2026-12-15")): Confirms that the balance under § 3-6 a follows Supreme Court precedent and European Convention on Human Rights arts. 8 and 10, weighing factual basis, severity, identification of named people and opportunity to respond (the dissent quotes § 3-6 a(2) in para. 37).
- **Sweden:**
  - See the [Swedish section](#klar-svenska-sv) for defamation, insult and the rules for press, broadcast and database publication.
- **Finland:**
  - [Criminal Code of Finland (*Rikoslaki*, 39/1889), ch. 24 §§ 8 to 10 (Finlex official English translation)](https://www.finlex.fi/api/media/statute-foreign-language-translation/893995/mainPdf/main.pdf?timestamp=2025-12-04T06%3A17%3A49.000Z#page=151) ([Wayback](https://web.archive.org/web/20261020164857/https://www.finlex.fi/api/media/statute-foreign-language-translation/893995/mainPdf/main.pdf?timestamp=2025-12-04T06%3A17%3A49.000Z#page=151 "Captured 2026-10-20")): Penalises spreading private-life information causing damage or contempt (§ 8), defamation by false information, false insinuation or other disparagement (§ 9), and aggravated defamation (§ 10), while exempting criticism of political, business, public, scientific or artistic activity and public-interest reporting that do not clearly exceed acceptable bounds (§§ 8 to 9).
  - For reply and correction rights under Act 460/2003, §§ 8 to 11, see the [Finnish section](#selkeä-suomi-fi).

**Writing rules:**
- Back every reputation-damaging claim with an adequate factual basis before publishing, and name the source. Builds on Teknika rules 1, 4, 5. Adds: Norway's § 3-6 a requires an adequate factual basis and diligent good faith, Sweden's ch. 5 § 1 requires proof of truth or reasonable grounds, and Finland's ch. 24 § 9 penalises false information or insinuations.
- Publish a damaging fact about a named person only when public interest, a duty to speak or another defensible reason justifies naming them. Builds on Teknika rules 1, 3. Adds: Even true statements can breach Swedish *förtal* (ch. 5 § 1) if disclosure is not defensible, Norwegian § 3-6 a weighs public interest in naming individuals, and Finnish ch. 24 § 8 restricts private-life disclosures.
- Give the affected person a fair chance to respond, and report their reply when the source provides one. Builds on Teknika rules 1, 6. Adds: Norwegian § 3-6 a explicitly lists opportunity to respond (*adgang til imøtegåelse*) in its balancing test.
- Never point out a person as criminal or blameworthy without verified grounds and neutral wording. Builds on Teknika rules 4, 6, 7. Adds: Swedish ch. 5 § 1 targets pointing someone out as criminal or blameworthy, and ch. 5 § 3 penalises direct insults.
- Keep criticism of public, political or business activity within factual, measured bounds and avoid personal abuse. Builds on Teknika rules 6, 7. Adds: Finnish ch. 24 § 9 exempts criticism of public activity only when it does not clearly exceed acceptable bounds.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Norway, Sweden or Finland before you publish.

**Checked:** 2026-12-14. Opened Norway's *Skadeserstatningsloven* § 3-6 a on `lovdata.no`, Supreme Court decision HR-2025-1005-U on `domstol.no`, Sweden's *Brottsbalk* ch. 5 §§ 1 to 3 on `riksdagen.se`, and Finland's *Rikoslaki* ch. 24 §§ 8 to 10 (pp. 151 to 152) on `finlex.fi`. Also checked §§ 8 to 11 of Act 460/2003 on Finlex.

<!-- section: nb -->

### Klarspråk på bokmål (`nb`)

**Where:** Norway. The edition uses Norwegian Bokmål, one of Norway's two official written standards.

**Law:**
- [Lov om skadeserstatning (skadeserstatningsloven), § 3-6 a](https://lovdata.no/lov/1969-06-13-26/%C2%A73-6a) ([Wayback](https://web.archive.org/web/20261203135745/https://lovdata.no/dokument/NL/lov/1969-06-13-26/KAPITTEL_3#%C2%A73-6a "Captured 2026-12-03")): Sets civil liability for negligently making a statement capable of harming a person's sense of honour or reputation, while paragraph 2 removes liability when the statement is justified under a freedom-of-expression balance weighing factual basis, seriousness of harm, protection of the affected party such as an opportunity to respond, public interest or other good reasons, and due care and good faith.
- [Høyesterett (Supreme Court Appeals Selection Committee), HR-2025-1005-U, para. 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6) ([Wayback](https://web.archive.org/web/20261215131734/https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6 "Captured 2026-12-15")): Quotes the statutory factors of skadeserstatningsloven § 3-6 a in the dissent and explains that Norwegian courts balance freedom of expression against reputation and honour in light of European Convention on Human Rights articles 8 and 10, citing Rt-2014-152 and Rt-2015-746.

**Writing rules:**
- Back every claim that could harm a person's reputation with a verifiable, named source that gives a solid factual basis. Builds on Teknika rules 1, 4. Adds: Norwegian civil law weighs whether the statement rests on a sufficient factual basis before finding it justified.
- Keep accusations framed as allegations or suspicion, with the source's full reservations, rather than stating them without qualification. Builds on Teknika rules 4, 5, 6. Adds: Unqualified accusations of serious wrongdoing increase the degree of harm weighed under § 3-6 a.
- Report the affected person's response or denial alongside the accusation whenever the source includes one, and note if they had an opportunity to respond. Builds on Teknika rules 1, 5. Adds: Protection of the affected party through an opportunity to respond (*imøtegåelse*) is an explicit statutory factor.
- Remove judging words and unattributed motives, and state why the matter concerns the public only when the source supports it. Builds on Teknika rules 3, 6, 7. Adds: Good faith, due care and public interest are weighed together against the harm to reputation.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Norway before you publish.

**Checked:** 2026-12-14. Opened Lovdata (skadeserstatningsloven § 3-6 a, in force) and the Supreme Court PDF of HR-2025-1005-U. Could not open regjeringen.no (NOU 2019: 10 returned HTTP 403), so that report is omitted above.

<!-- section: nn -->

### Klarspråk på nynorsk (`nn`)

**Where:** Norway. The edition uses Norwegian Nynorsk, Norway's other official written standard, so the same Norwegian law applies as for `nb`.

**Law:**
- [Lov om skadeserstatning (skadeserstatningsloven), § 3-6 a](https://lovdata.no/lov/1969-06-13-26/%C2%A73-6a) ([Wayback](https://web.archive.org/web/20261203135745/https://lovdata.no/dokument/NL/lov/1969-06-13-26/KAPITTEL_3#%C2%A73-6a "Captured 2026-12-03")): Sets civil liability for negligently making a statement capable of harming a person's sense of honour or reputation, while paragraph 2 removes liability when the statement is justified under a freedom-of-expression balance weighing factual basis, seriousness of harm, protection of the affected party such as an opportunity to respond, public interest or other good reasons, and due care and good faith.
- [Høyesterett (Supreme Court Appeals Selection Committee), HR-2025-1005-U, para. 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6) ([Wayback](https://web.archive.org/web/20261215131734/https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6 "Captured 2026-12-15")): Quotes the statutory factors of skadeserstatningsloven § 3-6 a in the dissent and explains that Norwegian courts balance freedom of expression against reputation and honour in light of European Convention on Human Rights articles 8 and 10, citing Rt-2014-152 and Rt-2015-746.

**Writing rules:**
- Back every claim that could harm a person's reputation with a verifiable, named source that gives a solid factual basis. Builds on Teknika rules 1, 4. Adds: Norwegian civil law weighs whether the statement rests on a sufficient factual basis before finding it justified.
- Keep accusations framed as allegations or suspicion, with the source's full reservations, rather than stating them without qualification. Builds on Teknika rules 4, 5, 6. Adds: Unqualified accusations of serious wrongdoing increase the degree of harm weighed under § 3-6 a.
- Report the affected person's response or denial alongside the accusation whenever the source includes one, and note if they had an opportunity to respond. Builds on Teknika rules 1, 5. Adds: Protection of the affected party through an opportunity to respond (*imøtegåelse*) is an explicit statutory factor.
- Remove judging words and unattributed motives, and state why the matter concerns the public only when the source supports it. Builds on Teknika rules 3, 6, 7. Adds: Good faith, due care and public interest are weighed together against the harm to reputation.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Norway before you publish.

**Checked:** 2026-12-14. Opened Lovdata (skadeserstatningsloven § 3-6 a, in force) and the Supreme Court PDF of HR-2025-1005-U. Could not open regjeringen.no (NOU 2019: 10 returned HTTP 403), so that report is omitted above.

<!-- section: pl -->

### Prosta polszczyzna (`pl`)

**Where:** Poland, for standard Polish as written in Poland.

**Law:**
- [Criminal Code, Dz.U. 2026 poz. 1342, arts. 212–216](https://api.sejm.gov.pl/eli/acts/DU/2026/1342/text.pdf#page=50) ([Wayback](https://web.archive.org/web/20261206223820/https://api.sejm.gov.pl/eli/acts/DU/2026/1342/text.pdf#page=50 "Captured 2026-12-06")): It covers accusations that damage public standing or professional trust, sets different truth rules for public and private accusations, and penalises insult.
- [Civil Code, Dz.U. 2026 poz. 795, arts. 23–24 and 448](https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf) ([Wayback](https://web.archive.org/web/20261204151317/https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf "Captured 2026-12-04")): It protects personal rights including honour and provides remedies for unlawful interference.
- [Press Law, Dz.U. 2018 poz. 1914, arts. 12–13 and 31a–33](https://eli.gov.pl/api/acts/DU/2018/1914/text.html) ([Wayback](https://web.archive.org/web/20261215132001/https://eli.gov.pl/api/acts/DU/2018/1914/text.html "Captured 2026-12-15")): It requires diligence, limits certain reporting on pending proceedings and provides for factual corrections.
- Article 13(2) generally bars the press from publishing images or other personal data without consent. It covers people facing preliminary or court proceedings, witnesses, victims and other injured parties. Other laws may apply. For people facing those proceedings, article 13(3) lets the competent prosecutor or court authorise disclosure on important public interest grounds. Under article 13(4), the decision can be challenged. A decision issued during preliminary proceedings must become final before it can be enforced.

**Writing rules:**
- Keep proof of a harmful assertion and record why making it public serves a socially justified interest or concerns the conduct of a public office holder. Builds on Teknika rules 1, 4. Adds: Art. 213 sets an additional condition for public allegations.
- Check the grounds for publishing an accusation about private or family life. Builds on Teknika rules 1, 5. Adds: Art. 213 allows proof of truth only to prevent danger to life or health, or the demoralisation of a minor.
- State the procedural stage without predicting the court's outcome. Builds on Teknika rules 4, 5, 6. Adds: The Press Law restricts opinions on the outcome before the first-instance judgment under article 13(1).
- Withhold identifying details and images unless you verify consent or other applicable authority. Check the scope and enforceability of any permission. Article 13(3) does not extend to witnesses or victims in those roles. Builds on Teknika rules 1 and 14.
- Use measured language even if you can prove the underlying fact. Builds on Teknika rules 6, 7. Adds: Art. 214 preserves liability for the insulting form of a true allegation.
- Preserve the original wording and route a factual correction request to the editor on receipt. Builds on Teknika rules 1, 5. Adds: Arts. 31a–33 specify publication deadlines and limits on editing the submitted text.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Poland before you publish.

**Checked:** 2026-12-14. Opened the 2026 Criminal and Civil Code consolidations on the Sejm API and the Press Law consolidation on the official ELI portal. Rechecked article 13 on ELI on 2026-12-15.

<!-- section: pt -->

### Português Claro (`pt`)

**Where:** Portugal. The README gives the variety as European Portuguese. Other countries where Portuguese is written have their own laws, which this section does not cover.

**Law:**
- [Código Penal, arts. 31, 180–183 and 187](https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1995-34437675) ([Wayback](https://web.archive.org/web/20261126121928/https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1995-34437675 "Captured 2026-11-26")) covers making or repeating to a third party a factual allegation or judgment harmful to another’s honour or reputation, even as a suspicion (art. 180). For a factual allegation, article 180(2) requires a legitimate interest and either proof of truth or serious grounds for a good-faith belief in truth. Good faith fails if the writer neglected the checks the circumstances required. Article 180(3) excludes intimate private and family facts from this defence while preserving article 31(2)(b)–(d) on exercising a right, fulfilling a duty and consent.
- [Articles 181–183, also consolidated by the Lisbon prosecutor’s office](https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?artigo_id=109A0180&nid=109&tabela=leis&pagina=1&ficha=1&so_miolo=&nversao=) ([Wayback](https://web.archive.org/web/20251211123701/https://pgdlisboa.pt/leis/lei_mostra_articulado.php?artigo_id=109A0180&nid=109&tabela=leis&pagina=1&ficha=1&so_miolo=&nversao= "Captured 2025-12-11")) cover direct insult, apply article 180(2)–(4) to direct factual imputations and extend the rules to writing, gestures, images and other forms of expression. Article 183 increases penalties for methods or circumstances facilitating dissemination or for knowing falsehood, and sets a separate penalty for offences through mass media. Article 187 separately covers false factual claims made or spread without good-faith grounds that can harm the standing of specified organisations, including legal persons and bodies exercising public authority.
- [Constituição da República Portuguesa, arts. 26, 32(2) and 37(4)](https://www.parlamento.pt/Legislacao/Paginas/ConstituicaoRepublicaPortuguesa.aspx) ([Wayback](https://web.archive.org/web/20261213041830/https://www.parlamento.pt/Legislacao/paginas/constituicaorepublicaportuguesa.aspx "Captured 2026-12-13")) protects reputation and privacy, presumes the accused innocent until a conviction is final and guarantees rights of reply and correction.
- [Lei de Imprensa, Lei 2/99, arts. 24–26](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1999-34439075) ([Wayback](https://web.archive.org/web/20250917212754/https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1999-34439075 "Captured 2025-09-17")) distinguishes replies to potentially damaging references in periodicals from corrections of inaccurate facts. Both can concern text or images. Requests normally must be made within 30 days of publication for dailies and weeklies or 60 days for less frequent publications. Article 26 sets separate deadlines for publishing them.
- [Supremo Tribunal de Justiça, 17 September 2009, 832/06.6TVLSB.S1](https://www.dgsi.pt/jstj.nsf/954f0ce6ad9dd8b980256b5f003fa814/a2a6364e8eff37418025764700506658) ([Wayback](https://web.archive.org/web/20240916004310/https://www.dgsi.pt/jstj.nsf/954f0ce6ad9dd8b980256b5f003fa814/a2a6364e8eff37418025764700506658 "Captured 2024-09-16")), summary II–IV, weighs press freedom against reputation in a civil claim. It stresses checking facts and hearing parties with relevant interests. Public interest can justify reporting facts that are true or seriously believed to be true.

**Writing rules:**
- Record the legitimate interest in publishing and the checks that support each damaging factual claim. Builds on Teknika rules 1 and 4. Check the original source even when repeating someone else’s allegation.
- Attribute a source’s suspicion and preserve its qualifications. Never use a question to insinuate an unverified fact. Builds on Teknika rules 4 and 5. A suspicion can fall within article 180.
- Seek the person’s or body’s account and report it alongside the allegation. Log formal reply and correction requests and send them to the editor promptly. Builds on Teknika rule 1. This editorial practice helps the editor handle the separate press-law deadlines.
- Omit intimate private and family details unless a lawyer has reviewed the grounds for publication. Builds on Teknika rule 1. The specific defence in article 180(2) does not cover them.
- Until a conviction is final, state the precise stage of the case, such as *arguido*, *acusado* or *condenado em primeira instância*. Builds on Teknika rules 1, 5 and 18. Preserve any pending appeal.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in Portugal before you publish.

**Checked:** 2026-12-14. Read the Diário da República consolidations of the Penal Code (last amendment shown 19 August 2026) and Press Law, the Lisbon prosecutor’s consolidation, the Constitution on Parliament’s site and the judgment on DGSI.

<!-- section: oc-provenc-grclass -->

### Provençau Clar (`oc-provenc-grclass`)

**Where:** Provence, France, for Provençal Occitan in classical spelling.

**Law:** Follow the [French legal sources and safeguards](#français-simple-fr) for publication governed by French law. They cover defamation, privacy, the presumption of innocence and reply deadlines.

**Writing rules:**
- Preserve who said what, the stage of proceedings and all qualifiers when translating a report. Builds on Teknika rules 1, 4 and 5. Check that the translated headline makes no stronger allegation than the source.
- Document the public interest and the basis for each claim. Use measured wording and avoid personal attacks. Builds on Teknika rules 1, 3, 6 and 7. Check the full good-faith test in the French section.
- Include the response and promptly forward formal reply requests to the editor. Builds on Teknika rules 1 and 5. Check the [French section](#français-simple-fr) for separate print and online deadlines.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Read the statutes and decisions on Légifrance.

<!-- section: oc-provenc-grmistr -->

### Prouvençau Clar (`oc-provenc-grmistr`)

**Where:** Provence, France, for Rhône Provençal Occitan in Mistralian spelling.

**Law:** Follow the [French legal sources and safeguards](#français-simple-fr) for publication governed by French law. They cover defamation, privacy, the presumption of innocence and reply deadlines.

**Writing rules:**
- Preserve who said what, the stage of proceedings and all qualifiers when translating a report. Builds on Teknika rules 1, 4 and 5. Check that the translated headline makes no stronger allegation than the source.
- Document the public interest and the basis for each claim. Use measured wording and avoid personal attacks. Builds on Teknika rules 1, 3, 6 and 7. Check the full good-faith test in the French section.
- Include the response and promptly forward formal reply requests to the editor. Builds on Teknika rules 1 and 5. Check the [French section](#français-simple-fr) for separate print and online deadlines.

**Limits:** The writing rules are editorial safeguards. They can support a legal defence but cannot establish it on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Read the statutes and decisions on Légifrance.

<!-- section: ro -->

### Română Clară (`ro`)

**Where:** Romania. The edition uses standard written Romanian as used in Romania.

**Law:**
- [Law No. 287/2009 (Codul civil, republished), arts. 70, 72, 75, 253 and 257](https://legislatie.just.ro/Public/DetaliiDocument/109884) ([Wayback](https://web.archive.org/web/20260630112219/https://legislatie.just.ro/Public/DetaliiDocument/109884 "Captured 2026-06-30")): Protects freedom of expression (art. 70) and prohibits interference with dignity, honour and reputation without consent or outside legal limits (art. 72), permits interferences allowed by law or human rights treaties to which Romania is a party and good-faith exercise of constitutional rights in compliance with those treaties (art. 75), and sets civil remedies for natural persons (art. 253) and by analogy for legal persons (art. 257).
- [European Court of Human Rights (Grand Chamber), Cumpănă and Mazăre v. Romania, no. 33348/96, §§ 100 to 103 and 120 to 122](https://hudoc.echr.coe.int/app/conversion/pdf/?TID=yfdfgcrpmw&filename=001-67816.pdf&id=001-67816&library=ECHR#page=26) ([Wayback](https://web.archive.org/web/20261215132040/https://hudoc.echr.coe.int/app/conversion/pdf/?TID=yfdfgcrpmw&filename=001-67816.pdf&id=001-67816&library=ECHR#page=26 "Captured 2026-12-15")): Requires a sufficient factual basis for direct accusations against named individuals (§§ 100 to 101), links article 10 protection to acting in good faith to provide accurate and reliable information (§ 102), explains that the criminal sanctions were disproportionate (§§ 120 to 121), and finds a violation of article 10 in § 122.

**Writing rules:**
- Back every direct accusation against a named person or legal body with a verifiable, sufficient factual basis before publishing. Builds on Teknika rules 1, 4. Adds: Romania's Civil Code art. 75 has no stand-alone truth defence, and good-faith protection under international human rights standards requires a sufficient factual basis.
- Never frame an unproven accusation of dishonesty or crime as an established fact or as a leading "either/or" alternative. Builds on Teknika rules 4, 5, 6. Adds: In Cumpănă and Mazăre §§ 100 to 101, even an alternative phrasing counted as a direct factual accusation requiring factual support.
- Use neutral, factual wording without judging words or unstated motives, and apply the same care to companies and institutions as to individuals. Builds on Teknika rules 3, 6, 7. Adds: Civil Code art. 257 extends non-property reputation protection and civil remedies by analogy to legal persons.
- Keep your text within good-faith reporting on matters of public interest, and avoid unverified claims about private life. Builds on Teknika rules 1, 5. Adds: Civil Code art. 75(2) protects the exercise of freedom of expression only when carried out in good faith and within constitutional and treaty limits.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Romania before you publish.

**Checked:** 2026-12-14. Opened legislatie.just.ro (republished Civil Code, Law No. 287/2009, arts. 70, 72, 75, 253 and 257) and the official HUDOC PDF of Cumpănă and Mazăre v. Romania (confirming the article 10 violation finding is in § 122). No national ÎCCJ or CCR decision portal was opened in this check, so current domestic civil case law applying Civil Code art. 75 should be checked with a lawyer.

<!-- section: rm -->

### Rumantsch Simpel (`rm`)

**Where:** Switzerland, and the canton of Graubünden where Romansh is an official language (Rumantsch Grischun, the written standard used in Swiss federal texts, as `README.rm.md` states). Criminal defamation, civil protection of personality and the statutory right of reply are governed by Swiss federal law, while Graubünden cantonal law governs official languages rather than defamation.

**Law:**
- [Swiss Criminal Code (*Schweizerisches Strafgesetzbuch* / *Code pénal suisse*, SR 311.0, 2026-01-01 German consolidation), arts. 173 to 177](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20260101/de/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20260101-de-pdf-a.pdf#page=84) ([Wayback](https://web.archive.org/web/20261215132113/https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20260101/de/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20260101-de-pdf-a.pdf#page=84 "Captured 2026-12-15")) (informational English translation as of 2024-07-01: [SR 311.0 EN](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20240701/en/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20240701-en-pdf-a-1.pdf#page=84) ([Wayback](https://web.archive.org/web/20240721080719/https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20240701/en/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20240701-en-pdf-a-1.pdf#page=84 "Captured 2024-07-21"))): Penalises making or spreading a reputation-damaging accusation or suspicion (art. 173), exempts an accused who proves truth or substantial grounds for honest belief (art. 173(2)) unless the statement lacks public interest or justified cause and is made mainly to speak ill, especially about private or family life (art. 173(3)), penalises knowing falsehood more severely as wilful defamation (art. 174), and penalises insult (art. 177).
- [Swiss Civil Code (*Schweizerisches Zivilgesetzbuch* / *Code civil suisse*, SR 210, 2026-01-01 English consolidation), arts. 28, 28a and 28g to 28l](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/24/233_245_233/20260101/en/pdf-a/fedlex-data-admin-ch-eli-cc-24-233_245_233-20260101-en-pdf-a.pdf#page=7) ([Wayback](https://web.archive.org/web/20261215132136/https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/24/233_245_233/20260101/en/pdf-a/fedlex-data-admin-ch-eli-cc-24-233_245_233-20260101-en-pdf-a.pdf#page=7 "Captured 2026-12-15")): Protects personality rights against unlawful infringement unless justified by consent, overriding private or public interest or law (art. 28), allows injunctions, declarations, published rectifications and damages (art. 28a), and gives any person directly affected by factual reporting in periodic media a free statutory right of reply reaching the same audience (arts. 28g to 28l).

**Writing rules:**
- Verify every accusation or suspicion before publishing or repeating it, and keep the evidence you relied on at that time. Builds on Teknika rules 1, 4, 5. Adds: Swiss Criminal Code art. 173 covers both making and repeating accusations or suspicions, and requires proof of truth or substantial grounds for honest belief.
- Never publish or repeat a reputation-damaging claim you know is false. Builds on Teknika rules 1, 4. Adds: Criminal Code art. 174 imposes custodial penalties for wilful defamation (*Verleumdung* / *calomnie*).
- Leave out private or family details unless an overriding public interest or other justified cause requires them. Builds on Teknika rules 3, 7. Adds: Criminal Code art. 173(3) bars truth and good-faith proof for statements targeting private or family life mainly to speak ill, and Civil Code art. 28 requires consent or an overriding interest.
- Use neutral, non-insulting wording and avoid personal attacks. Builds on Teknika rules 6, 7. Adds: Criminal Code art. 177 penalises honour-attacking insults in words or writing.
- Keep factual reports accurate and ready for a prompt right of reply if a person's personality rights are directly affected. Builds on Teknika rules 1, 5. Adds: Civil Code arts. 28g to 28l grant a free right of reply in periodic media, allowing the publisher to add only whether it stands by its report or to name its sources.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Switzerland before you publish.

**Checked:** 2026-12-14. Opened Fedlex PDFs for Swiss Criminal Code SR 311.0 (2026-01-01 German and 2024-07-01 English) and Swiss Civil Code SR 210 (2026-01-01 English). Could not open Federal Supreme Court decisions BGE 124 IV 149 and 6B_68/2026 on `search.bger.ch` (Incapsula anti-bot block) or Canton of Graubünden statutes on `gr-lex.gr.ch` (JavaScript shell without text).

<!-- section: sco -->

### Plain Scots (`sco`)

**Where:** Scotland, United Kingdom (written Modern Scots drawing on Central Scots, as `README.sco.md` states). Scots law applies.

**Law:**
- [Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10), Part 1 (ss. 1 to 2 and 5 to 8), Part 2 (ss. 21 to 24) and Part 3 (ss. 28 and 30)](https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf) ([Wayback](https://web.archive.org/web/20250405201353/https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf "Captured 2025-04-05")): Sets the Scots law of defamation, requiring publication to a third party and actual or likely serious reputational harm, or serious financial loss for a for-profit body (s. 1), barring public authorities from suing while preserving personal claims by individuals (s. 2), providing defences of truth or substantial truth (s. 5), publication on a matter of public interest including impartial dispute reporting (s. 6), and honest opinion indicating its evidential basis (s. 7), creating statutory malicious publication liability for false factual statements aimed at causing financial loss (Part 2, ss. 21 to 24), and letting courts order publication of a judgment summary or removal of a statement (ss. 28 and 30).
- [The Defamation and Malicious Publication (Scotland) Act 2021 (Commencement and Transitional Provision) Regulations 2022 (SSI 2022/154)](https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf) ([Wayback](https://web.archive.org/web/20260508161613/https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf "Captured 2026-05-08")): The substantive provisions took effect on 2022-08-08.

**Writing rules:**
- Verify that every damaging factual imputation is true or substantially true, and cut any unproved extra claim that could still cause serious reputational harm. Builds on Teknika rules 1, 4, 5. Adds: Section 5(2) protects a statement with multiple imputations only if unproved ones cause no serious harm alongside those proved true.
- Tie public-interest reporting to verifiable facts and record why publishing serves the public interest. Builds on Teknika rules 1, 4. Adds: Section 6 requires both a matter of public interest and a reasonable belief that publication is in the public interest.
- When reporting a dispute on a public-interest topic, present both sides accurately and impartially, and name each speaker. Builds on Teknika rules 1, 6, 7. Adds: Section 6(3) directs courts to disregard non-verification when assessing reasonable belief for an accurate, impartial account of a dispute.
- Separate opinion clearly from fact, and state in general or specific terms the factual evidence behind any opinion you report. Builds on Teknika rules 1, 6, 7. Adds: Section 7 requires an honest opinion to indicate its evidential basis and be genuinely held.
- Apply the same factual care to statements about a business, its goods or its property as to statements about a named individual. Builds on Teknika rules 1, 2, 4. Adds: Section 1(3) covers serious financial loss to for-profit bodies, and Part 2 (ss. 21 to 24) imposes liability for malicious false factual statements harming business interests or assets.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Scotland before you publish.

**Checked:** 2026-12-14. Opened the official PDFs of the Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10) and Commencement Regulations (SSI 2022/154) on `legislation.gov.uk`.

<!-- section: gd -->

### Gàidhlig Shìmplidh (`gd`)

**Where:** Scotland, United Kingdom (contemporary written Scottish Gaelic as used in Scotland, as `README.gd.md` states). Scots law applies, shared with Plain Scots (`sco`).

**Law:**
- [Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10), Part 1 (ss. 1 to 2 and 5 to 8), Part 2 (ss. 21 to 24) and Part 3 (ss. 28 and 30)](https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf) ([Wayback](https://web.archive.org/web/20250405201353/https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf "Captured 2025-04-05")): Sets the Scots law of defamation, requiring publication to a third party and actual or likely serious reputational harm, or serious financial loss for a for-profit body (s. 1), barring public authorities from suing while preserving personal claims by individuals (s. 2), providing defences of truth or substantial truth (s. 5), publication on a matter of public interest including impartial dispute reporting (s. 6), and honest opinion indicating its evidential basis (s. 7), creating statutory malicious publication liability for false factual statements aimed at causing financial loss (Part 2, ss. 21 to 24), and letting courts order publication of a judgment summary or removal of a statement (ss. 28 and 30).
- [The Defamation and Malicious Publication (Scotland) Act 2021 (Commencement and Transitional Provision) Regulations 2022 (SSI 2022/154)](https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf) ([Wayback](https://web.archive.org/web/20260508161613/https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf "Captured 2026-05-08")): The substantive provisions took effect on 2022-08-08.

**Writing rules:**
- Verify that every damaging factual imputation is true or substantially true, and cut any unproved extra claim that could still cause serious reputational harm. Builds on Teknika rules 1, 4, 5. Adds: Section 5(2) protects a statement with multiple imputations only if unproved ones cause no serious harm alongside those proved true.
- Tie public-interest reporting to verifiable facts and record why publishing serves the public interest. Builds on Teknika rules 1, 4. Adds: Section 6 requires both a matter of public interest and a reasonable belief that publication is in the public interest.
- When reporting a dispute on a public-interest topic, present both sides accurately and impartially, and name each speaker. Builds on Teknika rules 1, 6, 7. Adds: Section 6(3) directs courts to disregard non-verification when assessing reasonable belief for an accurate, impartial account of a dispute.
- Separate opinion clearly from fact, and state in general or specific terms the factual evidence behind any opinion you report. Builds on Teknika rules 1, 6, 7. Adds: Section 7 requires an honest opinion to indicate its evidential basis and be genuinely held.
- Apply the same factual care to statements about a business, its goods or its property as to statements about a named individual. Builds on Teknika rules 1, 2, 4. Adds: Section 1(3) covers serious financial loss to for-profit bodies, and Part 2 (ss. 21 to 24) imposes liability for malicious false factual statements harming business interests or assets.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Scotland before you publish.

**Checked:** 2026-12-14. Opened the official PDFs of the Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10) and Commencement Regulations (SSI 2022/154) on `legislation.gov.uk`.

<!-- section: sr -->

### Јасан српски (`sr`)

**Where:** Serbia (standard Serbian as written in Serbia, as `README.sr.md` states).

**Law:**
- [Criminal Code of the Republic of Serbia (*Кривични законик*), arts. 170 to 172](https://www.vrh.sud.rs/sites/default/files/attachments/Krivi%C4%8Dni%20zakonik.pdf#page=57) ([Wayback](https://web.archive.org/web/20261215132214/https://www.vrh.sud.rs/sites/default/files/attachments/Krivi%C4%8Dni%20zakonik.pdf#page=57 "Captured 2026-12-15")): Art. 171 on defamation was deleted in 2012. Art. 170 penalises insult. Its para. 4 protects specified expression, including serious criticism in scientific, literary or artistic works and statements made in the course of journalism, official duties, political activity, defending rights or protecting legitimate interests, when the wording or other circumstances show no intent to disparage. Art. 172 covers disclosing or repeating personal or family matters capable of harming honour or reputation. Para. 4 allows proof of truth or reasonable grounds for belief when acting in an official or journalistic capacity, defending a right or protecting a legitimate interest.
- [Supreme Court of Cassation of Serbia (*Врховни касациони суд*), decision Кзз 1262/2022](https://www.vrh.sud.rs/sr/%D0%BA%D0%B7%D0%B7-12622022-%D0%BD%D0%B5%D0%BF%D0%BE%D1%81%D1%82%D0%BE%D1%98%D0%B0%D1%9A%D0%B5-%D0%B5%D0%BB%D0%B5%D0%BC%D0%B5%D0%BD%D0%B0%D1%82%D0%B0-%D0%BA%D1%80%D0%B8%D0%B2%D0%B8%D1%87%D0%BD%D0%BE%D0%B3-%D0%B4%D0%B5%D0%BB%D0%B0) ([Wayback](https://web.archive.org/web/20261215132252/https://www.vrh.sud.rs/sr/%D0%BA%D0%B7%D0%B7-12622022-%D0%BD%D0%B5%D0%BF%D0%BE%D1%81%D1%82%D0%BE%D1%98%D0%B0%D1%9A%D0%B5-%D0%B5%D0%BB%D0%B5%D0%BC%D0%B5%D0%BD%D0%B0%D1%82%D0%B0-%D0%BA%D1%80%D0%B8%D0%B2%D0%B8%D1%87%D0%BD%D0%BE%D0%B3-%D0%B4%D0%B5%D0%BB%D0%B0 "Captured 2026-12-15")): Applies Criminal Code art. 172(4) to (5) to confirm that truth can defeat this offence only in the circumstances listed in para. 4.
- [Supreme Court, Кзз 782/2026](https://vrh.sud.rs/sr-lat/vks-search-download-file/108627#page=3) ([Wayback](https://web.archive.org/web/20261215132340/https://vrh.sud.rs/sr-lat/vks-search-download-file/108627#page=3 "Captured 2026-12-15")) rejected the art. 170(4) argument where the court found an intent to disparage.
- [Law on Public Information and Media, Official Gazette 92/2023 and 51/2025, arts. 9, 58, 84, 90–95 and 123–127](https://privreda.gov.rs/sites/default/files/documents/2025-07/Zakon%20o%20javnom%20informisanju%20i%20medijima.pdf#page=1) ([Wayback](https://web.archive.org/web/20251028001532/https://privreda.gov.rs/sites/default/files/documents/2025-07/Zakon%20o%20javnom%20informisanju%20i%20medijima.pdf#page=1 "Captured 2025-10-28")) covers journalistic care, sources, criminal reporting, dignity and privacy. Arts. 94–95 distinguish a request to the editor-in-chief for a free reply from a court claim for correction. For harm caused by prohibited publication, liability depends on proven fault for the journalist or editor-in-chief and is independent of fault for the publisher, subject to statutory exclusions.
- [2025 amendment, arts. 4–5](https://www.parlament.gov.rs/upload/archive/files/cir/pdf/zakoni/14_saziv/1116-25.pdf#page=1) ([Wayback](https://web.archive.org/web/20261028221619/https://www.parlament.gov.rs/upload/archive/files/cir/pdf/zakoni/14_saziv/1116-25.pdf#page=1 "Captured 2026-10-28")) rewrote art. 84 and deleted art. 85.

**Writing rules:**
- Remove abusive, mocking or disparaging words about named people, even in sharp criticism. Builds on Teknika rules 6, 7. Adds: Criminal Code art. 170(4) exempts serious criticism from criminal insult only when the wording or other circumstances show no intent to disparage.
- Omit unnecessary private details. For an identifiable person, obtain the appropriate consent or document why the public interest in publication outweighs the interest in withholding the material. Builds on Teknika rules 1, 3. Adds: The media privacy test in arts. 91–93 applies separately from Criminal Code art. 172. Truth alone does not authorise publication.
- Before publishing any justified personal or family detail, verify that it is true or supported by documented reasonable grounds at publication. Builds on Teknika rules 1, 4, 5. Adds: The exception in Criminal Code art. 172(4) requires proof of truth or reasonable grounds to believe the statement true.
- Verify the origin, truth and completeness of allegations before publication. Report borrowed material faithfully and in full, and name the outlet when using another outlet’s reporting. Builds on Teknika rules 1, 4, 5. Adds: Art. 9 requires care suited to the circumstances and professional standards. Art. 58 generally protects confidential sources, with a limited criminal-law exception.
- Attribute disputed accusations and distinguish suspicion, charges and findings. Builds on Teknika rules 1, 4, 6. Adds: Art. 84 allows coverage of pending proceedings but bars the media from identifying someone as the perpetrator or declaring them guilty or criminally responsible before a final court decision.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Serbia before you publish.

**Checked:** 2026-12-14. Opened the Ministry of Economy’s media law consolidation, Parliament’s 2025 amendment, the Supreme Court’s Criminal Code PDF through 108/2014 and both decisions. The criminal sources do not establish a full 2026 consolidation.

<!-- section: sk -->

### Zrozumiteľná slovenčina (`sk`)

**Where:** Slovakia. The edition uses standard written Slovak as used in Slovakia.

**Law:**
- [Act No. 300/2005 Coll. (Trestný zákon), §§ 15, 17 and 373](https://static.slov-lex.sk/static/SK/ZZ/2005/300/20260818.print.html) ([Wayback](https://web.archive.org/web/20261215132435/https://static.slov-lex.sk/static/SK/ZZ/2005/300/20260818.print.html "Captured 2026-12-15")): Defines criminal defamation (*ohováranie*, § 373) as communicating a false statement capable of seriously damaging a person's standing, employment, business, family relations or causing other serious harm, with higher penalties for public dissemination and requiring intent under §§ 15 and 17 (consolidation effective 2026-08-18, also verified in [the official PDF](https://static.slov-lex.sk/pdf/SK/ZZ/2005/300/ZZ_2005_300_20260818.pdf#page=172) ([Wayback](https://web.archive.org/web/20261201132234/https://static.slov-lex.sk/pdf/SK/ZZ/2005/300/ZZ_2005_300_20260818.pdf#page=172 "Captured 2026-12-01"))).
- [Act No. 40/1964 Coll. (Občiansky zákonník), §§ 11 to 13, 16 and 19b](https://static.slov-lex.sk/static/SK/ZZ/1964/40/20260101.print.html) ([Wayback](https://web.archive.org/web/20261215132514/https://static.slov-lex.sk/static/SK/ZZ/1964/40/20260101.print.html "Captured 2026-12-15")): Protects natural persons' civic honour, dignity, name and privacy (§§ 11 to 13, 16) and legal persons' good reputation (§ 19b(3)), enabling civil claims to stop unlawful interference, remove its effects and seek satisfaction or damages (consolidation effective 2026-01-01).
- [Act No. 265/2022 Coll. (Zákon o publikáciách), §§ 8 to 10](https://static.slov-lex.sk/static/SK/ZZ/2022/265/20251101.print.html) ([Wayback](https://web.archive.org/web/20261215132558/https://static.slov-lex.sk/static/SK/ZZ/2022/265/20251101.print.html "Captured 2026-12-15")): Gives identifiable natural and legal persons a free right of correction (*právo na opravu*, § 8) for false or incomplete factual assertions harming honour, dignity, privacy or reputation in periodicals, news portals or agency services, and a right to a follow-up notice (*právo na dodatočné oznámenie*, § 9) reporting the final outcome of public-authority proceedings against them (consolidation effective 2025-11-01).

**Writing rules:**
- Verify every damaging factual assertion about a person or organisation before publishing, and do not publish claims you know may be false. Builds on Teknika rules 1, 4. Adds: Under Trestný zákon §§ 15, 17 and 373, accepting the possibility that a harmful claim is false meets indirect criminal intent, and § 373 has no separate good-faith defence.
- Keep factual statements complete as well as accurate, with every qualifier from the source intact. Builds on Teknika rule 5. Adds: Both Civil Code personality protection (§§ 11, 19b) and the Publications Act right of correction (§ 8) cover incomplete factual assertions that harm reputation.
- When reporting an official investigation, charge or administrative proceeding against an identifiable person, state its exact procedural stage and track its final outcome. Builds on Teknika rules 1, 4, 5. Adds: Publications Act § 9 gives the affected person a statutory right to demand a follow-up notice once proceedings end with a final decision.
- Avoid evaluative attacks and judging labels against named people or legal persons. Builds on Teknika rules 3, 6, 7. Adds: Civil Code §§ 11 to 13 and 19b protect dignity and corporate reputation against unlawful non-factual interference as well as false statements.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Slovakia before you publish.

**Checked:** 2026-12-14. Opened official Slov-Lex static consolidations for Act No. 300/2005 Coll. (HTML and PDF, effective 2026-08-18), Act No. 40/1964 Coll. (effective 2026-01-01) and Act No. 265/2022 Coll. (effective 2025-11-01). All sources opened.

<!-- section: sl -->

### Jasna slovenščina (`sl`)

**Where:** Slovenia, for standard written Slovenian.

**Law:**
- [Criminal Code, KZ-1, arts. 158–162](https://pisrs.si/api/datoteke/integracije/470824327#page=61) ([Wayback](https://web.archive.org/web/20261215132640/https://pisrs.si/api/datoteke/integracije/470824327#page=61 "Captured 2026-12-15")): It distinguishes insult, knowing falsehood, damaging accusations and private-life disclosures, and specifies when truth or reasonable belief can protect a statement.
- [Media Act, ZMed-1, Official Gazette No. 69/2025, arts. 68–78](https://pisrs.si/api/datoteke/integracije/358528787#page=42) ([Wayback](https://web.archive.org/web/20261215132706/https://pisrs.si/api/datoteke/integracije/358528787#page=42 "Captured 2026-12-15")): It sets the conditions for the rights to a correction and a reply in the media.

**Writing rules:**
- Keep evidence that proves a damaging assertion true or shows why you reasonably believed it. Builds on Teknika rules 1, 4. Adds: Art. 160 can cover a damaging assertion even when falsity is unproved.
- Use the exact procedural term when reporting a crime accusation and check the judgment before saying the person committed it. Builds on Teknika rules 1, 4, 5. Adds: Art. 160 has special proof rules for offences prosecuted by the authorities.
- Describe verifiable conduct in neutral words and check publication grounds before including personal or family details. Builds on Teknika rules 5, 6, 7. Adds: Proof of truth has limits for private-life disclosures, and insulting wording can carry separate liability.
- Keep the original article and send correction and reply requests to the editor promptly. Builds on Teknika rules 1, 5. Adds: The Media Act sets conditions and deadlines for both requests.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Slovenia before you publish.

**Checked:** 2026-12-14. Opened the official KZ-1 and ZMed-1 texts on PISRS and checked the indexed October 2026 KZ-1 consolidation. Its landing page did not expose the current text directly.

<!-- section: es -->

### Español Claro (`es`)

**Where:** Spain. The README gives the variety as European Spanish. Other countries where Spanish is written have their own laws, which this section does not cover.

**Law:**
- [Constitución Española, artículos 18, 20 and 24](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229) ([Wayback](https://web.archive.org/web/20261214102435/https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229 "Captured 2026-12-14")): the Constitution guarantees the right to honour (18.1) and the right to communicate truthful information ("información veraz", 20.1.d). These freedoms are limited by the right to honour (20.4). Everyone has the right to the presumption of innocence (24.2).
- [Código Penal, artículos 205 to 207 (De la calumnia)](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205 "Captured 2026-12-14")): calumny is imputing a crime to a person "con conocimiento de su falsedad o temerario desprecio hacia la verdad". The accused is exempt if they prove the crime.
- [Código Penal, artículos 208 to 210 (De la injuria)](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a208) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a208 "Captured 2026-12-14")): an insult harms a person's dignity. An insult that imputes facts is serious only when made with knowledge of falsity or reckless disregard for the truth. Truth is a defence for facts about public officials in their duties.
- [Código Penal, artículos 211 and 214](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a211) ([Wayback](https://web.archive.org/web/20261214102433/https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a211 "Captured 2026-12-14")): calumny and insult through the press or similar media count as public. A retraction before the court lowers the penalty and can be published in the same medium.
- [Ley Orgánica 1/1982, artículo séptimo, apartado 7](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#aseptimo) ([Wayback](https://web.archive.org/web/20261211211312/https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#aseptimo "Captured 2026-12-11")): the imputation of facts or value judgements that harm a person's dignity is an unlawful intrusion under civil law.
- [Ley Orgánica 2/1984, arts. 1 to 3](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248) ([Wayback](https://web.archive.org/web/20261211150021/https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248 "Captured 2026-12-11")) covers media reports of facts about a person or body that they consider inaccurate and whose disclosure could harm them. They must send the written correction to the outlet’s director within seven calendar days following publication or broadcast. For a valid request, the outlet normally has three days following receipt to publish the correction in full, with similar prominence and no comment. If publication frequency prevents that, it must appear in the next issue. For radio or television, the requester can demand a comparable slot within the three days if the original programme cannot meet the deadline.
- [Tribunal Constitucional, Sentencia 6/1988, de 21 de enero](https://www.boe.es/boe/dias/1988/02/05/pdfs/T00019-00027.pdf) ([Wayback](https://web.archive.org/web/20111222014923/http://www.boe.es/boe/dias/1988/02/05/pdfs/T00019-00027.pdf "Captured 2011-12-22")), fundamento jurídico 5: truthful information does not mean proven truth. It requires a specific diligence: what is transmitted as facts must be checked first against objective data. The Constitution does not protect a person who communicates "como hechos simples rumores o, peor aún, meras invenciones o insinuaciones insidiosas".
- [STC 171/2004, grounds 2 to 4](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/5176) ([Wayback](https://web.archive.org/web/20230327133332/http://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/5176 "Captured 2023-03-27")) distinguishes neutral reporting (*reportaje neutral*) from adopting an accusation. The statements themselves must be newsworthy. Identify the speaker and convey the statements faithfully without adding weight or making them your own.

**Writing rules:**
- Check each fact about a person against objective data, such as a document or a record, before you publish. Builds on Teknika rules 1 and 4. Adds: "información veraz" means diligently checked information, not proven truth.
- Never present a rumour, an invention or an insinuation as a fact. If a rumour is the only source, leave the fact out. Builds on Teknika rule 4. Adds: the Constitutional Court excludes rumours presented as facts from protection.
- Never write that a person committed a crime unless a final judgment says so. Write who accuses them and the stage of the case. Builds on Teknika rules 1, 4 and 5. Adds: imputing a crime with reckless disregard for the truth is calumny, and the Constitution guarantees the presumption of innocence.
- Use no value judgements about the person. Builds on Teknika rules 6 and 7. Adds: civil law treats a value judgement that harms a person's dignity as an unlawful intrusion.
- Forward correction requests immediately to the publication director. Preserve both the challenged text and the request. Builds on Teknika rules 1, 5. Adds: a person or body may seek to correct reported facts about them that they consider inaccurate and whose disclosure could harm them. Check the deadlines above.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened boe.es for the consolidated Constitution, the Código Penal (last update published 2026-04-09), Ley Orgánica 1/1982 and Ley Orgánica 2/1984. Opened Sentencia 6/1988 in the BOE of 1988-02-05. On 2026-12-15 checked STC 171/2004 on the Constitutional Court site.

<!-- section: sv -->

### Klar svenska (`sv`)

**Where:** Sweden, for Swedish as written in Sweden. For publication under Finnish law see the [Finnish section](#selkeä-suomi-fi).

**Law:**
- [Criminal Code, SFS 1962:700, ch. 5 §§ 1–5](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/) ([Wayback](https://web.archive.org/web/20261208234317/https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/ "Captured 2026-12-08")): It covers defamation and insult. For defamation, truth or reasonable grounds alone do not suffice. Section 1 also requires a duty or defensible reason to disclose. Act 2026:1318 amended section 3 on insult.
- [Freedom of the Press Act, SFS 1949:105, ch. 7 §§ 3–4 and ch. 8 § 1](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/) ([Wayback](https://web.archive.org/web/20261205183643/https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/ "Captured 2026-12-05")): It treats defamation and insult as press offences and generally assigns responsibility for periodicals to the designated editor.
- [Fundamental Law on Freedom of Expression, SFS 1991:1469, ch. 1 §§ 4 and 5, ch. 4 § 1 and ch. 5 § 1](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/) ([Wayback](https://web.archive.org/web/20261209133143/https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/ "Captured 2026-12-09")): It applies the press offence rules to covered programmes and technical recordings and provides for an accountable editor.

**Writing rules:**
- Record why it is defensible to publish a damaging fact, or identify the duty to disclose it. Builds on Teknika rules 1, 4. Adds: Proof of truth or reasonable grounds is only one part of the test.
- Before relying on the special editor rules for a website, check the database operator, editorial control and delivery method. Some operators qualify without a certificate. Others need an *utgivningsbevis* (publication certificate). Builds on Teknika rules 1 and 14.
- Keep the sources and checks that establish the fact or show reasonable grounds for it. Builds on Teknika rules 1, 4, 5. Adds: The defence requires the speaker to show that basis.
- Name the authority and state the current stage of any criminal case. Builds on Teknika rules 1, 4, 5. Adds: Check that the headline does not imply guilt beyond the cited source.
- Describe public conduct without a degrading label or personal attack. Builds on Teknika rules 6, 7. Adds: Swedish law treats insult as a distinct offence.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Sweden before you publish.

**Checked:** 2026-12-14. Opened the Criminal Code and both constitutional media statutes on the Riksdag site. Rechecked chapter 5 of the Criminal Code and chapter 1 of the Fundamental Law on 2026-12-15.

<!-- section: uk -->

### Проста українська (`uk`)

**Where:** Ukraine. The edition uses standard written Ukrainian as used in Ukraine.

**Law:**
- [Civil Code of Ukraine (Цивільний кодекс України), art. 277](https://kln.dn.court.gov.ua/sud0521/inshe/ck13) ([Local extract](../teknika/resources/third_party/legal-sources/ua-civil-code-277.txt "Retrieved 2026-12-15")): Gives a natural person the right of reply and the right to demand refutation of disseminated false information that violates their or their family's personal non-property rights. Refutation does not depend on fault. The archive still shows the repealed para. 3 discussed below.
- [Civil Code of Ukraine, art. 302](https://km.dn.court.gov.ua/sud0530/pres-centr/ykykytk/guhlililu) ([Local extract](../teknika/resources/third_party/legal-sources/ua-civil-code-302.txt "Retrieved 2026-12-15")): A natural person disseminating information must check accuracy. For information obtained from official sources, the person need not verify it and bears no liability if it is refuted. The person must identify the official source.
- [Law on Information, No. 2657-XII, arts. 29–31](https://km.ck.court.gov.ua/sud2307/gromadyanam/inform18/inform1) ([Local extract](../teknika/resources/third_party/legal-sources/ua-information-29-31.txt "Retrieved 2026-12-15")) allows disclosure of restricted information under art. 29 when it serves the public interest and the public’s right to know outweighs potential harm. Art. 30 distinguishes value judgements from factual assertions. Under art. 31(2), public authorities suing to protect reputation can seek only refutation. Officials retain their own right to sue.
- [Supreme Court of Ukraine, Civil Cassation Court 2022 case-law review, p. 23](https://supreme.court.gov.ua/userfiles/media/new_folder_for_uploads/supreme/ogliady/2022_11_08_KCS_09_2022_1.pdf#page=23) ([Wayback](https://web.archive.org/web/20241116131722/https://supreme.court.gov.ua/userfiles/media/new_folder_for_uploads/supreme/ogliady/2022_11_08_KCS_09_2022_1.pdf#page=23 "Captured 2024-11-16")): Confirms that Civil Code art. 277(3), the former presumption that negative information is false, was repealed from 2014-04-19 by Law No. 1170-VII.
- [Supreme Court of Ukraine, Civil Cassation Court summary of case 757/17241/21-ц, decided 2024-05-15 (summary published 2024-07-05)](https://supreme.court.gov.ua/supreme/pres-centr/news/1632655/) ([Wayback](https://web.archive.org/web/20250403114206/https://supreme.court.gov.ua/supreme/pres-centr/news/1632655/ "Captured 2025-04-03")): States that courts must evaluate a challenged sentence in the context and direction of the whole publication rather than pulling a single sentence out of context.
- [Supreme Court of Ukraine, Commercial Cassation Court summary (case no. 910/14711/24, decided 2026-02-18, summary published 2026-03-27)](https://www.supreme.court.gov.ua/press/news/1998629/) ([Local extract](../teknika/resources/third_party/legal-sources/ua-910-14711-24.txt "Retrieved 2026-12-15")): A hyperlink alone does not establish dissemination of the entire linked text. The court must identify the specific material the defendant reproduced or presented as its own and distinguish facts from value judgements.

**Writing rules:**
- Verify the accuracy of every factual claim about a person or body before you publish it, and name the exact official source whenever you rely on official public records. Builds on Teknika rules 1, 4. Adds: Art. 302 requires natural persons to identify official sources. Checking even these materials is an editorial precaution.
- Keep your wording faithful to the whole context of the source and avoid presenting an isolated sentence that distorts the full picture. Builds on Teknika rules 1, 5. Adds: The Civil Cassation Court assesses challenged factual claims in the context and direction of the entire publication.
- Clearly separate what you state yourself from what a linked third-party source says, and reproduce only verified passages attributed to that source. Builds on Teknika rules 1, 6. Adds: Under case no. 910/14711/24, potential liability extends only to the material actually reproduced or adopted. A link alone does not establish it.
- Keep factual statements distinct from evaluative wording and avoid judging terms about named people or bodies. Builds on Teknika rules 2, 6, 7. Adds: Under art. 30 of the Law on Information, genuine value judgements are exempt from proof of truth and refutation. A right of reply may still apply, and a gross, degrading or indecent expression that harms dignity, honour or business reputation can lead to damages for moral harm.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Ukraine before you publish.

**Checked:** 2026-12-14. Opened official court texts of Civil Code arts. 277 and 302 and Law on Information arts. 29–31, the Supreme Court’s 2022 review and both official case summaries. The parliamentary consolidations and full judgments in the court register were inaccessible.

<!-- section: cy -->

### Cymraeg Clir (`cy`)

**Where:** United Kingdom (Wales). Welsh is a regional language. Wales forms part of the England and Wales legal jurisdiction, so England and Wales defamation and contempt law applies, alongside Wales-specific statutory privilege for Senedd proceedings.

**Law:**
- [Defamation Act 2013, sections 1, 2, 3, 4 and 17](https://www.legislation.gov.uk/ukpga/2013/26/section/1) ([Wayback](https://web.archive.org/web/20261207184252/https://www.legislation.gov.uk/ukpga/2013/26/section/1 "Captured 2026-12-07")): Applies to England and Wales (section 17), requires serious harm to reputation or serious financial loss for a for-profit body (section 1), and sets statutory defences of [truth (section 2)](https://www.legislation.gov.uk/ukpga/2013/26/section/2) ([Wayback](https://web.archive.org/web/20261203054636/https://www.legislation.gov.uk/ukpga/2013/26/section/2 "Captured 2026-12-03")), [honest opinion based on indicated facts (section 3)](https://www.legislation.gov.uk/ukpga/2013/26/section/3) ([Wayback](https://web.archive.org/web/20261128013037/https://www.legislation.gov.uk/ukpga/2013/26/section/3 "Captured 2026-11-28")) and [publication on a matter of public interest (section 4)](https://www.legislation.gov.uk/ukpga/2013/26/section/4) ([Wayback](https://web.archive.org/web/20261128013149/https://www.legislation.gov.uk/ukpga/2013/26/section/4 "Captured 2026-11-28")).
- [Government of Wales Act 2006, section 42](https://www.legislation.gov.uk/ukpga/2006/32/section/42) ([Wayback](https://web.archive.org/web/20260811182802/https://www.legislation.gov.uk/ukpga/2006/32/section/42 "Captured 2026-08-11")): Grants absolute privilege in defamation law to any statement made in Senedd proceedings and any statement published under the authority of the Senedd.
- Follow the [England and Wales guidance](#simple-english-en) on privacy, anonymity, seeking comment and court reports. Check strict liability for contempt and defamation privilege separately.

**Writing rules:**
- Check that the core meaning (imputation) of every factual statement about a named person or profit-making body is substantially true and backed by evidence. Builds on Teknika rules 1, 4, 5. Adds: Under section 2 of the Defamation Act 2013, the defendant bears the burden of proving that the imputation conveyed is substantially true.
- Report both sides accurately and impartially. Builds on Teknika rules 1, 6 and 7. Section 4(3) of the Defamation Act concerns a dispute involving the claimant. For a qualifying account, the court disregards omitted verification of the imputation when assessing reasonable belief in the public interest of publication.
- Keep opinion clearly separate from fact, and state the factual basis on which any quoted opinion rests. Builds on Teknika rules 1, 3, 7. Adds: Section 3 requires an honest opinion to be recognisable as opinion and to indicate the facts it is based on.
- Check the stage of the case and both statutory restrictions and court orders. Avoid wording that assumes guilt or prejudges the outcome. Builds on Teknika rules 4, 5 and 6. Assess the risk to active proceedings even if you intend no prejudice.
- Clearly identify when a statement comes directly from Senedd proceedings or an official Senedd publication, and do not extend that wording beyond what was said there. Builds on Teknika rules 1, 5. Adds: Absolute privilege under section 42 of the Government of Wales Act 2006 covers Senedd proceedings and Senedd-authorised publications specifically.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the United Kingdom (England and Wales) before you publish.

**Checked:** 2026-12-14. Opened legislation.gov.uk for Defamation Act 2013 sections 1, 2, 3, 4 and 17, Government of Wales Act 2006 section 42, and Contempt of Court Act 1981 sections 2 and 4.

<!-- section: fy -->

### Dúdlik Frysk (`fy`)

**Where:** The Netherlands (written West Frisian as taught in Fryslân, as `README.fy.md` states). Dutch national law applies.

**Law:**
- Follow the [Dutch section](#helder-nederlands-nl) for the codes, correction of misleading coverage and the Supreme Court ruling on evidence available at publication.
- [District Court of The Hague (*Rechtbank Den Haag*), ECLI:NL:RBDHA:2021:17294 (2021-07-22)](https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:RBDHA:2021:17294) ([Wayback](https://web.archive.org/web/20261215132851/https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:RBDHA:2021:17294 "Captured 2026-12-15")): Reproduces Dutch Criminal Code (*Wetboek van Strafrecht*) art. 261(1) and (3) and art. 262(1) on aggravated defamation (*laster*), which penalises committing *smaad* or *smaadschrift* while knowing that the alleged fact is false.

**Writing rules:**
- Hold documented proof of every damaging factual claim before you publish, never relying on evidence found later. Builds on Teknika rules 1, 4, 5. Adds: In ECLI:NL:HR:2023:275, the Supreme Court held that good faith under art. 261(3) Sr is judged at the time of publication, so later documents do not establish it.
- Document the grounds for believing the allegation and why the public interest requires disclosure. Builds on Teknika rules 1, 3, 4. Adds: under art. 261(3) Sr this good-faith route is separate from necessary defence. See the [Dutch section](#helder-nederlands-nl) for the codes and the separate civil remedy of court-ordered correction.
- Never publish or repeat a damaging factual claim you know is false. Builds on Teknika rules 1, 4. Adds: Art. 262(1) Sr penalises knowing falsehood as *laster* with higher penalties than *smaad*.
- Use neutral, non-abusive wording about named people and legal entities, and attribute disputed claims to their named source. Builds on Teknika rules 1, 6, 7. Adds: Dutch defamation law protects both individuals and legal entities (as in ECLI:NL:HR:2023:275) against intentional attacks on honour or good name.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Netherlands before you publish.

**Checked:** 2026-12-14. Opened both official Rechtspraak XML decisions on `data.rechtspraak.nl` and the official consolidated codes linked in the Dutch section.
