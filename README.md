<div align="center">

# ⚖️ Legal Super-Skill — Spain (España)

**A Claude skill for legal work under Spanish and EU law**
*Contracts · NDAs · RGPD + LOPDGDD · AEPD practice · Compliance · Spanish templates*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-D97757)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Spanish law](https://img.shields.io/badge/Derecho-espa%C3%B1ol%20%2B%20UE-C60B1E)](#what-it-covers)
[![Open points](https://img.shields.io/github/issues/tsu007/legal-spain-super-skill/verificar?label=points%20to%20verify&color=FBCA04)](https://github.com/tsu007/legal-spain-super-skill/issues?q=is%3Aissue+is%3Aopen+label%3Averificar)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

**English** · [Español](README.es.md) · 🌐 [Website](https://tsu007.github.io/legal-spain-super-skill/)

</div>

> **This is not legal advice.** The skill produces drafts for review by an *abogado colegiado*. Spanish law changes often: always check the consolidated text on [BOE](https://www.boe.es/buscar/legislacion.php) before relying on any citation.

## Contents

- [Why this skill](#why-this-skill)
- [What it covers](#what-it-covers)
- [Install](#install)
- [Example prompts](#example-prompts)
- [Example outputs](#example-outputs)
- [Help wanted](#help-wanted-corrections-comments-and-collaboration)
- [Credits and licence](#credits-and-licence)

## Why this skill

Most legal AI prompts and skills assume US law. Applied to a Spanish contract, they suggest "consequential damages" exclusions, "work for hire" clauses, jury waivers or a US-style litigation hold, none of which work under Spanish law. This skill sets **Spanish and EU law as the default** and tells Claude what to use instead:

| US concept | What the skill uses for Spain |
|---|---|
| Consequential damages | *Daño emergente* and *lucro cesante* (art. 1106 CC); no exclusion of *dolo* (art. 1102 CC) |
| Work for hire | Written assignment of exploitation rights under the LPI (arts. 43, 45, 51, 97) |
| Attorney-client privilege | *Secreto profesional*, with the *Akzo Nobel* limit for in-house counsel |
| Subpoena / litigation hold | Court or administrative orders (*requerimientos*) and a preservation notice that respects employees' digital rights |
| "Delete on request" | Erasure with *bloqueo* (art. 32 LOPDGDD) |
| File suit directly | A MASC attempt first (LO 1/2025) |

## What it covers

- **Contracts:** review and redlining under the Código Civil and Código de Comercio, with mandatory rules (art. 1102 CC, Ley 3/2004, art. 156 TRLC, LPI arts. 43–45, Ley 12/1992), MASC before litigation (LO 1/2025) and Spanish model clauses
- **NDAs:** GREEN / YELLOW / RED triage under Ley 1/2019 de Secretos Empresariales
- **Data protection:** RGPD + LOPDGDD and AEPD practice: data subject rights with *bloqueo*, DPO duties, breach notification, LSSI and cookies, workplace digital rights
- **Compliance:** whistleblowing (Ley 2/2023), criminal compliance (art. 31 bis CP), AML, equality, DORA, NIS2, Data Act, AI Act
- **Risk assessment, meeting briefings, internal communications**, and Spanish-language templates for data subjects, counterparties and authorities

The main text is in English. Templates and model clauses are in Spanish. A Spanish translation of the whole skill, for reading and review, is in [`docs/SKILL.es.md`](docs/SKILL.es.md) and on the [website](https://tsu007.github.io/legal-spain-super-skill/es/skill/); `SKILL.md` prevails if they differ.

## Install

**Claude Code, as a plugin** (recommended). In a Claude Code session:

```text
/plugin marketplace add tsu007/legal-spain-super-skill
/plugin install legal-spain-super-skill@legal-spain-super-skill
```

To update later: `/plugin marketplace update legal-spain-super-skill`.

**Claude Code, as a plain skill** (all projects):

```bash
mkdir -p ~/.claude/skills/legal-spain-super-skill
curl -L -o ~/.claude/skills/legal-spain-super-skill/SKILL.md https://raw.githubusercontent.com/tsu007/legal-spain-super-skill/main/SKILL.md
```

**One project only:** put the file at `.claude/skills/legal-spain-super-skill/SKILL.md` inside the project.

**Claude.ai:** download [`SKILL.md`](SKILL.md), put it in a folder named `legal-spain-super-skill`, zip the folder and upload it as a custom skill in Claude.ai's settings.

Claude loads the skill on its own when a request involves Spanish legal work, or you can ask for it by name.

## Example prompts

- "Revisa este contrato SaaS desde el lado del cliente y propón redlines." / "Review this SaaS contract from the customer side and propose redlines."
- "Clasifica este NDA en verde, amarillo o rojo."
- "Un cliente pide la supresión de sus datos. Prepara la respuesta con bloqueo."
- "We had a ransomware incident this morning. What do we notify, to whom, and by when?"
- "Prepara la nota para la reunión con la AEPD del jueves."
- "Evalúa el riesgo de no tener canal de denuncias con 60 empleados."

## Example outputs

The [`examples/`](examples/) folder shows what the skill produces, using fictional companies. They are also on the [website](https://tsu007.github.io/legal-spain-super-skill/#examples). Spanish versions are in [`examples/es/`](examples/es/).

- [SaaS contract review](examples/contract-review.md): customer side, three Tier 1 redlines in Spanish and next steps
- [NDA triage](examples/nda-triage.md): a counterparty NDA classified RED, with the reasons and redlines
- [Ransomware incident](examples/breach-response.md): what to notify, to whom and by when
- [Erasure request with bloqueo](examples/erasure-request.md): intake log, deadline calculation and the response letter
- [Risk memo](examples/risk-memo.md): no whistleblowing channel with 60 employees

## Help wanted: corrections, comments and collaboration

This skill gets better with review from people who practise Spanish law. All kinds of help are welcome:

- **Corrections:** a wrong article number, an outdated rule, a deadline that has changed. [Open a correction](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=correction.yml).
- **Suggestions:** missing topics, better templates, sector-specific rules (health, finance, public sector, foral law). [Open a suggestion](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=suggestion.yml).
- **Pull requests:** direct edits to `SKILL.md`. See [CONTRIBUTING.md](CONTRIBUTING.md).
- **Questions and ideas:** use [Discussions](https://github.com/tsu007/legal-spain-super-skill/discussions).

Every correction needs a **primary source**: BOE, EUR-Lex, CENDOJ, CURIA or the AEPD. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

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

Based on `legal-super-skill` v1.0 by [get-zeked](https://github.com/get-zeked) (MIT), rewritten for Spanish and EU law. Released under the [MIT licence](LICENSE). Changes are listed in the [CHANGELOG](CHANGELOG.md). To cite it, use the "Cite this repository" button ([CITATION.cff](CITATION.cff)).
