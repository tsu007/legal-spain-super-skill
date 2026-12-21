# Legal Super-Skill — Spain (España)

A [Claude](https://claude.com) skill for in-house legal teams and lawyers working under **Spanish and EU law**.

*Skill para Claude orientada a asesorías jurídicas y abogados que trabajan con Derecho español y de la UE. Se aceptan correcciones y comentarios en español o en inglés.*

> **This is not legal advice.** The skill produces drafts for review by an *abogado colegiado*. Spanish law changes often: always check the consolidated text on [BOE](https://www.boe.es/buscar/legislacion.php) before relying on any citation.

## What it covers

- **Contracts:** review and redlining under the Código Civil and Código de Comercio, with mandatory rules (art. 1102 CC, Ley 3/2004, art. 156 TRLC, LPI arts. 43–45, Ley 12/1992), MASC before litigation (LO 1/2025) and Spanish model clauses
- **NDAs:** GREEN / YELLOW / RED triage under Ley 1/2019 de Secretos Empresariales
- **Data protection:** RGPD + LOPDGDD and AEPD practice: data subject rights with *bloqueo*, DPO duties, breach notification, LSSI and cookies, workplace digital rights
- **Compliance:** whistleblowing (Ley 2/2023), criminal compliance (art. 31 bis CP), AML, equality, DORA, NIS2, Data Act, AI Act
- **Risk assessment, meeting briefings, internal communications**, and Spanish-language templates for data subjects, counterparties and authorities

The main text is in English. Templates and model clauses are in Spanish.

## Install

Copy `SKILL.md` into a folder named `legal-spain-super-skill` in your Claude skills directory:

```bash
mkdir -p ~/.claude/skills/legal-spain-super-skill
curl -L -o ~/.claude/skills/legal-spain-super-skill/SKILL.md https://raw.githubusercontent.com/tsu007/legal-spain-super-skill/main/SKILL.md
```

To use it in a single project instead, put it in `.claude/skills/legal-spain-super-skill/SKILL.md` inside the project. For Claude.ai, upload the folder as a skill in your settings.

## Help wanted: corrections, comments and collaboration

This skill gets better with review from people who practise Spanish law. All kinds of help are welcome:

- **Corrections:** a wrong article number, an outdated rule, a deadline that has changed. [Open a correction](../../issues/new?template=correction.yml).
- **Suggestions:** missing topics, better templates, sector-specific rules (health, finance, public sector, foral law). [Open a suggestion](../../issues/new?template=suggestion.yml).
- **Pull requests:** direct edits to `SKILL.md`. See [CONTRIBUTING.md](CONTRIBUTING.md).

Every correction needs a **primary source**: BOE, EUR-Lex, CENDOJ, CURIA or the AEPD.

### Open points to verify

These items were changing when the skill was written and are marked **[verificar]** in `SKILL.md`. Each one has its own issue: comment there with what you find. Confirming any of them is a good first contribution:

- [ ] Raising the minors' consent age from 14 to 16 (art. 7 LOPDGDD reform) ([#1](https://github.com/tsu007/legal-spain-super-skill/issues/1))
- [ ] Scope of the exceptions to the MASC requirement (LO 1/2025) ([#2](https://github.com/tsu007/legal-spain-super-skill/issues/2))
- [ ] Judicial non-working days from 24 December to 6 January after LO 1/2025 ([#3](https://github.com/tsu007/legal-spain-super-skill/issues/3))
- [ ] Timetable for mandatory B2B e-invoicing (Ley 18/2022 "Crea y Crece") ([#4](https://github.com/tsu007/legal-spain-super-skill/issues/4))
- [ ] Spanish NIS2 transposition law, and whether RDL 12/2018 still applies ([#5](https://github.com/tsu007/legal-spain-super-skill/issues/5))
- [ ] AI Act high-risk deadlines and the EU "Digital Omnibus" proposal ([#6](https://github.com/tsu007/legal-spain-super-skill/issues/6))
- [ ] DORA incident reporting deadlines (RTS/ITS) ([#7](https://github.com/tsu007/legal-spain-super-skill/issues/7))
- [ ] Spanish transposition of the EU Pay Transparency Directive (2023/970) ([#8](https://github.com/tsu007/legal-spain-super-skill/issues/8))
- [ ] EU–US Data Privacy Framework: appeal against *Latombe* (T-553/23) ([#9](https://github.com/tsu007/legal-spain-super-skill/issues/9))
- [ ] New SCCs for importers already subject to the RGPD (art. 3.2) ([#10](https://github.com/tsu007/legal-spain-super-skill/issues/10))
- [ ] UK adequacy decision renewal after the Data (Use and Access) Act 2025 ([#11](https://github.com/tsu007/legal-spain-super-skill/issues/11))
- [ ] Foreign investment screening thresholds (art. 7 bis Ley 19/2003) ([#12](https://github.com/tsu007/legal-spain-super-skill/issues/12))
- [ ] Mexico's new LFPDPPP (2025) and Chile's Ley 21.719 start date ([#13](https://github.com/tsu007/legal-spain-super-skill/issues/13))
- [ ] Website of the Autoridad Independiente de Protección del Informante ([#14](https://github.com/tsu007/legal-spain-super-skill/issues/14))

## Credits and licence

Based on `legal-super-skill` v1.0 by [get-zeked](https://github.com/get-zeked) (MIT), rewritten for Spanish and EU law. Released under the [MIT licence](LICENSE).
