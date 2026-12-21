# Changelog

All notable changes to this skill are listed here. Dates are in YYYY-MM-DD format.

## [Unreleased]

### Added
- Claude Code plugin and marketplace manifests (`.claude-plugin/`), so the skill installs with `/plugin install`.
- Documentation website on GitHub Pages, built from `SKILL.md` and `examples/` by `scripts/build_site.py`.
- Three new examples: SaaS contract review, ransomware incident response, whistleblowing risk memo.
- Monthly link check workflow that opens an issue for broken links.
- Discussion forms for ideas and questions.
- Spanish versions of the five examples (`examples/es/`), published on the Spanish site.
- Full Spanish translation of `SKILL.md` for reading and review (`docs/SKILL.es.md`), published at `/es/skill/` on the site. `SKILL.md` remains the file Claude loads and prevails if they differ.

### Changed
- Spanish README and Spanish site rewritten to use Spanish legal terms instead of English ones (for example, *propuestas de redacción* instead of "redlines", *acuerdo de confidencialidad* instead of "NDA", *cumplimiento normativo* instead of "compliance"); US concepts are named in Spanish, with the English term in brackets.
- English words removed from the Spanish templates in `SKILL.md`: *Propuestas de redacción* (was "Redlines"), *Clasificación de acuerdo de confidencialidad* (was "Triaje de NDA"), *Redacción propuesta*, *Cauce recomendado*, *Pregunta frecuente*, *guía de negociación* (was "playbook"), and the file naming convention for confidentiality agreements.
- Website: lists now render correctly and long template lines wrap on small screens.
- Authority websites in Appendix B are now links; APDCAT address corrected to apdcat.gencat.cat.

## [2.0-es] — 2026-12-21

First release of the Spanish adaptation, based on `legal-super-skill` v1.0 by get-zeked.

### Changed
- Spanish and EU law set as the default framework.
- US concepts replaced with Spanish equivalents: consequential damages, work for hire, attorney-client privilege, litigation hold, subpoena, jury and class action waivers, attorneys' fees.
- RGPD response deadline corrected to one month (+2 months), instead of "30 days (+60)".
- Risk matrix: a correction rule makes any Severity 5 or criminal exposure risk at least ORANGE.
- Vendor-specific tool references replaced with official Spanish and EU sources.

### Added
- LOPDGDD and AEPD practice: bloqueo, Spanish DPO list, minors at 14, repeated access, video surveillance, LSSI and cookies, Robinson list, workplace digital rights.
- Contract rules: art. 1102 CC, cláusula penal, LPI assignment rules, Ley 3/2004, art. 156 TRLC, Ley 12/1992, MASC (LO 1/2025), DORA, Data Act, AI Act.
- NDA triage under Ley 1/2019 de Secretos Empresariales.
- Compliance: Ley 2/2023 whistleblowing, art. 31 bis CP, AML, equality, NIS2.
- Spanish-language templates and model clauses.
- Spanish/English glossary and a table of Spanish authorities.
