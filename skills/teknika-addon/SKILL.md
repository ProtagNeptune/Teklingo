---
name: teknika-addon
description: Use alongside Teknika to review factual writing about identifiable people or organisations, including allegations, investigations and court reports. Gives editorial safeguards, jurisdiction-specific legal sources and their limits.
license: MIT
metadata:
  version: "1.0.0"
  requires: teknika
---

# Teknika legal add-on for factual reporting

Load [Teknika](../teknika/SKILL.md) first. Its 20 rules still apply. The add-on gives extra editorial safeguards for writing about identifiable people and organisations. Some go beyond what the law requires.

## How to use

1. Write or check the text with Teknika, as usual.
2. Identify the jurisdictions relevant to the publication and the people concerned. Language alone cannot determine which law applies. Use [Languages](#languages) to find a section and check its geographic scope. If it does not cover the publication, get local advice.
3. Apply the general safeguards and the relevant local guidance. Check the current law and any reporting restrictions before publication. Flag gaps for legal review.
4. When you report a problem, give the rule of the section and the Teknika rule it builds on.

This skill is not legal advice. The rules support a legal defence. They are not a defence on their own. Before publication, ask a lawyer in the place where the text is published.

## Checking a draft

Run `python3 tools/teklingo_lint.py --legal --lang fr texte.md` from the repository root. Replace the code and path for your edition. In all 48 editions, selected phrases about accusations or verdicts trigger a warning under rule L6. Check the source, the response and the stage of the case against rules 1, 2, 5 and 6 below. A correct report can also trigger a warning. The linter skips quoted wording and cannot tell whether an allegation is true or a report is lawful. Check quotations, headlines, restrictions and omissions yourself.

## General rules

These rules hold in every section. Each one names the Teknika rules it builds on.

1. **Attribute each accusation.** Say who made it, about whom, when and where, as far as the record supports. Cite a public source, such as a court document. Protect confidential sources and anyone whose identity is restricted. If attribution would identify them, pause for review. Builds on Teknika rule 1.
2. **Distinguish a charge from a finding of guilt.** Write "The prosecutor charged X with fraud" when that is all the record shows. Identify the authority and its action. An accusation, arrest or investigation alone establishes no guilt. Builds on Teknika rules 1, 4 and 14.
3. **Keep every qualifier.** Keep the source's "suspected", "at least", "provisional" or "according to the first findings". A statement more absolute than its source says more than the writer can prove. Builds on Teknika rule 5. Adds: take extra care with qualifiers about a person's role or guilt.
4. **Use neutral verbs and no words that judge the person.** Describe acts, not character. No motive that the source does not state. Builds on Teknika rules 3, 6 and 7. Adds: several sections below treat the wording itself as part of the defence.
5. **Keep the reply with the accusation.** Attribute each side’s account separately. Include any denial or response in the source. Say you sought comment and received no reply only when you can verify both points. Builds on Teknika rules 1 and 13.
6. **Respect the presumption of innocence.** Until a final judgment, write the stage of the case: investigated, arrested, charged, on trial, convicted at first instance, appeal pending. Builds on Teknika rules 1, 5 and 18. Adds: the stage of the case is a qualifier that must stay with the person's name.
7. **In the fact list, an accusation sits inside `said(…)` or `according_to(…)`.** Write `said(prosecutor, committed(x, fraud))`, never `committed(x, fraud)` on its own (see "Facts as statements" in Teknika). Builds on Teknika rules 1 and 4. Adds: when the two lists are compared, a dropped attribution on an accusation is a legal risk, not only an accuracy problem.

## Languages

The sections follow the order of the Languages table in the root README. Each gives the jurisdiction, sources, editorial guidance and limits. Read the check notes for gaps and indirect sources.

<!-- section: sq -->

### Shqipe e qartë (`sq`)

**Where:** Albania and Kosovo, for standard written Albanian. For publication governed by North Macedonian law, see the North Macedonia section.

**Law:**
- [Albanian Criminal Code, Law No. 7895/1995, arts. 119–120](https://qbz.gov.al/pdf/d9d21cd7a92558947c0fc51f8c0d68e55df27b59a488c67a563c307fe553e957.pdf#page=42): It punishes intentional insult and deliberate dissemination of information known to be false that harms honour and dignity.
- [Albanian Law No. 8/2026, art. 17](https://qbz.gov.al/pdf/5b4e5d2a1c3aa995f308a9e85733af1966b083aa49d2ff9afb98a3fb15f41843.pdf#page=7): It adds a conditional good-faith exemption from criminal defamation liability for registered and recognised journalists who meet its verification, public-interest and response conditions.
- [Kosovo Civil Law Against Defamation and Insult, No. 02/L-65, arts. 3–9 and 12–13](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=2503): It sets civil liability and defences, protects fair and accurate reports of specified proceedings and publications, and provides a right of reply.

**Writing rules:**
- Save the evidence behind each harmful claim and document the reasonable checks you made before publishing it. Builds on Teknika rules 1, 4. Adds: Kosovo law recognises responsible public-interest reporting, and Albania's journalist exemption requires reasonable verification efforts.
- In Albania, check that the reporter qualifies for the exemption and record what public interest the story serves. Builds on Teknika rules 1, 4. Adds: The exemption has status, purpose, knowledge, verification and follow-up conditions.
- When reporting a Kosovo proceeding, identify the official source and retain its limits and the stage of the case. Builds on Teknika rules 1, 4, 5. Adds: Fair and accurate reporting of specified proceedings and documents can be protected.
- Describe conduct without demeaning language. Builds on Teknika rules 6, 7. Adds: Insult can create liability apart from a factual accusation.
- Record correction or reply requests and act promptly when you learn that published facts are plainly false or clearly inaccurate. Builds on Teknika rules 1, 5. Adds: Albania's exemption has a prompt-response condition, and Kosovo's periodic media have a statutory reply process.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the applicable jurisdiction before you publish.

**Checked:** 2026-12-14. Opened the Albanian Official Publications Centre's Criminal Code and Law 8/2026, and the Kosovo Official Gazette text. The Albanian Civil Code portal did not expose a readable official text of arts. 617 and 625.

<!-- section: eu -->

### Euskara Argia (`eu`)

**Where:** Spain (Basque Country and Navarre). Basque is a regional language. This edition follows standard Basque (*euskara batua*) and the clear-language guidance of the Basque Institute of Public Administration (IVAP) as used in the Basque Country and Navarre, so this section covers the law of Spain. Where Basque is published in the French Basque Country, French law applies (see `fr` and `br`).

**Law:**
- [Ley Orgánica 10/1995, del Código Penal, arts. 205 to 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205): Defines criminal *calumnia* (imputing a crime knowingly falsely or with reckless disregard for truth, exempt if proved true under art. 207) and serious criminal *injuria* (injury to dignity, noting art. 173.4, where factual imputations are serious only if made knowingly falsely or with reckless disregard for truth, and truth is a defence under art. 210 for public officials acting in office or administrative offences).
- [Ley Orgánica 1/1982, de protección civil del derecho al honor, art. 7.7](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196): Treats factual imputations or value judgements that injure a person's dignity by damaging reputation or attacking self-esteem as unlawful civil interference with the right to honour.
- [Ley Orgánica 2/1984, reguladora del derecho de rectificación, arts. 1 to 3](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248): Gives any natural or legal person the right to demand publication of a rectification within three days when a media outlet reports inaccurate facts about them that may cause harm, without added commentary.
- [Tribunal Constitucional, STC 171/2004, FFJJ 2 to 4](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/5176): Applies constitutional freedom of information alongside European Convention on Human Rights art. 10.1, requires public interest and diligent prior verification against objective data (excluding mere rumours or unverified insinuations), and defines neutral reporting (*reportaje neutral*) as faithfully transmitting identified third-party statements without altering their weight or re-elaborating them.

**Writing rules:**
- Verify every factual claim against objective data before publishing, and never present rumours, speculation or unverified accusations as facts. Builds on Teknika rules 1, 4. Adds: Under Código Penal arts. 205 and 208 and STC 171/2004 FJ 4, reckless disregard for truth or lack of prior verification removes constitutional protection.
- When reporting a third party's accusation, name the speaker explicitly and reproduce the statement faithfully without adding editorial weight or reworking it into your own claim. Builds on Teknika rules 1, 5, 6. Adds: Spanish constitutional doctrine (*reportaje neutral*, STC 171/2004 FJ 3) protects reporting third-party accusations only when the speaker is named and the publisher acts as a faithful transmitter.
- Avoid insulting expressions, judging adjectives and value judgements that attack a person's dignity. Builds on Teknika rules 2, 6, 7. Adds: Both Código Penal art. 208 and LO 1/1982 art. 7.7 protect dignity against degrading expressions as well as false factual imputations.
- Keep factual claims strictly accurate and be ready to publish a prompt, unannotated correction if a named person or body exercises the statutory right of rectification. Builds on Teknika rules 1, 5. Adds: LO 2/1984 gives any affected natural or legal person a short-deadline statutory right to rectify inaccurate factual reports.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened BOE consolidated texts for Ley Orgánica 10/1995 (Código Penal arts. 205 to 210), Ley Orgánica 1/1982 (art. 7.7) and Ley Orgánica 2/1984 (arts. 1 to 3), and the Constitutional Court judgment database for STC 171/2004. All sources opened and are in force.

<!-- section: bs -->

### Jasan bosanski (`bs`)

**Where:** Bosnia and Herzegovina (standard Bosnian as written in Bosnia and Herzegovina, as `README.bs.md` states). Defamation law is enacted at entity and district level (Federation of Bosnia and Herzegovina, Republika Srpska and Brčko District), not by a single state-level defamation statute.

**Law:**
- [Federation of Bosnia and Herzegovina: *Zakon o zaštiti od klevete Federacije Bosne i Hercegovine*, arts. 5 to 8 and 10](https://www.parlament.ba/data/dokumenti/press-kutak/zakon_o_zastiti_od_klevete_federacije_bih_hr.pdf#page=3): Sets civil liability for false factual statements harming the reputation of a natural or legal person (art. 6), bars claims by public bodies while letting public officials sue privately (art. 5), exempts opinion, substantial truth and reasonable publication assessed on good faith, professional standards and objective reporting of others' words (art. 7), and weighs correction requests and published corrections in damages (arts. 8 and 10).
- [Brčko District: *Zakon o zaštiti od klevete Brčko distrikta Bosne i Hercegovine* (Official Gazette of BD 14/03), arts. 5 to 8](https://skupstinabd.ba/3-zakon/ba/Zakon%20o%20zas--titi%20od%20klevete/000%2014-03%20Zakon%20o%20zas--titi%20od%20klevete.pdf#page=4): Sets the same civil defamation framework for Brčko District, including the public-body bar (art. 5), exemptions for opinion, substantial truth and reasonable publication (art. 7), and the correction mitigation rule (art. 8).
- [Republika Srpska (civil): *Zakon o zaštiti od klevete* (Official Gazette of RS 37/01), arts. 5 to 6, reproduced in Constitutional Court of Bosnia and Herzegovina decision U-21/23 (2024-01-18), para. 11](https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=9): Sets civil liability for false reputation-damaging statements and exempts opinion, substantial truth and reasonable publication weighing good faith, professional standards, accurate reporting of others' words and public vs private significance.
- [Republika Srpska (criminal): *Krivični zakonik Republike Srpske* (Official Gazette of RS 64/17 through 73/23), arts. 208a, 208b and 208g, reviewed in Constitutional Court of Bosnia and Herzegovina decision U-21/23 (2024-01-18), dispositif and para. 10](https://www.ustavnisud.ba/uploads/odluke/_bs/U-21-23-1401076.pdf#page=6): Criminalises knowingly communicating a reputation-damaging falsehood about a clearly identified person (art. 208a) and disclosing harmful personal or family matters of no legitimate interest (art. 208b, where truth cannot be proved), with an exclusion in journalism or public activity when expression shows no intent to disparage, truth is proved, or reasonable grounds existed (art. 208g). The Constitutional Court upheld arts. 208a to 208đ under BiH Constitution art. II/3.h and European Convention on Human Rights art. 10, and repealed art. 280a.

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

**Where:** France (Brittany). Breton is a regional language. This edition uses written Breton in Peurunvan spelling as used in Brittany, so the law of France applies.

**Law:**
- [Service-Public.gouv.fr, Diffamation (Loi du 29 juillet 1881 sur la liberté de la presse)](https://www.service-public.gouv.fr/particuliers/vosdroits/F32079): Explains French defamation law (verified 2026-03-30 by the Direction de l'information légale et administrative): alleging or imputing a specific fact harming the honour or reputation of an identifiable person or body is defamation even if phrased as a question or doubt, unless the author establishes truth completely (excluding private life except for sexual offences against a minor, with a 10-day proof deadline after direct summons) or good faith (measured wording, no personal animosity, legitimate aim and a serious factual inquiry).
- [Service-Public.gouv.fr, Injure (Loi du 29 juillet 1881 sur la liberté de la presse)](https://www.service-public.gouv.fr/particuliers/vosdroits/F32077): Explains French insult law (verified 2026-03-10 by the Direction de l'information légale et administrative): an offensive word, expression or invective aimed at a specific person or group without alleging a verifiable fact is a punishable insult (*injure*).

**Writing rules:**
- Back every specific allegation about a named or identifiable person or body with a serious factual basis from cited sources, and keep the evidence ready. Builds on Teknika rules 1, 4. Adds: French law requires either complete proof of truth (served within 10 days of a direct summons) or a serious inquiry as part of good faith.
- Never hide an accusation behind a question mark, a hint or the journalistic conditional, and do not name or identify private individuals needlessly. Builds on Teknika rules 4, 5, 6. Adds: French defamation law covers allegations framed as doubtful and statements where the person or body is identifiable without being named.
- Use measured, neutral wording with no personal hostility, exaggeration or abusive labels. Builds on Teknika rules 3, 6, 7. Adds: Restraint in expression and absence of personal animosity are mandatory criteria for good faith, and abusive labels without factual basis risk an insult claim (*injure*).
- Keep out facts about a person's private life unless they are strictly relevant to an authorised exception and cleared by a lawyer. Builds on Teknika rules 1, 5. Adds: Under French law, truth cannot normally be proved for allegations touching private life.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Opened official French government legal-information pages on service-public.gouv.fr (F32079 and F32077). Could not open legifrance.gouv.fr (1881 Press Law, Code civil art. 9-1 and Cour de cassation decisions 99-85.528, 21-16.156 and 23-16.762 returned HTTP 403) or courdecassation.fr (returned an empty 255-byte shell), so those direct links are omitted above.

<!-- section: bg -->

### Ясен български (`bg`)

**Where:** Bulgaria, for standard Bulgarian in Cyrillic.

**Law:**
- [Bulgarian Criminal Code, arts. 146–148a](https://justice.government.bg/home/normdoc/1589654529): It punishes insult and defamation, exempts a defendant who proves the disclosed fact or accusation true, and covers use of unlawfully obtained Interior Ministry archive information.
- [Obligations and Contracts Act, art. 45](https://portal.justice.government.bg/home/normdoc/2121934337): It requires compensation for harm caused by fault and presumes fault until the contrary is proved.
- [Constitutional Court, Decision No. 7 of 1996, case No. 1/1996](https://www.constcourt.bg/bg/act-1816): The court holds that constitutional protection of expression allows limits to protect honour and good name while preserving public criticism.

**Writing rules:**
- Save evidence that can establish the truth of each damaging fact you publish. Builds on Teknika rules 1, 4. Adds: Art. 147(2) makes proof of truth a defence.
- When reporting a suspected crime, name the source and give the exact stage of proceedings. Builds on Teknika rules 1, 4, 5. Adds: Keep an accusation distinct from any final finding of guilt.
- Describe the public act at issue in neutral words. Builds on Teknika rules 3, 6, 7. Adds: Check the wording for humiliation even when the person holds office.
- Check how a source obtained any Interior Ministry archive material before using it. Builds on Teknika rules 1, 4. Adds: Art. 148a covers disclosure based on unlawfully obtained archive information.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Bulgaria before you publish.

**Checked:** 2026-12-14. Opened both statutes on the Justice Ministry portal and Decision No. 7 on the Constitutional Court site.

<!-- section: ca -->

### Català Planer (`ca`)

**Where:** Catalonia, Spain, for the Central Catalan standard.

**Law:**
- [Spanish Constitution, arts. 20(1)(d), 20(4) and 24(2)](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20): It protects verified information and the presumption of innocence, with limits on freedom of information to protect rights such as honour, privacy and image.
- [Criminal Code, Organic Law 10/1995, arts. 205, 207, 208 and 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205): These provisions cover accusations of crime made with knowledge of falsity or reckless disregard for truth, serious insults subject to art. 173(4), and separate truth defences.
- [Civil Protection of Honour, Organic Law 1/1982, arts. 7(7) and 8](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7): It protects against statements of fact and judgements that harm dignity through damage to reputation or self-esteem, subject to statutory exceptions.
- [Right of Correction, Organic Law 2/1984, arts. 1–3](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248): It allows a person or body to seek correction of published facts about them that they consider inaccurate and potentially harmful.
- [Constitutional Court, STC 6/1988, ground 5](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947): The court requires prior checking against objective information and excludes presenting rumours as facts.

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
- [Criminal Code, NN 125/2011, arts. 147 and 149–151](https://narodne-novine.nn.hr/clanci/sluzbeni/2011_11_125_2498.html): It punishes insult and the communication to another person of knowingly false factual claims capable of harming someone's honour or reputation.
- [Criminal Code amendment, NN 126/2019, arts. 11–12](https://narodne-novine.nn.hr/clanci/sluzbeni/2019_12_126_2529.html): It repealed the shaming offence in art. 148 and revised art. 148a, which excludes unlawfulness for insult in specified settings when justified.
- [Media Act, NN 59/2004, arts. 21–23 and 40–42](https://narodne-novine.nn.hr/clanci/sluzbeni/2004_05_59_1324.html): It sets media liability, exemptions including faithful official reporting and good-faith publication on justified grounds, and a right to seek correction.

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
- [Nejvyšší soud (Supreme Court), 8 Tdo 681/2018, paras. 30 to 35](https://sbirka.nsoud.cz/sbirka/5812/): Sets out criminal defamation (*pomluva*) under Act No. 40/2009 Sb. (*trestní zákoník*), § 184(1), as communicating a verifiable false factual statement capable of seriously damaging a person's standing, including when true details are combined with false ones so that the overall message conveyed is false.
- [Nejvyšší soud (Supreme Court), 8 Tdo 148/2014](https://sbirka.nsoud.cz/sbirka/7171/): Explains that criminal defamation under § 184 requires intent, including indirect intent where a publisher fails to check suspicious accusations despite knowing they may be false and seriously harmful.
- [Ústavní soud (Constitutional Court), II. ÚS 577/13, paras. 18, 25 to 29 and 37](https://nalus.usoud.cz/Search/GetText.aspx?sz=2-577-13): Weighs freedom of expression (Charter of Fundamental Rights and Freedoms art. 17, European Convention on Human Rights art. 10) against personality rights (Charter art. 10, ECHR art. 8) and the presumption of innocence (Charter art. 40(2), ECHR art. 6(2)), requiring publishers not to label an unconvicted suspect as guilty and to show reasonable grounds, proportionate verification (including seeking and publishing the affected person's view) and good faith.

**Writing rules:**
- Check that the overall impression of a passage is true, not only each isolated detail. Builds on Teknika rules 1, 5. Adds: Under 8 Tdo 681/2018, combining true facts with false or invented details still constitutes criminal defamation if the resulting conclusion is false.
- Never present a suspect or accused person as guilty before a final court conviction, and attribute every charge or suspicion to the named authority or filing. Builds on Teknika rules 1, 4, 6. Adds: Under II. ÚS 577/13, the constitutional presumption of innocence limits how private publishers report ongoing criminal proceedings.
- Verify damaging factual claims with all reasonably available steps before publishing, and drop claims you have reason to doubt. Builds on Teknika rules 1, 4. Adds: Under II. ÚS 577/13 and 8 Tdo 148/2014, good-faith verification protects civil speech and avoids indirect criminal intent.
- Include the affected person's response when you seek their comment during verification or when the source provides it. Builds on Teknika rules 1, 5, 6. Adds: II. ÚS 577/13 para. 37 states that when a publisher asks the affected person for their view, that position should also be published.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Czechia before you publish.

**Checked:** 2026-12-14. Opened the official Supreme Court database (8 Tdo 681/2018 and 8 Tdo 148/2014) and the official Constitutional Court NALUS database (II. ÚS 577/13). Could not open www.e-sbirka.cz (SSL connection error on Acts 40/2009 Sb., 89/2012 Sb. and 46/2000 Sb.), so the statutory texts were checked through the opened court rulings and direct e-Sbírka links are omitted above.

<!-- section: da -->

### Dansk Klarsprog (`da`)

**Where:** Denmark, for standard Danish as written in Denmark.

**Law:**
- [Criminal Code, consolidation No. 1294 of 2025, §§ 267–271 and 275](https://www.retsinformation.dk/api/pdf/251053#page=60): It covers statements and other acts capable of harming honour and sets a reasonable-occasion test that weighs truth or factual basis, good faith and a legitimate interest.
- [Media Liability Act, consolidation No. 914 of 2014, §§ 36–40](https://www.retsinformation.dk/api/pdf/143047#page=7): It requires covered media to carry qualifying replies to factual information capable of causing significant harm unless its accuracy is beyond doubt.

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
- [Criminal Code, BWBR0001854, arts. 261–262 and 266–267](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0001854/2026-07-01_0/xml/BWBR0001854_2026-07-01_0.xml): It defines deliberate defamatory accusation, knowing falsehood and simple insult, with enhanced penalties for specified targets including officials during or in connection with lawful duties.
- [Civil Code, Book 6, BWBR0005289, arts. 6:162 and 6:167](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0005289/2026-12-09_0/xml/BWBR0005289_2026-12-09_0.xml): It establishes liability for attributable wrongful acts and allows courts to order correction of inaccurate or misleading factual publications.

**Writing rules:**
- Verify a specific accusation and record why the public interest requires disclosing it. Builds on Teknika rules 1, 4. Adds: Art. 261(3) recognises necessary defence or both good-faith belief in truth and a public-interest need.
- Keep criticism of public duties within what the public issue requires. Builds on Teknika rules 3, 6, 7. Adds: Art. 266 covers public speech, writing or images, words or acts in the person's presence, and writing or images sent or handed to them.
- Check whether the words target an official during or in connection with lawful duties, or a public body or institution. Builds on Teknika rules 1, 6, 7. Adds: Art. 267 can enhance penalties for these targets and excepts members of general representative bodies from the official category.
- Check the impression made by the whole factual publication, including omissions in the headline or caption. Builds on Teknika rules 4, 5. Adds: A Dutch court can order rectification for a misleading presentation as well as an inaccurate fact.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Netherlands before you publish.

**Checked:** 2026-12-14. Opened the government's consolidated XML for both codes. The reader-facing Criminal and Civil Code pages on wetten.overheid.nl did not expose the statutory text. Court decisions were not reviewed.

<!-- section: en -->

### Simple English (`en`)

**Where:** England and Wales (United Kingdom). The README gives the variety as European English with British spelling. Scotland and Northern Ireland have their own defamation laws (the Scots and Scottish Gaelic sections cover Scotland). Ireland and Malta also have their own laws.

**Law:**
- [Defamation Act 2013, section 1 (Serious harm)](https://www.legislation.gov.uk/ukpga/2013/26/section/1): a statement is defamatory only if its publication has caused or is likely to cause serious harm to the claimant's reputation. For a body that trades for profit, serious harm means serious financial loss.
- [Defamation Act 2013, section 2 (Truth)](https://www.legislation.gov.uk/ukpga/2013/26/section/2): it is a defence to show that the imputation conveyed by the statement is substantially true.
- [Defamation Act 2013, section 3](https://www.legislation.gov.uk/ukpga/2013/26/section/3). The defence covers an opinion whose basis the statement indicates. An honest person must have been able to hold it on existing facts or a qualifying earlier privileged statement. The defence fails if the claimant shows the defendant did not hold the opinion. For another author’s opinion, the test is whether the publisher knew or should have known the author did not hold it.
- [Defamation Act 2013, section 4](https://www.legislation.gov.uk/ukpga/2013/26/section/4). The statement must concern a matter of public interest or form part of one that does. The defendant must reasonably have believed publication was in the public interest. The court considers all the circumstances, including the specific rule for disputes below.
- [Defamation Act 2013, section 17 (Short title, extent and commencement)](https://www.legislation.gov.uk/ukpga/2013/26/section/17): the Act extends to England and Wales only.
- [Contempt of Court Act 1981, section 2](https://www.legislation.gov.uk/ukpga/1981/49/section/2). Strict liability concerns communications to the public or a section of it while proceedings are active. Publication must create a substantial risk of seriously impeding or prejudicing the course of justice in those proceedings.
- [Section 4 of the same Act](https://www.legislation.gov.uk/ukpga/1981/49/section/4) protects fair, accurate, contemporaneous reports of public proceedings published in good faith, subject to its conditions. A court may postpone reporting.
- [Serafin v Malkiewicz and others, 2020 UKSC 23](https://caselaw.nationalarchives.gov.uk/uksc/2020/23), paragraphs 74 to 76. Failing to invite comment can defeat the public-interest defence. The Supreme Court declined to make an invitation a strict requirement.

**Writing rules:**
- Write only the meaning you can prove. Check what each sentence implies about a person, not only what it says, and hold a document for that meaning. Builds on Teknika rules 1, 2 and 5. Adds: the truth defence protects the imputation that the statement conveys.
- Report an opinion only with its author and the facts it rests on. Builds on Teknika rules 1 and 3. Adds: the honest opinion defence needs the statement to indicate the basis of the opinion.
- Keep a dated note of the sources you checked before you publish. Builds on Teknika rules 1 and 18. Adds: under section 4, the court asks whether the belief that publication was in the public interest was reasonable in all the circumstances.
- Ask for comment and give the reply alongside the allegation. Record when and how you asked. Builds on Teknika rule 1. This helps show what you did to check the account.
- Give each side’s account accurately and impartially. Builds on Teknika rules 1 and 6. Section 4(3) concerns a dispute to which the claimant was a party. For a qualifying account, the court disregards omitted verification of the imputation when assessing reasonable belief in the public interest of publication.
- Check whether proceedings are active and whether any order restricts reporting. Describe the stage reached without implying guilt from a charge. Builds on Teknika rules 1, 4 and 5. This reduces the risk of prejudicing proceedings.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in England and Wales before you publish.

**Checked:** 2026-12-14. Read sections 1 to 4 and 17 of the Defamation Act 2013 and sections 2 and 4 of the Contempt of Court Act 1981 on legislation.gov.uk. Checked *Serafin* on Find Case Law.

<!-- section: et -->

### Selge eesti keel (`et`)

**Where:** Estonia. The edition uses standard written Estonian as used in Estonia.

**Law:**
- [Võlaõigusseadus (Law of Obligations Act), §§ 1046 and 1047](https://estlex.ee/oigusakt/volaoigusseadus): Makes defamation (including by inappropriate value judgements) and the publication of incorrect, incomplete or misleading factual data unlawful, puts the burden on the publisher to prove truth or proportionate prior verification coupled with a legitimate interest, and gives the affected party a right to demand retraction or correction at the publisher's expense even when publication was not unlawful.

**Writing rules:**
- State only verifiable facts that you can back with reliable evidence, and check them more thoroughly when the possible harm to honour or business is serious. Builds on Teknika rules 1, 4. Adds: Under § 1047(2) and (3), the publisher bears the burden of proving truth or proportionate verification paired with a legitimate interest.
- Do not leave out context or qualifiers that make a factual statement complete and accurate. Builds on Teknika rule 5. Adds: Section 1047(1) treats incomplete or misleading presentation of factual data as unlawful alongside false data.
- Avoid inappropriate value judgements, judging words and unstated motives about a named person or body. Builds on Teknika rules 3, 6, 7. Adds: Section 1046(1) covers defamation by inappropriate value judgement and weighs the type, cause and motive of the interference.
- Publish a clear retraction or correction promptly if a published factual statement turns out to be wrong. Builds on Teknika rules 1, 4. Adds: Under § 1047(4), the affected party can demand retraction or correction at the publisher's expense even if the publisher was not at fault.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Estonia before you publish.

**Checked:** 2026-12-14. Opened Estlex's consolidated text of Võlaõigusseadus (reproducing the Riigi Teataja consolidation effective 2026-12-14). Could not open riigiteataja.ee (returned HTTP 403 anti-bot challenge) or riigikohus.ee (Supreme Court overview RK_praktika_03_2023.pdf covering case 2-21-5449/19 returned HTTP 403), so those links are omitted above.

<!-- section: fo -->

### Greitt føroyskt (`fo`)

**Where:** The Faroe Islands (standard written Faroese, as `README.fo.md` states). Criminal defamation is governed by a Faroese parliamentary Act (criminal law was transferred from Denmark to the Faroe Islands), while civil compensation for non-pecuniary harm to honour applies under a Danish Royal Decree extending the Danish Liability in Damages Act to the Faroe Islands.

**Law:**
- [Faroese Penal Code (*Revsilógin*, *Løgtingslógarkunngerð nr. 8 frá 20.02.2024 um revsing*), §§ 267 to 271](https://logir.fo/Logtingslogarkunngerd/8-fra-20-02-2024-um-revsing-Revsilogin): Faroese Act penalising degrading words or allegations liable to harm public reputation (§ 267) and allegations made against better knowledge or without reasonable grounds (§ 268), exempting allegations proved true or made in good faith under a duty to speak or to protect an evident public, own or third-party interest (§ 269), penalising improperly degrading wording or groundless offensive remarks even if truth is proved (§ 270), and barring proof of a criminal act after a final acquittal (§ 271).
- [Danish Royal Decree extending the Liability in Damages Act to the Faroe Islands (*Anordning nr. 582 af 23. juni 2008 om ikrafttræden for Færøerne af lov om erstatningsansvar*), § 26](https://logir.fo/Anordning/582-fra-23-06-2008-om-ikrafttraeden-for-Faeroerne-af-lov-om-erstatningsansvar): Danish law in force in the Faroe Islands requiring anyone responsible for an unlawful infringement of another person's honour, privacy, liberty or person to pay compensation for non-pecuniary harm (*tort*).

**Writing rules:**
- Never make or spread a reputation-damaging accusation unless you can prove it true or have reasonable grounds to believe it true at publication. Builds on Teknika rules 1, 4, 5. Adds: *Revsilógin* § 268 raises penalties when an allegation is spread against better knowledge or without reasonable grounds.
- When reporting an unproved allegation in good faith, tie it clearly to a duty to inform or an evident public interest and name the source. Builds on Teknika rules 1, 4. Adds: *Revsilógin* § 269(1) exempts good-faith allegations only where the speaker had a duty to speak or rightly protected an evident public or legitimate interest.
- Keep wording neutral and measured even when a damaging statement is true. Builds on Teknika rules 6, 7. Adds: Under *Revsilógin* § 270, an improperly degrading form or lack of reasonable cause can still be punished even if truth is proved.
- Never repeat an accusation of a crime after a court has finally acquitted the person. Builds on Teknika rules 4, 5. Adds: *Revsilógin* § 271 bars proving a criminal act after a final acquittal in the Kingdom of Denmark or abroad.
- Avoid unnecessary attacks on honour or private life, which also trigger civil damages. Builds on Teknika rules 3, 7. Adds: Danish Royal Decree no. 582/2008 § 26 imposes civil compensation (*tort*) for unlawful infringements of honour or privacy in the Faroe Islands.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Faroe Islands before you publish.

**Checked:** 2026-12-14. Opened *Revsilógin* (Løgtingslógarkunngerð nr. 8/2024) and *Anordning nr. 582/2008* on `logir.fo`. Could not open the Faroese Media Liability Act (*Løgtingslóg nr. 45/2006 um fjølmiðlaábyrgd*, covering media ethics and right of reply) on `logir.fo` (page path resolved to LawNotFound) or `retsinformation.dk` (JavaScript required).

<!-- section: fi -->

### Selkeä suomi (`fi`)

**Where:** Finland, for standard written Finnish.

**Law:**
- [Criminal Code, 39/1889, ch. 24 §§ 8–10](https://www.finlex.fi/fi/lainsaadanto/1889/39-001#chp_24): It penalises harmful false information or insinuation, other disparagement and certain disclosures of private life, with exceptions for specified public-interest expression.
- [Act on the Exercise of Freedom of Expression in Mass Media, 460/2003, §§ 8–11](https://www.finlex.fi/fi/lainsaadanto/2003/460/muutoshistoria/20250410): It gives individuals a right of reply to offensive coverage on reasonable grounds and provides correction rights for inaccurate information.

**Writing rules:**
- Check the facts and what the headline, caption or juxtaposition implies. Builds on Teknika rules 1, 4, 5. Adds: A false insinuation can be defamatory even without an explicit accusation.
- Focus public criticism on the conduct and keep wording within what the circumstances justify. Builds on Teknika rules 3, 6, 7. Adds: Other disparagement can be an offence even without a false factual assertion.
- Check why each piece of private information is necessary for the matter of public importance. Builds on Teknika rules 1, 5. Adds: Even accurate private information can trigger liability.
- Route reply and correction requests promptly and keep the original coverage. Builds on Teknika rules 1, 5. Adds: The media statute supplies different conditions and a procedure for each request.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Finland before you publish.

**Checked:** 2026-12-14. Opened both Finlex statutes, including the consolidated text of each act.

<!-- section: fr -->

### Français Simple (`fr`)

**Where:** France. The README gives the variety as European French. Other countries where French is written have their own laws, which this section does not cover.

**Law:**
- [Loi du 29 juillet 1881 sur la liberté de la presse, article 29](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006419790): a defamation ("diffamation") is any allegation or imputation of a fact that harms the honour or reputation of a person or body. It is punishable "même si elle est faite sous forme dubitative". It is also punishable when the person is not named but can be identified. An insult ("injure") is an outrageous expression, a term of contempt or an invective that imputes no fact.
- [Conseil constitutionnel, décision n° 2011-131 QPC du 20 mai 2011](https://www.conseil-constitutionnel.fr/sites/default/files/as/root/bank_mm/decisions/20241117_1118qpc/20241117_1118qpc_doc.pdf), considérants 4 to 7, reproduced in the Council's file for décision `n° 2024-1117/1118 QPC`: article 35 of the same law lets a person sued for defamation prove the truth of the fact. The proof has exceptions. The Council struck out the exception for facts more than ten years old.
- [Cour de cassation, première chambre civile, 17 mars 2011, pourvoi n° 10-11.784](https://www.courdecassation.fr/decision/60796bc39ba5988459c49b1a) (ECLI:FR:CCASS:2011:C100286): good faith is distinct from proof of truth. It requires "la légitimité du but poursuivi, l'absence d'animosité personnelle, la prudence et la mesure dans l'expression ainsi que [...] le sérieux de l'enquête".
- [Cour de cassation, chambre criminelle, 5 septembre 2023, pourvoi n° 22-84.763](https://www.courdecassation.fr/decision/64f6ce5ad97cb2d9697f0a0b) (ECLI:FR:CCASS:2023:CR00862), paragraph 12: the judge first asks whether the words belong to a debate of general interest and rest on a sufficient factual basis ("base factuelle suffisante"). These two points cover the legitimate aim and the serious inquiry. If both are met, the judge assesses the absence of personal animosity and the prudence and measure of the wording less strictly.

**Writing rules:**
- Legitimate aim: write about a named person only what serves the subject of general interest, such as their public role, acts and statements. Builds on Teknika rule 1. Adds: each fact about a person needs a link to the subject of the text.
- No personal animosity: describe acts, never the person's character, and impute no motive. Do not write about a person with whom you have a personal dispute or a competing interest. Builds on Teknika rules 3, 6 and 7. Adds: the courts look at the writer's relation to the person, not only at the words.
- Prudence and measure: use measured, neutral wording and keep every qualifier of the source. Never use the journalistic conditional ("le ministre aurait"), a question or an insinuation to suggest a fact. Builds on Teknika rules 4, 5, 6 and 7. Adds: article 29 punishes an imputation even in dubitative form, so a doubt does not protect the writer.
- Serious factual basis: back each statement about a person with a source that you opened and that you can show, such as a document, a ruling or an archived copy. Builds on Teknika rules 1 and 4. Adds: keep the source and the date you opened it, because the judge assesses what the writer had at publication.
- Report an uncertainty only when a named source states it, and attribute it to that source ("selon le rapport, le coût pourrait augmenter"). Never add an uncertainty that no source states. Builds on Teknika rules 4 and 5. Adds: an uncertainty without a source reads as an unverified allegation.
- Give the person's reply when the source has one, next to the accusation. Builds on Teknika rule 1. Adds: a balanced account supports the prudence and measure of the text.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Légifrance refused automated requests (HTTP 403), and the Internet Archive copies of its pages refused them too (HTTP 429). The wording of article 29 was checked as quoted in Cour de cassation decisions, for example Crim., pourvoi n° 17-81.123 (ECLI:FR:CCASS:2018:CR00010) and Com., pourvoi n° 17-15.502 (ECLI:FR:CCASS:2018:CO00741). Article 35 was checked through the Conseil constitutionnel's decision. Opened the two decisions above on courdecassation.fr, and the Conseil constitutionnel's file. Not opened, so not listed: article 13 of the 1881 law (right of reply) and article 9-1 of the Code civil (presumption of innocence). PromiseTracker applies these rules in [section 6 of its plain-language guide](https://github.com/ProtagNeptune/PromiseTracker/blob/main/docs/PLAIN-LANGUAGE.md#6-why-these-rules-good-faith).

<!-- section: gl -->

### Galego Claro (`gl`)

**Where:** Galicia, Spain, for standard Galician.

**Law:**
- [Spanish Constitution, arts. 20(1)(d), 20(4) and 24(2)](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a20): It protects verified information and the presumption of innocence, with limits on freedom of information to protect rights such as honour, privacy and image.
- [Criminal Code, Organic Law 10/1995, arts. 205, 207, 208 and 210](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205): These provisions cover accusations of crime made with knowledge of falsity or reckless disregard for truth, serious insults subject to art. 173(4), and separate truth defences.
- [Civil Protection of Honour, Organic Law 1/1982, arts. 7(7) and 8](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#a7): It protects against statements of fact and judgements that harm dignity through damage to reputation or self-esteem, subject to statutory exceptions.
- [Right of Correction, Organic Law 2/1984, arts. 1–3](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248): It allows a person or body to seek correction of published facts about them that they consider inaccurate and potentially harmful.
- [Constitutional Court, STC 6/1988, ground 5](https://hj.tribunalconstitucional.es/es-ES/Resolucion/Show/947): The court requires prior checking against objective information and excludes presenting rumours as facts.

**Writing rules:**
- Check a damaging statement against objective evidence before publication. Builds on Teknika rules 1, 4. Adds: Keep the records you checked and the result of each check.
- Name the authority and give the exact stage of a criminal case. Builds on Teknika rules 1, 4, 5. Adds: State a finding of guilt only to the extent supported by the court record.
- Describe the conduct in neutral terms and check what the whole passage implies. Builds on Teknika rules 5, 6, 7. Adds: Proof of truth has different limits for accusations of crime and for insults.
- Send correction requests to the editor promptly and preserve the challenged wording. Builds on Teknika rules 1, 5. Adds: The statutory process has short deadlines for requests and publication.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened the BOE texts of the Constitution and three organic laws, and the Constitutional Court's STC 6/1988.

<!-- section: de -->

### Einfaches Deutsch (`de`)

**Where:** Germany. The README gives the variety as German (Germany). Other countries where German is written have their own laws, which this section does not cover.

**Law:**
- [Strafgesetzbuch (StGB), § 185 Beleidigung](https://www.gesetze-im-internet.de/stgb/__185.html): insult is a criminal offence, with a higher penalty when it is public or spread as content.
- [StGB, § 186 Üble Nachrede](https://www.gesetze-im-internet.de/stgb/__186.html): asserting or spreading a fact about another person that can bring them into contempt is punishable "wenn nicht diese Tatsache erweislich wahr ist".
- [StGB, § 187 Verleumdung](https://www.gesetze-im-internet.de/stgb/__187.html): asserting or spreading an untrue fact against better knowledge carries a higher penalty.
- [StGB, § 188](https://www.gesetze-im-internet.de/stgb/__188.html): higher penalties apply to these offences against a person in political life, down to local level.
- [StGB, § 190 Wahrheitsbeweis durch Strafurteil](https://www.gesetze-im-internet.de/stgb/__190.html): a final conviction proves the truth of an alleged offence. A final acquittal before the statement excludes the proof of truth.
- [StGB, § 193 Wahrnehmung berechtigter Interessen](https://www.gesetze-im-internet.de/stgb/__193.html): statements made to safeguard legitimate interests are punishable only if the form or the circumstances show an insult.
- [Bundesverfassungsgericht, Beschluss vom 10. November 1998, 1 BvR 1531/96](https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/DE/1998/11/rs19981110_1bvr153196.html), paragraphs 52 to 56: a person who states negative facts about others has duties of care ("Sorgfaltspflichten"). The duties are stricter for the media than for private persons. If the duties were met, a claim later found untrue is lawful at the time it was made. A person who cannot support a claim with facts ("Belegtatsachen") is treated as if the claim were untrue.
- [Bundesgerichtshof, Urteil vom 20. Juni 2023, VI ZR 262/21](https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/VI_ZS/2021/VI_ZR_262-21.pdf?__blob=publicationFile&v=1) (ECLI:DE:BGH:2023:200623UVIZR262.21.0), headnote: reporting a suspicion about an identifiable person needs a minimum of evidence. It must not present the person as already proven guilty ("Vorverurteilung"). A statement of the person must normally be requested before publication.

**Writing rules:**
- Hold evidence for each negative fact about a person, and name it. Builds on Teknika rules 1 and 2. Adds: a claim that you cannot support with facts is treated as untrue.
- When you report a suspicion, say that it is a suspicion, who holds it and what evidence they give. Never write as if the person were already convicted. Builds on Teknika rules 1, 4 and 5. Adds: the Federal Court of Justice forbids a prejudging account of a suspicion.
- Ask the person or body for a statement before you publish, and report it next to the suspicion. Builds on Teknika rule 1. Adds: the request is normally required for reporting a suspicion.
- Write "convicted" only after a final judgment, and give the court and the date. After an acquittal, never repeat the accusation as true. Builds on Teknika rules 1, 5 and 18. Adds: under § 190, a final judgment settles the truth of an alleged offence.
- Use no insulting words, also when a statement is justified. Builds on Teknika rules 6 and 7. Adds: under § 193, the form of a statement made for legitimate interests can still make it an insult.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Germany before you publish.

**Checked:** 2026-12-14. Opened gesetze-im-internet.de for §§ 185, 186, 187, 188, 190, 193 and 194 StGB. Opened the decision of the Bundesverfassungsgericht on its own site and the judgment of the Bundesgerichtshof on its own site. Not opened: § 192 StGB, and the press laws of the Länder, which set the right of reply ("Gegendarstellung"). They are not listed.

<!-- section: el -->

### Σαφή Ελληνικά (`el`)

**Where:** Greece, for Standard Modern Greek in monotonic spelling.

**Law:**
- [Law 5090/2024, arts. 53–54, 136(a) and 138](https://api.et.gr/apiLAW/1/2024/5090/pdf#page=21): From 2024-05-01 it revised insult under art. 361, replaced art. 363 on knowingly false statements to a third party capable of harming honour or reputation, and repealed arts. 362 and 367 without directly replacing art. 367.
- [Civil Code, Presidential Decree 456/1984, arts. 57, 59, 914, 920 and 932](https://www.et.gr/api/DownloadFeksApi/?fek_pdf=19840100164): It protects personality rights and provides civil remedies, including for spreading false information that endangers another person's credit, profession or prospects through knowledge or culpable ignorance.
- [Supreme Civil and Criminal Court, Decision 594/2025](https://www.areiospagos.gr/nomologia/apofaseis_DISPLAY.asp?apof=594_2025&cd=X3DISV49WTQBCXB81T08V40Q55G2ES): It explains that art. 920 can protect individuals and bodies from false information spread knowingly or through negligence.
- [Piraeus Court of Appeal, Decision 576/2026](https://www.efeteio-peir.gr/?p=16535): It confirms the repeal dates and distinguishes the current criminal provisions from the civil rules applied to the 2022 statements at issue.
- [Greek Constitution, art. 14(5)](https://www.hellenicparliament.gr/vouli-ton-ellinon/to-politevma/syntagma/article-14/): It gives a right of reply to inaccurate, insulting or defamatory coverage and requires full and immediate correction or immediate publication of a reply as applicable.

**Writing rules:**
- Check each factual charge and keep the evidence used before publication. Builds on Teknika rules 1, 4. Adds: Check possible civil liability for careless inaccuracies as well as criminal liability for knowing falsehood.
- Name the court or authority and state the current stage of the case. Builds on Teknika rules 1, 4, 5. Adds: Keep an accusation, a charge and a court finding distinct in the headline and text.
- Use neutral words to describe the person's conduct. Builds on Teknika rules 6, 7. Adds: Check wording for intentional insult under art. 361.
- Record and promptly route a correction or reply request from the person covered. Builds on Teknika rules 1, 5. Adds: Art. 14(5) gives the person a right of reply and requires action by the outlet.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Greece before you publish.

**Checked:** 2026-12-14. Opened Law 5090/2024, the Civil Code Gazette scan, the Constitution and the Piraeus and Supreme Court decisions. The Civil Code scan lacked searchable text, so the courts supplied the relevant wording.

<!-- section: hu -->

### Közérthető magyar (`hu`)

**Where:** Hungary, for Hungarian as written in Hungary.

**Law:**
- [Criminal Code, Act C of 2012, §§ 226–229 and 231(2)](https://njt.jog.gov.hu/jogszabaly/2012-100-00-00): It covers defamation and insult, limits proof of truth to justified disclosures, and exempts insult against law-enforcement or civilian national security service members from the usual private-motion requirement.
- [Civil Code, Act V of 2013, §§ 2:44–45](https://njt.jog.gov.hu/jogszabaly/2013-5-00-00): It protects personality rights and reputation, including against true facts presented in a false light, and limits interference in public debate.
- [Act CIV of 2010 on Freedom of the Press and the Fundamental Rules of Media Content, § 12](https://njt.jog.gov.hu/jogszabaly/2010-104-00-00): It entitles a person to request a published correction for false factual assertions or true facts presented in a false light.
- [Constitutional Court, Order 3310/2025 (X. 22.) AB](https://media.alkotmanybirosag.hu/2025/01/15szam_alairt_jav.pdf#page=39): The court declined to admit a challenge to the public-affairs exceptions in §§ 226(3) and 227(3).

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
- [European Court of Human Rights, *Halldórsson v. Iceland* (application no. 44322/13, judgment of 2017-07-04, final 2017-10-04), paras. 20 and 50 to 53](https://hudoc.echr.coe.int/app/conversion/docx/pdf?filename=CASE+OF+HALLD%C3%93RSSON+v.+ICELAND.pdf&id=001-174996&library=ECHR&logEvent=False#page=7): Reproduces the Supreme Court of Iceland's judgment of 2012-11-15 applying Icelandic Constitution arts. 71 and 73 and General Penal Code no. 19/1940 arts. 235 and 241 to declare defamatory remarks null and void and award non-pecuniary damages where a broadcast implied a criminal offence without documented proof or seeking the subject's response, and confirms under European Convention on Human Rights art. 10 that journalists must act in good faith on an accurate factual basis and cannot treat an investigation as a charge or conviction.

**Writing rules:**
- Never imply that a named person committed a crime or was charged, indicted or convicted when the source confirms only an investigation. Builds on Teknika rules 4, 5, 6. Adds: In *Halldórsson v. Iceland* (paras. 20 and 52), both the Supreme Court of Iceland and the European Court of Human Rights treated implied criminal guilt unsupported by charges or convictions as defamatory.
- Hold documented proof for every serious factual accusation before publishing, even when a source stays confidential. Builds on Teknika rules 1, 4. Adds: The Supreme Court of Iceland (para. 20) placed the burden of factual basis on the publisher, and the European Court (para. 51) held that source protection does not excuse skipping verification.
- Seek the affected person's account before publishing a serious accusation, and report their reply when the source gives one. Builds on Teknika rules 1, 6, 7. Adds: The Supreme Court of Iceland (para. 20) treated failure to seek the subject's side as evidence against good faith.
- Check headlines, summaries, captions and visuals together with the main text so the overall context does not create an unproved accusation. Builds on Teknika rules 4, 5, 7. Adds: The Supreme Court of Iceland (para. 20) judged the disputed words in the context of the whole report and its visual presentation.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Iceland before you publish.

**Checked:** 2026-12-14. Opened *Halldórsson v. Iceland* on HUDOC (reproducing the Supreme Court of Iceland's 2012-11-15 reasoning under Constitution arts. 71 and 73 and General Penal Code arts. 235 and 241). Could not open the consolidated Icelandic statutes on `althingi.is` (General Penal Code no. 19/1940 Chapter XXV, Constitution no. 33/1944 art. 73, Tort Liability Act no. 50/1993 art. 26, and Media Act no. 38/2011 all returned HTTP 403 Cloudflare challenges), `stjornartidindi.is` (HTTP 403), or `island.is/s/haestirettur/domar` (HTTP 404).

<!-- section: ga -->

### Gaeilge Shoiléir (`ga`)

**Where:** Ireland, for standard Irish as written in Ireland.

**Law:**
- [Defamation Act 2009, No. 31 of 2009, ss. 6, 12, 16, 20–22, 26–26A and 30](https://revisedacts.lawreform.ie/eli/2009/act/31/revised/en/html): It defines civil defamation, sets a serious-harm threshold for bodies corporate, provides defences and allows offers to make amends and correction orders.
- [Defamation (Amendment) Act 2026, No. 2 of 2026, ss. 6, 11 and 12](https://www.irishstatutebook.ie/eli/2026/act/2/enacted/en/pdf): It introduced the corporate threshold, replaced the fair-publication defence and abolished the common-law Reynolds defence for causes of action accruing on or after commencement.
- [Commencement Order, S.I. No. 61 of 2026, art. 2](https://www.irishstatutebook.ie/eli/2026/si/61/made/en/pdf): It brought these amendments into force on 2026-03-01.

**Writing rules:**
- Keep evidence that supports the material substance of each defamatory imputation. Builds on Teknika rules 1, 4, 5. Adds: The defendant must prove truth in all material respects to rely on section 16.
- Record why publication serves a public interest and keep the enquiries and checks you made in good faith. Builds on Teknika rules 1, 3, 4. Adds: Section 26 links reasonable belief in the public interest to enquiries and checks.
- When reporting a dispute, name each side and give any available reply fairly and in context. Builds on Teknika rules 1, 5, 6. Adds: Section 26(3) treats an accurate and impartial account differently when assessing verification.
- Mark attributed opinion as opinion and identify the facts it rests on. Builds on Teknika rules 1, 4, 7. Adds: Honest opinion has separate factual-basis and public-interest requirements.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Ireland before you publish.

**Checked:** 2026-12-14. Opened the Law Reform Commission's revised 2009 Act, the enacted 2026 Act and commencement order in English, and the eISB amendments index. The Irish-language page for the 2009 Act did not open.

<!-- section: it -->

### Italiano Chiaro (`it`)

**Where:** Italy. The README gives the variety as Italian (Italy). Other countries where Italian is written have their own laws, which this section does not cover.

**Law:**
- [Codice penale, art. 595 (Diffamazione)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398~art595): offending another person's reputation while communicating with several people is defamation. The penalty is higher when the offence attributes a specific fact, and higher again when it is made through the press or any other means of publicity.
- [Codice penale, art. 594](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398~art594): the article on insult ("ingiuria") was repealed by the Decreto legislativo 15 gennaio 2016, n. 7. Insult is no longer a crime.
- [Codice penale, art. 596 (Esclusione della prova liberatoria)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398~art596): the proof of truth is not admitted in general. For a specific fact, it is admitted in three cases. The person is a public official and the fact concerns their duties. Criminal proceedings about the fact are open or start. The complainant asks for it. A proven truth does not protect when "i modi usati" are in themselves offensive.
- [Codice penale, art. 51](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1930-10-19;1398~art51): the exercise of a right excludes punishment. The right to report ("diritto di cronaca") works through this article.
- [Legge 8 febbraio 1948, n. 47, art. 8 (Risposte e rettifiche)](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1948-02-08;47~art8): the editor must publish, free of charge, the statements or corrections of a person about acts, thoughts or statements attributed to them. This applies when the person considers them harmful or untrue.
- [Costituzione, art. 27](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:costituzione:1947-12-27~art27): "L'imputato non è considerato colpevole sino alla condanna definitiva."
- [Corte costituzionale, sentenza n. 150 del 2021](https://www.gazzettaufficiale.it/eli/id/2021/07/14/T-210150/s1) (ECLI:IT:COST:2021:150), Considerato in diritto 4.2 and 6.2: the Court declared article 13 of the 1948 press law unconstitutional. It limited prison for press defamation to cases of exceptional gravity. A mistaken belief that a fact is true protects the writer only if there was no fault in checking the sources ("assenza di colpa nel controllo delle fonti").

**Writing rules:**
- Check each fact about a person in its source before you publish, and keep the source. Builds on Teknika rules 1 and 4. Adds: a mistaken belief in a fact protects you only if you checked the sources without fault.
- Attribute every statement about a person to a named source, even when it is true. Builds on Teknika rule 1. Adds: the proof of truth is often not admitted, so the attribution and the check carry the defence.
- Until a final conviction, write the stage of the case: "indagato", "imputato", "condannato in primo grado". Builds on Teknika rules 1, 5 and 18. Adds: the Constitution says that the accused is not guilty until the final conviction.
- Give the person's reply or correction next to the statement it answers. Builds on Teknika rule 1. Adds: the press law gives a person the right to have a correction published.
- Use neutral wording, also for proven facts. Builds on Teknika rules 6 and 7. Adds: under art. 596, offensive wording can make even a proven fact punishable.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Italy before you publish.

**Checked:** 2026-12-14. Opened normattiva.it for articles 51, 594, 595 and 596 of the Codice penale, article 8 of Legge 47/1948 and article 27 of the Costituzione. Opened sentenza n. 150 del 2021 in the Gazzetta Ufficiale and on the site of the Corte costituzionale. Could not open a full judgment of the Corte di cassazione on the right to report: the PDF found on cortedicassazione.it returned 404.

<!-- section: la -->

### Latina Plana (`la`)

**Where:** No single jurisdiction. The edition teaches Classical Latin. The law that applies depends on the publication and the jurisdictions involved.

**Law:**
- No jurisdiction has a defamation law specific to this written variety.

**Writing rules:**
- No extra rule. Teknika rules 1 to 7 cover factual writing in this edition. Apply the legal section for the jurisdiction that governs the publication.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the applicable jurisdiction before you publish.

**Checked:** 2026-12-14. Checked the edition's Classical Latin scope and the Holy See's description of official Latin usage in [Latina Lingua](https://www.vatican.va/content/benedict-xvi/en/motu_proprio/documents/hf_ben-xvi_motu-proprio_20121110_latina-lingua.html).

<!-- section: lv -->

### Skaidra latviešu valoda (`lv`)

**Where:** Latvia. The edition uses standard written Latvian as used in Latvia.

**Law:**
- [Civillikums (Civil Law), art. 2352¹](https://likumi.lv/ta/id/90220): Entitles a person to seek a court-ordered retraction of statements injuring honour and dignity unless the distributor proves they are true, requires retraction in the press or replacement of a document containing false statements, and provides for monetary compensation set by the court.
- [Krimināllikums (Criminal Law), art. 157](https://likumi.lv/ta/id/88966-kriminallikums): Criminalises intentional public dissemination of knowingly false, disgraceful fabrications about another person (*neslavas celšana*), with a higher penalty in mass media (arts. 156 and 158 were repealed from 2009-12-23).
- [Likums "Par presi un citiem masu informācijas līdzekļiem" (Press Law), arts. 7 and 21](https://likumi.lv/ta/id/64879-par-presi-un-citiem-masu-informacijas-lidzekliem): Prohibits publishing materials that violate the presumption of innocence when covering court proceedings or injure natural or legal persons' honour and dignity (art. 7), and gives natural and legal persons a right to demand retraction of false statements or an apology (art. 21).
- [Augstākās tiesas Senāts (Supreme Court Senate), SKC-41/2005 (2005-01-26)](https://www.at.gov.lv/downloadlawfile/3565) and [Senate case-law index](https://at.gov.lv/lv/tiesu-prakse/judikaturas-nolemumu-arhivs/civillietu-departaments/klasifikators-pec-lietu-kategorijam/privatas-dzives-goda-cienas-un-reputacijas-aizskarums): Applies European Convention on Human Rights art. 10 alongside Constitution art. 100 and Civil Law art. 2352¹, distinguishes verifiable factual statements (*ziņas*) from opinions (*viedoklis*), shields good-faith reporting of public-interest facts reasonably believed true at publication, and confirms that art. 2352¹ also protects legal persons' reputations and covers grossly offensive opinions aimed solely at insulting.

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
- [Civil Code of the Republic of Lithuania (*Lietuvos Respublikos civilinis kodeksas*), art. 2.24](https://e-seimas.lrs.lt/rs/actualedition/TAIS.107687/TdLiDFwebm/): Lets a person demand retraction and damages for false statements that harm honour or dignity, presumes such statements false until the publisher proves truth, gives a two-week right of free retraction in mass media (art. 2.24(2)), holds media liable when they refuse to name an anonymous source (art. 2.24(5)), exempts false statements about a public figure's state or public work only if the publisher proves good faith (art. 2.24(6)), and extends these rules to legal entities' business reputation (art. 2.24(8)).
- [Criminal Code of the Republic of Lithuania (*Lietuvos Respublikos baudžiamasis kodeksas*), art. 154](https://e-seimas.lrs.lt/rs/actualedition/TAIS.111555/KEfloHCTmH/): Penalises spreading false information through a mass medium that can humiliate a person or undermine trust in them, or falsely accusing a person of an intentional crime (*šmeižimas*).
- [Supreme Court of Lithuania (*Lietuvos Aukščiausiasis Teismas*), civil case no. e3K-3-37-781/2024 (2024-03-14), paras. 31 to 33](https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=ee6d9aea-270d-4595-9879-31bf2d31de2f): Confirms that Civil Code art. 2.24 protects legal entities' business reputation and separates verifiable factual statements (*žinia*) from subjective opinions (*nuomonė*).
- [Supreme Court of Lithuania (*Lietuvos Aukščiausiasis Teismas*), civil case no. e3K-7-41-943/2023 (2023-04-20), paras. 108 to 109 and 131](https://liteko.teismai.lt/viesasprendimupaieska/tekstas.aspx?id=9b6c0ab4-5a80-4a27-8c15-6cccf21b3ab4): Applies Civil Code art. 2.24(6) together with European Court of Human Rights case law on European Convention on Human Rights art. 10, assessing good faith by how closely the published text matches primary sources and requiring criticism not to aim at humiliation.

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
- [Code pénal, arts. 443 to 444 and 446 to 449](https://data.legilux.public.lu/eli/etat/leg/code/penal/20251219/fr/html): Criminalises malicious attribution of a specific fact harming the honour or standing of a person or constituted body (*calomnie* and *diffamation*, arts. 443 to 444, 446), public insult (*injure*, art. 448) and malicious disclosure of provable facts solely to harm (*divulgation méchante*, art. 449), restricts proof of private-life facts to a judgment or authentic instrument while suspending *calomnie* actions during pending criminal proceedings (art. 447), and provides media defences for due diligence with sufficient grounds and overriding public interest or clearly marked faithful third-party quotes (art. 443, consolidation effective 2025-12-19, also verified in [official XML](https://data.legilux.public.lu/filestore/eli/etat/leg/code/penal/20251219/fr/xml/eli-etat-leg-code-penal-20251219-fr-xml.xml)).
- [Loi du 8 juin 2004 sur la liberté d'expression dans les médias, arts. 11 to 13, 16, 21 and 36](https://data.legilux.public.lu/eli/etat/leg/loi/2004/06/08/n4/jo/fr/html): Requires spontaneous correction of inaccurate factual presentations (art. 11), protects the presumption of innocence against publicly presenting a person under investigation as guilty before final conviction (arts. 12 to 13), protects honour and reputation (art. 16), defines media liability (art. 21), and grants a free right of reply (*droit de réponse*, art. 36) to any named or implicitly designated person or body.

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
- [Law on Civil Liability for Insult and Defamation, Official Gazette No. 251/2022, arts. 6–10, 12–13 and 26](https://slvesnik.com.mk/Issues/f42e17c5726e4545859991e55606982e.pdf#page=4): It replaced the 2012 law and sets civil liability and defences for insult and defamation, plus remedies including a reply, denial or correction.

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
- [Media and Defamation Act, Chapter 579 (Act XI of 2018, as amended by Legal Notice 175 of 2025), arts. 3 to 7, 11, 15 and 16](https://legislation.mt/eli/cap/579/eng/pdf): Sets civil defamation rules requiring serious reputational harm or serious financial loss for a for-profit body (art. 3(4)), provides defences of substantial truth (art. 4(1)), honest opinion stating its factual basis (art. 4(2) to (4)) within public-figure or public-interest limits (art. 4(5)), and publication on a matter of public interest including impartial dispute reporting (art. 5), weighs pre-publication due diligence and prompt corrections in damages (art. 11), grants a free statutory right of reply for factual misrepresentation within one month (art. 15), and creates liability for knowing or negligent false trade libel damaging a business or property (art. 16).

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
- [Media Law (*Zakon o medijima*, *Službeni list Crne Gore* 54/2024), arts. 4, 38, 45 to 48, 52 and 61 to 65](https://wapi.gov.me/download-preview/cc005aca-4b08-4d6a-b0b5-8d127d2382bc?version=1.0) ([Official Gazette record 54/2024](https://www.sluzbenilist.me/propisi/370152)): Requires journalists to verify the origin, truth and completeness of information with due journalistic care before publication (art. 38), sets civil liability and exemptions for faithful official reports, public-interest quotes or interviews without manifest insult or defamation, and reasonable belief in public interest (arts. 45 to 46), bars identifying anyone as an offender or guilty before a final judgment (art. 47), requires objective court reporting and publication of final acquittals on request (art. 48), limits honour-harming content to true public-interest reporting (art. 52), grants a free right of reply and correction within 30 days (arts. 61 to 65), and requires interpretation in line with the European Convention on Human Rights (art. 4).
- [Law on Obligations (*Zakon o obligacionim odnosima*), arts. 205 to 207 and 210a](https://wapi.gov.me/download-preview/aa9064ee-4c85-4ded-ab20-6b51d78c9514?version=1.0): Imposes liability for material damage caused by injuring honour or knowingly or negligently spreading false statements, exempting an unaware speaker acting in a serious interest (art. 205), and protects honour and reputation as personality rights giving rise to equitable compensation for non-material harm (arts. 206 to 207 and 210a).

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
- **Norway:**
  - [Tort Liability Act (*Lov om skadeserstatning*, LOV-1969-06-13-26), § 3-6 a](https://lovdata.no/dokument/NL/lov/1969-06-13-26/KAPITTEL_3#%C2%A73-6a): Sets civil liability for negligently making a statement liable to harm another person's honour or reputation, and exempts a statement justified on a freedom-of-expression balance weighing adequate factual basis, degree of harm, opportunity to respond, public interest or other good reason, and diligent good faith.
  - [Supreme Court of Norway (*Høyesteretts ankeutvalg*), HR-2025-1005-U (2025-05-30), paras. 21 and 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=4): Confirms that the balance under § 3-6 a follows Supreme Court precedent and European Convention on Human Rights arts. 8 and 10, weighing factual basis, severity, identification of named people and opportunity to respond (the dissent quotes § 3-6 a(2) in para. 37).
- **Sweden:**
  - [Swedish Criminal Code (*Brottsbalk*, SFS 1962:700), ch. 5 §§ 1 to 3](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/#K5P1): Penalises defamation (*förtal*, § 1) and gross defamation (*grovt förtal*, § 2) for pointing someone out as criminal or blameworthy or giving information liable to expose them to others' contempt, exempting a statement only if the speaker had a duty to speak or disclosure was defensible in the circumstances and proves truth or reasonable grounds (§ 1(2)), and penalises direct insult (*förolämpning*, § 3, amended by Lag 2026:1318).
- **Finland:**
  - [Criminal Code of Finland (*Rikoslaki*, 39/1889), ch. 24 §§ 8 to 10 (Finlex official English translation)](https://www.finlex.fi/api/media/statute-foreign-language-translation/893995/mainPdf/main.pdf?timestamp=2025-12-04T06%3A17%3A49.000Z#page=151): Penalises spreading private-life information causing damage or contempt (§ 8), defamation by false information, false insinuation or other disparagement (§ 9), and aggravated defamation (§ 10), while exempting criticism of political, business, public, scientific or artistic activity and public-interest reporting that do not clearly exceed acceptable bounds (§§ 8 to 9).

**Writing rules:**
- Back every reputation-damaging claim with an adequate factual basis before publishing, and name the source. Builds on Teknika rules 1, 4, 5. Adds: Norway's § 3-6 a requires an adequate factual basis and diligent good faith, Sweden's ch. 5 § 1 requires proof of truth or reasonable grounds, and Finland's ch. 24 § 9 penalises false information or insinuations.
- Publish a damaging fact about a named person only when public interest, a duty to speak or another defensible reason justifies naming them. Builds on Teknika rules 1, 3. Adds: Even true statements can breach Swedish *förtal* (ch. 5 § 1) if disclosure is not defensible, Norwegian § 3-6 a weighs public interest in naming individuals, and Finnish ch. 24 § 8 restricts private-life disclosures.
- Give the affected person a fair chance to respond, and report their reply when the source provides one. Builds on Teknika rules 1, 6. Adds: Norwegian § 3-6 a explicitly lists opportunity to respond (*adgang til imøtegåelse*) in its balancing test.
- Never point out a person as criminal or blameworthy without verified grounds and neutral wording. Builds on Teknika rules 4, 6, 7. Adds: Swedish ch. 5 § 1 targets pointing someone out as criminal or blameworthy, and ch. 5 § 3 penalises direct insults.
- Keep criticism of public, political or business activity within factual, measured bounds and avoid personal abuse. Builds on Teknika rules 6, 7. Adds: Finnish ch. 24 § 9 exempts criticism of public activity only when it does not clearly exceed acceptable bounds.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Norway, Sweden or Finland before you publish.

**Checked:** 2026-12-14. Opened Norway's *Skadeserstatningsloven* § 3-6 a on `lovdata.no`, Supreme Court decision HR-2025-1005-U on `domstol.no`, Sweden's *Brottsbalk* ch. 5 §§ 1 to 3 on `riksdagen.se`, and Finland's *Rikoslaki* ch. 24 §§ 8 to 10 (pp. 151 to 152) on `finlex.fi`. Could not open Finland's Act on the Exercise of Freedom of Expression in Mass Media (460/2003, right of reply and correction) at its legacy Finlex PDF URL (HTTP 404).

<!-- section: nb -->

### Klarspråk på bokmål (`nb`)

**Where:** Norway. The edition uses Norwegian Bokmål, one of Norway's two official written standards.

**Law:**
- [Lov om skadeserstatning (skadeserstatningsloven), § 3-6 a](https://lovdata.no/lov/1969-06-13-26/%C2%A73-6a): Sets civil liability for negligently making a statement capable of harming a person's sense of honour or reputation, while paragraph 2 removes liability when the statement is justified under a freedom-of-expression balance weighing factual basis, seriousness of harm, protection of the affected party such as an opportunity to respond, public interest or other good reasons, and due care and good faith.
- [Høyesterett (Supreme Court Appeals Selection Committee), HR-2025-1005-U, para. 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6): Quotes the statutory factors of skadeserstatningsloven § 3-6 a in the dissent and explains that Norwegian courts balance freedom of expression against reputation and honour in light of European Convention on Human Rights articles 8 and 10, citing Rt-2014-152 and Rt-2015-746.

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
- [Lov om skadeserstatning (skadeserstatningsloven), § 3-6 a](https://lovdata.no/lov/1969-06-13-26/%C2%A73-6a): Sets civil liability for negligently making a statement capable of harming a person's sense of honour or reputation, while paragraph 2 removes liability when the statement is justified under a freedom-of-expression balance weighing factual basis, seriousness of harm, protection of the affected party such as an opportunity to respond, public interest or other good reasons, and due care and good faith.
- [Høyesterett (Supreme Court Appeals Selection Committee), HR-2025-1005-U, para. 37](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/juni/hr-2025-1005-u.pdf#page=6): Quotes the statutory factors of skadeserstatningsloven § 3-6 a in the dissent and explains that Norwegian courts balance freedom of expression against reputation and honour in light of European Convention on Human Rights articles 8 and 10, citing Rt-2014-152 and Rt-2015-746.

**Writing rules:**
- Back every claim that could harm a person's reputation with a verifiable, named source that gives a solid factual basis. Builds on Teknika rules 1, 4. Adds: Norwegian civil law weighs whether the statement rests on a sufficient factual basis before finding it justified.
- Keep accusations framed as allegations or suspicion, with the source's full reservations, rather than stating them without qualification. Builds on Teknika rules 4, 5, 6. Adds: Unqualified accusations of serious wrongdoing increase the degree of harm weighed under § 3-6 a.
- Report the affected person's response or denial alongside the accusation whenever the source includes one, and note if they had an opportunity to respond. Builds on Teknika rules 1, 5. Adds: Protection of the affected party through an opportunity to respond (*imøtegåelse*) is an explicit statutory factor.
- Remove judging words and unattributed motives, and state why the matter concerns the public only when the source supports it. Builds on Teknika rules 3, 6, 7. Adds: Good faith, due care and public interest are weighed together against the harm to reputation.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Norway before you publish.

**Checked:** 2026-12-14. Opened Lovdata (skadeserstatningsloven § 3-6 a, in force) and the Supreme Court PDF of HR-2025-1005-U. Could not open regjeringen.no (NOU 2019: 10 returned HTTP 403), so that report is omitted above.

<!-- section: pl -->

### Prosta Polszczyzna (`pl`)

**Where:** Poland, for standard Polish as written in Poland.

**Law:**
- [Criminal Code, Dz.U. 2026 poz. 1342, arts. 212–216](https://api.sejm.gov.pl/eli/acts/DU/2026/1342/text.pdf#page=50): It covers accusations that damage public standing or professional trust, sets different truth rules for public and private accusations, and penalises insult.
- [Civil Code, Dz.U. 2026 poz. 795, arts. 23–24 and 448](https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf): It protects personal rights including honour and provides remedies for unlawful interference.
- [Press Law, Dz.U. 2018 poz. 1914, arts. 12–13 and 31a–33](https://eli.gov.pl/api/acts/DU/2018/1914/text.html): It requires diligence, limits certain reporting on pending proceedings and provides for factual corrections.

**Writing rules:**
- Keep proof of a harmful assertion and record why making it public serves a socially justified interest or concerns the conduct of a public office holder. Builds on Teknika rules 1, 4. Adds: Art. 213 sets an additional condition for public allegations.
- Check the grounds for publishing an accusation about private or family life. Builds on Teknika rules 1, 5. Adds: Art. 213 allows proof of truth only to prevent danger to life or health, or the demoralisation of a minor.
- State the procedural stage without predicting the court's outcome. Builds on Teknika rules 4, 5, 6. Adds: The Press Law restricts opinions on the outcome before the first-instance judgment and limits identifying details.
- Use measured language even if you can prove the underlying fact. Builds on Teknika rules 6, 7. Adds: Art. 214 preserves liability for the insulting form of a true allegation.
- Preserve the original wording and route a factual correction request to the editor on receipt. Builds on Teknika rules 1, 5. Adds: Arts. 31a–33 specify publication deadlines and limits on editing the submitted text.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Poland before you publish.

**Checked:** 2026-12-14. Opened the 2026 Criminal and Civil Code consolidations on the Sejm API and the Press Law consolidation on the official ELI portal.

<!-- section: pt -->

### Português Claro (`pt`)

**Where:** Portugal. The README gives the variety as European Portuguese. Other countries where Portuguese is written have their own laws, which this section does not cover.

**Law:**
- [Código Penal, artigo 180.º (Difamação)](https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1995-34437675-58974763): imputing to another person a fact or a judgement that offends their honour, "mesmo sob a forma de suspeita", is defamation. It is not punishable if the imputation serves legitimate interests and the writer proves it true or had serious grounds to believe it true in good faith. This defence does not cover facts of private and family life. Good faith is excluded when the writer did not meet the duty to inform themselves that the circumstances required.
- [Código Penal, artigo 181.º (Injúria)](https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?artigo_id=109A0180&nid=109&tabela=leis&pagina=1&ficha=1&so_miolo=&nversao=): insulting a person directly, by facts or words, is a crime. For facts, the defences of article 180.º apply.
- [Código Penal, artigo 183.º (Publicidade e calúnia)](https://www.pgdlisboa.pt/leis/lei_mostra_articulado.php?artigo_id=109A0180&nid=109&tabela=leis&pagina=1&ficha=1&so_miolo=&nversao=): the penalties are higher when the offence is spread widely or the writer knew the fact was false. They are higher again through the media.
- [Constituição da República Portuguesa, artigos 26.º, 32.º and 37.º](https://www.parlamento.pt/Legislacao/Paginas/ConstituicaoRepublicaPortuguesa.aspx): everyone has the right to their good name and reputation (26.º). Every accused person is presumed innocent until the conviction is final (32.º, n.º 2). Every person has the right of reply and correction (37.º, n.º 4).
- [Supremo Tribunal de Justiça, acórdão de 17 de setembro de 2009, processo 832/06.6TVLSB.S1](https://www.dgsi.pt/jstj.nsf/954f0ce6ad9dd8b980256b5f003fa814/a2a6364e8eff37418025764700506658), summary points II to IV: a journalist must check the facts reported, "ouvindo as partes com interesses atendíveis". A journalist may report facts that are true, or held true in serious conviction, when the public interest justifies it.

**Writing rules:**
- Write a fact about a person only when you checked it in a source that gives serious grounds to believe it. Builds on Teknika rules 1 and 4. Adds: good faith fails if you did not check what the circumstances required.
- Never suggest a fact as a suspicion or a question. Builds on Teknika rules 4 and 5. Adds: article 180.º covers an imputation made "mesmo sob a forma de suspeita".
- Ask the person or body for their side before you publish, and report it next to the statement. Builds on Teknika rule 1. Adds: the Supreme Court of Justice expects the journalist to hear the parties with relevant interests.
- Leave out facts of a person's private and family life. Builds on Teknika rule 1. Adds: the defence of truth and good faith does not cover these facts.
- Until a final conviction, write the stage of the case ("arguido", "acusado", "condenado em primeira instância"). Builds on Teknika rules 1, 5 and 18. Adds: the Constitution presumes the accused innocent until the conviction is final.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Portugal before you publish.

**Checked:** 2026-12-14. The pages of diariodarepublica.pt need JavaScript and could not be read by an automated request, so the link for article 180.º was found by search and not opened. The text of articles 180.º to 183.º of the Código Penal was read in the consolidated version on pgdlisboa.pt, the site of the Procuradoria-Geral Regional de Lisboa. Its latest version is Lei n.º 53/2026, de 19/08. It lists no change to these articles after Lei n.º 65/98. Opened the Constitution on parlamento.pt and the judgment on dgsi.pt. Not opened: the Lei de Imprensa (Lei n.º 2/99), which sets the right of reply for the press.

<!-- section: oc-provenc-grclass -->

### Provençau Clar (`oc-provenc-grclass`)

**Where:** Provence, France, for Provençal Occitan in classical spelling.

**Law:**
- [Press Freedom Act of 29 July 1881, arts. 13, 29–35 and 55](https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006070722): It defines public defamation and insult, provides a right of reply and limits and sets the procedure for proof of truth.
- [Criminal Code, arts. R621-1 and R621-2](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165410): It also penalises non-public defamation and insult.
- [Civil Code, art. 9-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006419316/2026-09-01): A judge may order measures to stop a person being publicly presented as guilty before conviction for acts under investigation.
- [Court of Cassation, Criminal Chamber, No. 25-81.031, 2026-05-27](https://www.legifrance.gouv.fr/juri/id/JURITEXT000054218132): Under art. 10 of the European Convention on Human Rights, the court first checks for a public-interest debate and sufficient factual basis before assessing good faith.

**Writing rules:**
- Keep the evidence and record what you checked before publishing each damaging fact. Builds on Teknika rules 1, 4. Adds: The evidence must support the specific imputation readers take from the text.
- Record the legitimate purpose of publication and use measured language free of personal attacks. Builds on Teknika rules 3, 6, 7. Adds: French courts assess the purpose, personal animosity, care in the wording and the factual basis for good faith.
- Give the source and stage of criminal proceedings wherever the accusation appears. Builds on Teknika rules 1, 4, 5. Adds: The headline and text must respect the presumption of innocence.
- Check privacy before publishing damaging facts about a person's private life. Builds on Teknika rules 1, 5. Adds: Art. 35 generally bars proof of truth about private life and has a narrow exception concerning sexual offences against minors.
- Record the date of a reply request and send it to the editor promptly. Builds on Teknika rules 1, 5. Adds: Art. 13 sets deadlines for replies in periodical publications.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Opened the three statutes and judgment on Légifrance and the Service Public guide. The Court of Cassation's page did not expose the decision text. Légifrance supplied the judgment.

<!-- section: oc-provenc-grmistr -->

### Prouvençau Clar (`oc-provenc-grmistr`)

**Where:** Provence, France, for Rhône Provençal Occitan in Mistralian spelling.

**Law:**
- [Press Freedom Act of 29 July 1881, arts. 13, 29–35 and 55](https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006070722): It defines public defamation and insult, provides a right of reply and limits and sets the procedure for proof of truth.
- [Criminal Code, arts. R621-1 and R621-2](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165410): It also penalises non-public defamation and insult.
- [Civil Code, art. 9-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006419316/2026-09-01): A judge may order measures to stop a person being publicly presented as guilty before conviction for acts under investigation.
- [Court of Cassation, Criminal Chamber, No. 25-81.031, 2026-05-27](https://www.legifrance.gouv.fr/juri/id/JURITEXT000054218132): Under art. 10 of the European Convention on Human Rights, the court first checks for a public-interest debate and sufficient factual basis before assessing good faith.

**Writing rules:**
- Keep the evidence and record what you checked before publishing each damaging fact. Builds on Teknika rules 1, 4. Adds: The evidence must support the specific imputation readers take from the text.
- Record the legitimate purpose of publication and use measured language free of personal attacks. Builds on Teknika rules 3, 6, 7. Adds: French courts assess the purpose, personal animosity, care in the wording and the factual basis for good faith.
- Give the source and stage of criminal proceedings wherever the accusation appears. Builds on Teknika rules 1, 4, 5. Adds: The headline and text must respect the presumption of innocence.
- Check privacy before publishing damaging facts about a person's private life. Builds on Teknika rules 1, 5. Adds: Art. 35 generally bars proof of truth about private life and has a narrow exception concerning sexual offences against minors.
- Record the date of a reply request and send it to the editor promptly. Builds on Teknika rules 1, 5. Adds: Art. 13 sets deadlines for replies in periodical publications.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in France before you publish.

**Checked:** 2026-12-14. Opened the three statutes and judgment on Légifrance and the Service Public guide. The Court of Cassation's page did not expose the decision text. Légifrance supplied the judgment.

<!-- section: ro -->

### Română Clară (`ro`)

**Where:** Romania. The edition uses standard written Romanian as used in Romania.

**Law:**
- [Law No. 287/2009 (Codul civil, republished), arts. 70, 72, 75, 253 and 257](https://legislatie.just.ro/Public/DetaliiDocument/109884): Protects freedom of expression (art. 70) and prohibits interference with dignity, honour and reputation without consent or outside legal limits (art. 72), permits interferences allowed by law or human rights treaties to which Romania is a party and good-faith exercise of constitutional rights in compliance with those treaties (art. 75), and sets civil remedies for natural persons (art. 253) and by analogy for legal persons (art. 257).
- [European Court of Human Rights (Grand Chamber), Cumpănă and Mazăre v. Romania, no. 33348/96, §§ 100 to 103 and 120 to 122](https://hudoc.echr.coe.int/app/conversion/pdf/?TID=yfdfgcrpmw&filename=001-67816.pdf&id=001-67816&library=ECHR#page=26): Requires a sufficient factual basis for direct accusations against named individuals (§§ 100 to 101), links article 10 protection to acting in good faith to provide accurate and reliable information (§ 102), explains that the criminal sanctions were disproportionate (§§ 120 to 121), and finds a violation of article 10 in § 122.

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
- [Swiss Criminal Code (*Schweizerisches Strafgesetzbuch* / *Code pénal suisse*, SR 311.0, 2026-01-01 German consolidation), arts. 173 to 177](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20260101/de/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20260101-de-pdf-a.pdf#page=84) (informational English translation as of 2024-07-01: [SR 311.0 EN](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/54/757_781_799/20240701/en/pdf-a/fedlex-data-admin-ch-eli-cc-54-757_781_799-20240701-en-pdf-a-1.pdf#page=84)): Penalises making or spreading a reputation-damaging accusation or suspicion (art. 173), exempts an accused who proves truth or substantial grounds for honest belief (art. 173(2)) unless the statement lacks public interest or justified cause and is made mainly to speak ill, especially about private or family life (art. 173(3)), penalises knowing falsehood more severely as wilful defamation (art. 174), and penalises insult (art. 177).
- [Swiss Civil Code (*Schweizerisches Zivilgesetzbuch* / *Code civil suisse*, SR 210, 2026-01-01 English consolidation), arts. 28, 28a and 28g to 28l](https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/24/233_245_233/20260101/en/pdf-a/fedlex-data-admin-ch-eli-cc-24-233_245_233-20260101-en-pdf-a.pdf#page=7): Protects personality rights against unlawful infringement unless justified by consent, overriding private or public interest or law (art. 28), allows injunctions, declarations, published rectifications and damages (art. 28a), and gives any person directly affected by factual reporting in periodic media a free statutory right of reply reaching the same audience (arts. 28g to 28l).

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
- [Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10), Part 1 (ss. 1 to 2 and 5 to 8), Part 2 (ss. 21 to 24) and Part 3 (ss. 28 and 30)](https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf): Sets the Scots law of defamation, requiring publication to a third party and actual or likely serious reputational harm, or serious financial loss for a for-profit body (s. 1), barring public authorities from suing while preserving personal claims by individuals (s. 2), providing defences of truth or substantial truth (s. 5), publication on a matter of public interest including impartial dispute reporting (s. 6), and honest opinion indicating its evidential basis (s. 7), creating statutory malicious publication liability for false factual statements aimed at causing financial loss (Part 2, ss. 21 to 24), and letting courts order publication of a judgment summary or removal of a statement (ss. 28 and 30).
- [The Defamation and Malicious Publication (Scotland) Act 2021 (Commencement and Transitional Provision) Regulations 2022 (SSI 2022/154)](https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf): Brought the Act's substantive provisions into force on 2022-08-08.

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
- [Defamation and Malicious Publication (Scotland) Act 2021 (2021 asp 10), Part 1 (ss. 1 to 2 and 5 to 8), Part 2 (ss. 21 to 24) and Part 3 (ss. 28 and 30)](https://www.legislation.gov.uk/asp/2021/10/pdfs/asp_20210010_en.pdf): Sets the Scots law of defamation, requiring publication to a third party and actual or likely serious reputational harm, or serious financial loss for a for-profit body (s. 1), barring public authorities from suing while preserving personal claims by individuals (s. 2), providing defences of truth or substantial truth (s. 5), publication on a matter of public interest including impartial dispute reporting (s. 6), and honest opinion indicating its evidential basis (s. 7), creating statutory malicious publication liability for false factual statements aimed at causing financial loss (Part 2, ss. 21 to 24), and letting courts order publication of a judgment summary or removal of a statement (ss. 28 and 30).
- [The Defamation and Malicious Publication (Scotland) Act 2021 (Commencement and Transitional Provision) Regulations 2022 (SSI 2022/154)](https://www.legislation.gov.uk/ssi/2022/154/pdfs/ssi_20220154_en.pdf): Brought the Act's substantive provisions into force on 2022-08-08.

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
- [Criminal Code of the Republic of Serbia (*Кривични законик*), arts. 170 to 172](https://www.vrh.sud.rs/sites/default/files/attachments/Krivi%C4%8Dni%20zakonik.pdf#page=57): Repeals criminal defamation (art. 171, deleted in 2012), penalises insult (art. 170) with an exemption for serious criticism in journalism, official duties, science, art or defending a right when wording and circumstances show no intent to disparage (art. 170(4)), and penalises disclosing personal or family matters harmful to honour or reputation (art. 172) unless done in journalism, official duties or protecting legitimate interests with proof of truth or reasonable grounds to believe it true (art. 172(4) to (5)).
- [Supreme Court of Cassation of Serbia (*Врховни касациони суд*), decision Кзз 1262/2022](https://www.vrh.sud.rs/sr/%D0%BA%D0%B7%D0%B7-12622022-%D0%BD%D0%B5%D0%BF%D0%BE%D1%81%D1%82%D0%BE%D1%98%D0%B0%D1%9A%D0%B5-%D0%B5%D0%BB%D0%B5%D0%BC%D0%B5%D0%BD%D0%B0%D1%82%D0%B0-%D0%BA%D1%80%D0%B8%D0%B2%D0%B8%D1%87%D0%BD%D0%BE%D0%B3-%D0%B4%D0%B5%D0%BB%D0%B0): Applies Criminal Code art. 172(4) to (5) to confirm that proving the truth of disclosed personal or family facts is allowed only within the listed lawful duties or interests.

**Writing rules:**
- Remove abusive, mocking or disparaging words about named people, even in sharp criticism. Builds on Teknika rules 6, 7. Adds: Criminal Code art. 170(4) exempts serious criticism from criminal insult only when the manner of expression shows no intent to disparage.
- Leave out details from a person's personal or family life unless a clear journalistic purpose, official duty or legitimate interest requires them. Builds on Teknika rules 1, 3. Adds: Under Criminal Code art. 172(4) to (5), truth cannot even be proved for personal or family disclosures outside those listed grounds.
- Before publishing any justified personal or family detail, verify that it is true or supported by documented reasonable grounds at publication. Builds on Teknika rules 1, 4, 5. Adds: Criminal Code art. 172(4) requires proof of truth or reasonable grounds to believe the statement true.
- Attribute every disputed accusation to its named source and never state an unproved allegation as a fact. Builds on Teknika rules 1, 4, 6. Adds: Repeal of criminal defamation (art. 171) does not remove civil liability or media-law obligations for false statements in Serbia.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Serbia before you publish.

**Checked:** 2026-12-14. Opened the Supreme Court Criminal Code PDF (amendments through 108/2014, with arts. 170 to 172 unamended in 2026) and Supreme Court decision Кзз 1262/2022. Could not open the official text of the Law on Public Information and Media (*Zakon o javnom informisanju i medijima*, Official Gazette 92/2023, amended 51/2025) or the Law on Obligations (`pravno-informacioni-sistem.rs` returned a site shell and the REM PDF returned HTTP 404).

<!-- section: sk -->

### Zrozumiteľná slovenčina (`sk`)

**Where:** Slovakia. The edition uses standard written Slovak as used in Slovakia.

**Law:**
- [Act No. 300/2005 Coll. (Trestný zákon), §§ 15, 17 and 373](https://static.slov-lex.sk/static/SK/ZZ/2005/300/20260818.print.html): Defines criminal defamation (*ohováranie*, § 373) as communicating a false statement capable of seriously damaging a person's standing, employment, business, family relations or causing other serious harm, with higher penalties for public dissemination and requiring intent under §§ 15 and 17 (consolidation effective 2026-08-18, also verified in [the official PDF](https://static.slov-lex.sk/pdf/SK/ZZ/2005/300/ZZ_2005_300_20260818.pdf#page=172)).
- [Act No. 40/1964 Coll. (Občiansky zákonník), §§ 11 to 13, 16 and 19b](https://static.slov-lex.sk/static/SK/ZZ/1964/40/20260101.print.html): Protects natural persons' civic honour, dignity, name and privacy (§§ 11 to 13, 16) and legal persons' good reputation (§ 19b(3)), enabling civil claims to stop unlawful interference, remove its effects and seek satisfaction or damages (consolidation effective 2026-01-01).
- [Act No. 265/2022 Coll. (Zákon o publikáciách), §§ 8 to 10](https://static.slov-lex.sk/static/SK/ZZ/2022/265/20251101.print.html): Gives identifiable natural and legal persons a free right of correction (*právo na opravu*, § 8) for false or incomplete factual assertions harming honour, dignity, privacy or reputation in periodicals, news portals or agency services, and a right to a follow-up notice (*právo na dodatočné oznámenie*, § 9) reporting the final outcome of public-authority proceedings against them (consolidation effective 2025-11-01).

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
- [Criminal Code, KZ-1, arts. 158–162](https://pisrs.si/api/datoteke/integracije/470824327#page=61): It distinguishes insult, knowing falsehood, damaging accusations and private-life disclosures, and specifies when truth or reasonable belief can protect a statement.
- [Media Act, ZMed-1, Official Gazette No. 69/2025, arts. 68–78](https://pisrs.si/api/datoteke/integracije/358528787#page=42): It sets the conditions for the rights to a correction and a reply in the media.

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
- [Constitución Española, artículos 18, 20 and 24](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229): the Constitution guarantees the right to honour (18.1) and the right to communicate truthful information ("información veraz", 20.1.d). These freedoms are limited by the right to honour (20.4). Everyone has the right to the presumption of innocence (24.2).
- [Código Penal, artículos 205 to 207 (De la calumnia)](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a205): calumny is imputing a crime to a person "con conocimiento de su falsedad o temerario desprecio hacia la verdad". The accused is exempt if they prove the crime.
- [Código Penal, artículos 208 to 210 (De la injuria)](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a208): an insult harms a person's dignity. An insult that imputes facts is serious only when made with knowledge of falsity or reckless disregard for the truth. Truth is a defence for facts about public officials in their duties.
- [Código Penal, artículos 211 and 214](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444#a211): calumny and insult through the press or similar media count as public. A retraction before the court lowers the penalty and can be published in the same medium.
- [Ley Orgánica 1/1982, artículo séptimo, apartado 7](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196#aseptimo): the imputation of facts or value judgements that harm a person's dignity is an unlawful intrusion under civil law.
- [Ley Orgánica 2/1984, artículo primero](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7248#aprimero): every person has the right to correct information about facts that concern them and that they consider inaccurate.
- [Tribunal Constitucional, Sentencia 6/1988, de 21 de enero](https://www.boe.es/boe/dias/1988/02/05/pdfs/T00019-00027.pdf), fundamento jurídico 5: truthful information does not mean proven truth. It requires a specific diligence: what is transmitted as facts must be checked first against objective data. The Constitution does not protect a person who communicates "como hechos simples rumores o, peor aún, meras invenciones o insinuaciones insidiosas".

**Writing rules:**
- Check each fact about a person against objective data, such as a document or a record, before you publish. Builds on Teknika rules 1 and 4. Adds: "información veraz" means diligently checked information, not proven truth.
- Never present a rumour, an invention or an insinuation as a fact. If a rumour is the only source, leave the fact out. Builds on Teknika rule 4. Adds: the Constitutional Court excludes rumours presented as facts from protection.
- Never write that a person committed a crime unless a final judgment says so. Write who accuses them and the stage of the case. Builds on Teknika rules 1, 4 and 5. Adds: imputing a crime with reckless disregard for the truth is calumny, and the Constitution guarantees the presumption of innocence.
- Use no value judgements about the person. Builds on Teknika rules 6 and 7. Adds: civil law treats a value judgement that harms a person's dignity as an unlawful intrusion.
- Report the person's correction or reply next to the statement it answers. Builds on Teknika rule 1. Adds: the law gives every person the right to correct inaccurate facts about them.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Spain before you publish.

**Checked:** 2026-12-14. Opened boe.es for the consolidated Constitution, the Código Penal (last update published 2026-04-09), Ley Orgánica 1/1982 and Ley Orgánica 2/1984. Opened Sentencia 6/1988 in the BOE of 1988-02-05. The site of the Tribunal Constitucional was not used.

<!-- section: sv -->

### Klar svenska (`sv`)

**Where:** Sweden, for Swedish as written in Sweden.

**Law:**
- [Criminal Code, SFS 1962:700, ch. 5 §§ 1–5](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/): It covers defamation and insult and requires both a duty or defensible reason to speak and truth or reasonable grounds for the information.
- [Freedom of the Press Act, SFS 1949:105, ch. 7 §§ 3–4 and ch. 8 § 1](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/): It treats defamation and insult as press offences and generally assigns responsibility for periodicals to the designated editor.
- [Fundamental Law on Freedom of Expression, SFS 1991:1469, ch. 4 § 1 and ch. 5 § 1](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/): It applies the press offence rules to covered programmes and technical recordings and provides for an accountable editor.

**Writing rules:**
- Record why it is defensible to publish a damaging fact, or identify the duty to disclose it. Builds on Teknika rules 1, 4. Adds: Proof of truth or reasonable grounds is only one part of the test.
- Keep the sources and checks that establish the fact or show reasonable grounds for it. Builds on Teknika rules 1, 4, 5. Adds: The defence requires the speaker to show that basis.
- Name the authority and state the current stage of any criminal case. Builds on Teknika rules 1, 4, 5. Adds: Check that the headline does not imply guilt beyond the cited source.
- Describe public conduct without a degrading label or personal attack. Builds on Teknika rules 6, 7. Adds: Swedish law treats insult as a distinct offence.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Sweden before you publish.

**Checked:** 2026-12-14. Opened the Criminal Code and both constitutional media statutes on the Riksdag site.

<!-- section: uk -->

### Проста українська (`uk`)

**Where:** Ukraine. The edition uses standard written Ukrainian as used in Ukraine.

**Law:**
- [Civil Code of Ukraine (Цивільний кодекс України), art. 277](https://kln.dn.court.gov.ua/sud0521/inshe/ck13): Gives a natural person the right of reply and the right to demand refutation of disseminated false information that violates their or their family's personal non-property rights, regardless of the publisher's fault (note that paragraph 3 on the archive copy was repealed from 2014-04-19, as confirmed by the Supreme Court review below).
- [Civil Code of Ukraine, art. 302](https://km.dn.court.gov.ua/sud0530/pres-centr/ykykytk/guhlililu): Requires a natural person disseminating information to verify its accuracy, while exempting information obtained from official sources from verification and liability on refutation if the official source is cited.
- [Supreme Court of Ukraine, Civil Cassation Court 2022 case-law review, p. 23](https://supreme.court.gov.ua/userfiles/media/new_folder_for_uploads/supreme/ogliady/2022_11_08_KCS_09_2022_1.pdf#page=23): Confirms that Civil Code art. 277(3), the former presumption that negative information is false, was repealed from 2014-04-19 by Law No. 1170-VII.
- [Supreme Court of Ukraine, Civil Cassation Court summary (2024-07-05)](https://supreme.court.gov.ua/supreme/pres-centr/news/1632655/): States that courts must evaluate a challenged sentence in the context and direction of the whole publication rather than pulling a single sentence out of context.
- [Supreme Court of Ukraine, Commercial Cassation Court summary (case no. 910/14711/24, 2026-02-18)](https://www.supreme.court.gov.ua/press/news/1998629/): Holds that posting a hyperlink alone does not amount to disseminating the entire linked third-party text, limits liability to what the publisher directly reproduces or presents as its own, and requires distinguishing verifiable factual statements from value judgements.

**Writing rules:**
- Verify the accuracy of every factual claim about a person or body before you publish it, and name the exact official source whenever you rely on official public records. Builds on Teknika rules 1, 4. Adds: Civil Code art. 302 imposes a duty to verify accuracy and grants exemption for official-source information only when that official source is cited.
- Keep your wording faithful to the whole context of the source and avoid presenting an isolated sentence that distorts the full picture. Builds on Teknika rules 1, 5. Adds: The Civil Cassation Court assesses challenged factual claims in the context and direction of the entire publication.
- Clearly separate what you state yourself from what a linked third-party source says, and reproduce only verified passages attributed to that source. Builds on Teknika rules 1, 6. Adds: Under case no. 910/14711/24, liability attaches to the specific statements a publisher reproduces or adopts as its own rather than a bare hyperlink.
- Keep factual statements distinct from evaluative wording and avoid judging terms about named people or bodies. Builds on Teknika rules 2, 6, 7. Adds: Ukrainian courts distinguish verifiable factual claims (subject to refutation under art. 277) from value judgements.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in Ukraine before you publish.

**Checked:** 2026-12-14. Opened official court pages for Civil Code arts. 277 and 302 and three Supreme Court of Ukraine publications (2022 review PDF, 2024-07-05 summary, 2026-02-18 summary). Could not open zakon.rada.gov.ua (Civil Code 435-15 and Law on Information 2657-12 returned HTTP 202 JavaScript challenge) or sumy.sm.gov.ua (Law on Information PDF returned HTTP 403), so Law on Information arts. 29 to 31 are omitted above.

<!-- section: cy -->

### Cymraeg Clir (`cy`)

**Where:** United Kingdom (Wales). Welsh is a regional language. Wales forms part of the England and Wales legal jurisdiction, so England and Wales defamation and contempt law applies, alongside Wales-specific statutory privilege for Senedd proceedings.

**Law:**
- [Defamation Act 2013, sections 1, 2, 3, 4 and 17](https://www.legislation.gov.uk/ukpga/2013/26/section/1): Applies to England and Wales (section 17), requires serious harm to reputation or serious financial loss for a for-profit body (section 1), and sets statutory defences of [truth (section 2)](https://www.legislation.gov.uk/ukpga/2013/26/section/2), [honest opinion based on indicated facts (section 3)](https://www.legislation.gov.uk/ukpga/2013/26/section/3) and [publication on a matter of public interest (section 4)](https://www.legislation.gov.uk/ukpga/2013/26/section/4).
- [Government of Wales Act 2006, section 42](https://www.legislation.gov.uk/ukpga/2006/32/section/42): Grants absolute privilege in defamation law to any statement made in Senedd proceedings and any statement published under the authority of the Senedd.
- [Contempt of Court Act 1981, section 2](https://www.legislation.gov.uk/ukpga/1981/49/section/2). Strict liability applies only to public communications during active proceedings that create a substantial risk of seriously impeding or prejudicing justice in those proceedings. [Section 4](https://www.legislation.gov.uk/ukpga/1981/49/section/4) protects certain reports of public proceedings and permits postponement orders.

**Writing rules:**
- Check that the core meaning (imputation) of every factual statement about a named person or profit-making body is substantially true and backed by evidence. Builds on Teknika rules 1, 4, 5. Adds: Under section 2 of the Defamation Act 2013, the defendant bears the burden of proving that the imputation conveyed is substantially true.
- Report both sides accurately and impartially. Builds on Teknika rules 1, 6 and 7. Section 4(3) of the Defamation Act concerns a dispute involving the claimant. For a qualifying account, the court disregards omitted verification of the imputation when assessing reasonable belief in the public interest of publication.
- Keep opinion clearly separate from fact, and state the factual basis on which any quoted opinion rests. Builds on Teknika rules 1, 3, 7. Adds: Section 3 requires an honest opinion to be recognisable as opinion and to indicate the facts it is based on.
- Check the stage of the case and reporting restrictions. Avoid wording that assumes guilt or prejudges the outcome. Builds on Teknika rules 4, 5 and 6. Assess the risk to active proceedings even if you intend no prejudice.
- Clearly identify when a statement comes directly from Senedd proceedings or an official Senedd publication, and do not extend that wording beyond what was said there. Builds on Teknika rules 1, 5. Adds: Absolute privilege under section 42 of the Government of Wales Act 2006 covers Senedd proceedings and Senedd-authorised publications specifically.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the United Kingdom (England and Wales) before you publish.

**Checked:** 2026-12-14. Opened legislation.gov.uk for Defamation Act 2013 sections 1, 2, 3, 4 and 17, Government of Wales Act 2006 section 42, and Contempt of Court Act 1981 sections 2 and 4.

<!-- section: fy -->

### Dúdlik Frysk (`fy`)

**Where:** The Netherlands (written West Frisian as taught in Fryslân, as `README.fy.md` states). Dutch national law applies.

**Law:**
- [Supreme Court of the Netherlands (*Hoge Raad*), ECLI:NL:HR:2023:275 (2023-02-21), para. 3.3.2](https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:HR:2023:275): Reproduces Dutch Criminal Code (*Wetboek van Strafrecht*) art. 261(1) and (3) on defamation (*smaad* and *smaadschrift*), which penalises intentionally harming a person's honour or good name by alleging a specific fact to give it publicity, exempts necessary defence or good-faith belief in both truth and public interest, and holds that good faith is assessed on what the writer knew at publication rather than later documents.
- [District Court of The Hague (*Rechtbank Den Haag*), ECLI:NL:RBDHA:2021:17294 (2021-07-22)](https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:RBDHA:2021:17294): Reproduces Dutch Criminal Code (*Wetboek van Strafrecht*) art. 261(1) and (3) and art. 262(1) on aggravated defamation (*laster*), which penalises committing *smaad* or *smaadschrift* while knowing that the alleged fact is false.

**Writing rules:**
- Hold documented proof of every damaging factual claim before you publish, never relying on evidence found later. Builds on Teknika rules 1, 4, 5. Adds: In ECLI:NL:HR:2023:275, the Supreme Court held that good faith under art. 261(3) Sr is judged at the time of publication, so later documents do not establish it.
- Publish a reputation-damaging allegation only when you have good-faith grounds both that it is true and that the public interest requires stating it. Builds on Teknika rules 1, 3, 4. Adds: Art. 261(3) Sr requires both good-faith belief in truth and public-interest necessity.
- Never publish or repeat a damaging factual claim you know is false. Builds on Teknika rules 1, 4. Adds: Art. 262(1) Sr penalises knowing falsehood as *laster* with higher penalties than *smaad*.
- Use neutral, non-abusive wording about named people and legal entities, and attribute disputed claims to their named source. Builds on Teknika rules 1, 6, 7. Adds: Dutch defamation law protects both individuals and legal entities (as in ECLI:NL:HR:2023:275) against intentional attacks on honour or good name.

**Limits:** These rules support a legal defence. They are not a defence on their own. Ask a lawyer in the Netherlands before you publish.

**Checked:** 2026-12-14. Opened both official Rechtspraak XML decisions (`ECLI:NL:HR:2023:275` and `ECLI:NL:RBDHA:2021:17294`) on `data.rechtspraak.nl`. Could not open `wetten.overheid.nl` (`BWBR0001854` for *Wetboek van Strafrecht* arts. 261, 262, 266 and 267, and `BWBR0005289` for *Burgerlijk Wetboek* Book 6 arts. 162 and 167) because the portal presented an Anubis proof-of-work challenge.
