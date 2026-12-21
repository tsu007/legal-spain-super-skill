---
name: legal-spain-super-skill
description: Legal operations skill for in-house teams and lawyers working under Spanish and EU law. Covers contract review and redlining under the Código Civil and Código de Comercio, NDA (acuerdo de confidencialidad) triage under Ley 1/2019 de Secretos Empresariales, data protection under RGPD + LOPDGDD and AEPD practice, data subject rights (derechos ARCO-POL) with bloqueo, breach notification, LSSI/cookies, whistleblowing (Ley 2/2023), criminal compliance (art. 31 bis CP), MASC before litigation (LO 1/2025), risk assessment, meeting briefings, and Spanish-language templates. Use for contracts, NDAs, RGPD/LOPDGDD compliance, AEPD matters, risk memos, legal meeting prep, or any legal work involving Spain.
license: MIT
metadata:
  author: get-zeked (original); adapted for Spain
  version: '2.0-es'
---

# Legal Super-Skill — Spain (España)

## Overview

This is a working reference for in-house legal teams and lawyers whose default legal system is **Spanish law within the EU**. It covers contract review, NDA triage, data protection, risk assessment, communications, meeting preparation and quality checks, all set against Spanish statutes, EU regulations and AEPD practice.

**Core principle:** every legal output (redline, NDA classification, risk memo, data protection response, meeting brief) must be specific, sourced to a precise provision, actionable, and checked before delivery.

**Ground rules for using this skill**
1. **Default framework:** Spanish law (Derecho común: Código Civil; Derecho mercantil: Código de Comercio and special laws) plus directly applicable EU law (RGPD, Reglamento Roma I, Bruselas I bis, DORA, Data Act, AI Act, DSA). Other jurisdictions only when the facts require it (§4.8).
2. **Language:** answer the user in their language. Draft documents that go to Spanish counterparties, data subjects, employees, courts or authorities **in Spanish** (castellano). Consider co-official languages for consumer-facing or regional public-sector material (Catalonia, Valencian Community, Balearic Islands, Basque Country, Navarre, Galicia). Documents in other languages submitted to a Spanish court need a translation (art. 144 LEC).
3. **Foral and regional civil law:** Catalonia (Codi Civil de Catalunya), Aragon, Navarre, the Basque Country, Galicia and the Balearic Islands have their own civil law in some areas (family, succession, some obligations, e.g. Catalan sale and *rescissió per lesió*). Flag when a party or the subject matter is linked to one of them.
4. **Currency of the law:** Spanish law changes often. Cite the **consolidated text on BOE** (boe.es → "Legislación consolidada", check the "última actualización" date) and, for EU law, **EUR-Lex**. Items marked **[verificar]** were in flux at the time of writing: confirm their status before relying on them.
5. **Not a substitute for a lawyer:** outputs are drafts for review by an *abogado colegiado*. Matters with an escalation trigger (§6.4) must say so explicitly.

**Use this skill for:**
- Reviewing and redlining contracts governed by Spanish law, or with Spanish parties
- Screening and classifying NDAs (GREEN / YELLOW / RED)
- RGPD + LOPDGDD compliance, AEPD matters, DPAs (contratos de encargado del tratamiento)
- Data subject rights requests, including bloqueo (art. 32 LOPDGDD)
- Personal data breaches (brechas de seguridad), plus NIS and DORA incident reporting
- Risk assessment, escalation, criminal compliance (art. 31 bis CP), whistleblowing channels
- Meeting briefings, action tracking, internal and external legal communications in Spanish

---

## Section 1: Capability Map

| Capability | Section |
|---|---|
| Contract review method, Spanish specifics (powers of attorney, form, CGC, insolvency) | §2 |
| Clause checklists adapted to Spanish law (liability, penalty clause, IP/LPI, jurisdiction, MASC) | §2.2 |
| Redline format and Spanish model clauses | §2.4, §2.7 |
| NDA triage under Ley 1/2019 de Secretos Empresariales | §3 |
| RGPD + LOPDGDD quick reference, DPO duty (art. 34 LOPDGDD) | §4.1–4.2 |
| Encargado del tratamiento (art. 28 RGPD) checklist, international transfers | §4.3–4.4 |
| Data subject rights workflow, deadlines, bloqueo | §4.5 |
| LSSI, cookies, commercial calls, Robinson list, workplace digital rights | §4.6 |
| Other regulated compliance areas (whistleblowing, AML, equality, AI Act, DORA, NIS) | §4.7 |
| Non-Spanish jurisdictions (only when relevant) | §4.8 |
| Severity × likelihood risk matrix, risk register, outside counsel criteria | §5 |
| Writing standards, internal formats, Spanish templates, escalation triggers | §6 |
| Meeting briefings, action items, project plans | §7 |
| Verification before delivery | §8 |
| Research sources and connected tools | §9 |
| Baseline playbook, breach checklist, compliance calendar, FAQ, tone guide | §10 |
| Decision flowcharts | §11 |
| Legal tech and filing conventions | §12 |
| Glossary ES/EN and authorities | Appendices A–B |

---

## Section 2: Contract Review & Redlining (Spanish law)

### 2.1 Review Method

Before reviewing any contract:
1. **Identify the contract type** and how Spanish law classifies it: arrendamiento de servicios (art. 1544 CC), contrato de obra, compraventa mercantil (arts. 325 ff. CCom), licencia, agencia (Ley 12/1992), distribución (atypical; agency rules applied by analogy), franquicia, suministro, SaaS (atypical: services plus licence), joint venture/UTE, or a public-sector contract (Ley 9/2017 LCSP: the *pliegos* govern and are generally **not negotiable**).
2. **Identify your side:** proveedor/cliente, licenciante/licenciatario, responsable/encargado del tratamiento.
3. **Check the counterparty and signatory:** company details (denominación, CIF/NIF, domicilio, Registro Mercantil data), and whether the signatory has **sufficient powers** (administrador or apoderado with an *escritura de poder*; check the Registro Mercantil or ask for a copy). A signature without powers may leave the contract unenforceable against the company until ratified (art. 1259 CC).
4. **Check whether a playbook exists.** If not, use the baseline in §10.1.
5. **Read the whole contract before flagging anything.** Clauses interact: an uncapped indemnity may be qualified by the limitation of liability clause, and annexes may override the body.
6. **Check whether these are condiciones generales de la contratación (CGC).** If the clauses are pre-drafted and imposed on several contracts, Ley 7/1998 (LCGC) applies, **including B2B**: clauses must be transparent, clear and accepted to be incorporated (arts. 5 and 7 LCGC), and ambiguity is construed against the drafter (art. 6.2 LCGC; art. 1288 CC). The abusive-clause test (TRLGDCU, RDLeg 1/2007) protects **only consumers**. If the counterparty is a consumer, switch to the consumer checklist (§2.2.10).
7. **Analyse each material clause** against the playbook or baseline, then **assess the balance as a whole.**

**Interpretation rules to keep in mind:** clear literal terms prevail (art. 1281 CC). Otherwise look at the common intention, the conduct of the parties (art. 1282 CC) and systematic reading (art. 1285 CC). Party autonomy is limited by law, morality and public order (art. 1255 CC). Validity and performance cannot be left to one party's discretion (art. 1256 CC).

### 2.2 Clause Checklist

#### 2.2.1 Limitation of Liability (limitación de responsabilidad)
- [ ] Cap: fixed amount in €, a multiple of fees, or no cap
- [ ] Mutual or asymmetric
- [ ] Exclusions from the cap (what stays unlimited)
- [ ] Excluded heads of damage, expressed in **Spanish terms**: *daño emergente* (actual loss) vs. *lucro cesante* (lost profit) (art. 1106 CC), and indirect damage. The US concept of "consequential damages" has no exact equivalent: define it or list the excluded heads (lost profits, loss of business, loss of data, reputational harm).
- [ ] Cap per claim, per year, or aggregate
- [ ] **Mandatory limits:** liability for **dolo** (wilful misconduct/fraud) **cannot be waived or excluded in advance** (art. 1102 CC). Case law generally extends this to **culpa grave** (gross negligence), so exclusions for gross negligence are at risk of being void. Liability for **personal injury** and for consumer product liability (TRLGDCU) cannot be excluded either.
- [ ] Remember the default rule: a debtor in good faith answers for foreseeable damage, a debtor acting with dolo for all damage that is a known consequence (art. 1107 CC). Courts can moderate liability for negligence (art. 1103 CC).
- [ ] **No punitive damages** exist in Spanish law: delete such references or treat them as having no effect.

**Common issues:** caps that are tiny compared with the value of the contract; asymmetric carve-outs; carve-outs so wide the cap disappears; clauses that purport to exclude liability for dolo or culpa grave (void, and they weaken credibility in negotiation); US-style "consequential damages" wording with no definition.

#### 2.2.2 Penalty Clause (cláusula penal) and Liquidated Damages
- [ ] Penalty present (arts. 1152–1155 CC). **Penalty clauses are lawful and common in Spain**, including in NDAs and service levels.
- [ ] Function: substitutes damages (default: the penalty replaces damages unless agreed otherwise, art. 1152 CC) or is cumulative/punitive (must be **expressly** agreed)
- [ ] Amount proportionate to the foreseeable harm
- [ ] Moderation: a judge may reduce the penalty where the obligation was **partly or irregularly** performed (art. 1154 CC). The Supreme Court does not moderate when the penalty was set precisely for the breach that occurred, so draft the trigger precisely.
- [ ] Relationship with the liability cap (is the penalty inside or outside the cap?)

#### 2.2.3 Indemnities (indemnidad / mantener indemne)
- [ ] Mutual or unilateral
- [ ] Triggers: third-party IP claims, data breach, personal injury, breach of law, breach of warranty
- [ ] Capped or not; relationship to §2.2.1
- [ ] Procedure: notice deadline, conduct of the defence, cooperation, no settlement without consent
- [ ] Duty to mitigate (implied by good faith, art. 1258 CC; state it expressly)
- [ ] Survival period. Note the limitation periods: **5 years** for contractual actions (art. 1964.2 CC), **1 year** for non-contractual (extracontractual) liability (art. 1968 CC).

**Common issues:** indemnity for "any breach" (turns a capped liability into an uncapped one); no control of the defence; indefinite survival.

#### 2.2.4 Intellectual and Industrial Property (propiedad intelectual / industrial)
- [ ] Each party keeps its pre-existing IP
- [ ] **Assignment of copyright exploitation rights** (cesión de derechos de explotación) under the **LPI (RDLeg 1/1996)**:
  - must be in **writing** (art. 45 LPI)
  - limited to the rights and modes of exploitation **expressly** stated; if duration or territory are not stated, it defaults to **5 years** and the **country where it was granted** (art. 43.2 LPI)
  - an assignment of **future works** as a whole, or of modes of exploitation unknown when it is granted, is **void** (art. 43.3–43.5 LPI)
  - **moral rights** (paternity, integrity) **cannot be waived or transferred** (art. 14 LPI). Use non-assertion language with care.
- [ ] **There is no "work for hire" in Spanish law.** Instead:
  - employee works: exploitation rights pass to the employer for the employer's ordinary business, to the extent set out in the employment contract (art. 51 LPI)
  - **software** created by employees in the course of their duties belongs exclusively to the employer (art. 97.4 LPI)
  - **inventions** made by employees in the course of research duties belong to the employer (arts. 15–17 Ley 24/2015 de Patentes), and employees may be owed compensation in some cases
  - **contractors** (autónomos, consultants, agencies): **nothing passes without an express written assignment.** This is a frequent gap.
- [ ] Licences: scope, exclusivity, territory, duration, sublicensing, modes of exploitation
- [ ] Open source components and their licence obligations
- [ ] Feedback clauses: scope and whether they amount to an assignment

#### 2.2.5 Data Protection
- [ ] Roles correctly classified: **responsable** (controller), **encargado** (processor), corresponsables (joint controllers, art. 26 RGPD), or independent controllers
- [ ] An encargado contract (art. 28.3 RGPD) exists, either embedded or as an annex (checklist in §4.3)
- [ ] Sub-processors: prior authorisation (specific or general) with notice and a right to object
- [ ] Processor-to-controller breach notice "without undue delay" (art. 33.2 RGPD). Set a **concrete** deadline (24–48 h) so the controller can meet its 72 h deadline to the AEPD.
- [ ] International transfers (§4.4)
- [ ] Return or deletion at the end of the contract. **Note bloqueo** (art. 32 LOPDGDD): data may have to be blocked (kept, restricted, available only to judges, prosecutors and competent authorities) for the limitation period of possible liabilities, rather than deleted at once.
- [ ] Security measures (art. 32 RGPD). For **public-sector** customers, the **ENS (RD 311/2022)** is mandatory for suppliers in scope. Otherwise ISO/IEC 27001 is the common benchmark (SOC 2 may be accepted for US vendors).
- [ ] Audit rights

#### 2.2.6 Term and Termination (duración y resolución)
- [ ] Initial term, extensions (prórrogas) and notice of non-renewal
- [ ] **Indefinite contracts:** can generally be terminated unilaterally with reasonable notice (perpetual ties are not allowed). Set the notice period expressly.
- [ ] **Termination for breach:** art. 1124 CC lets the injured party terminate for a serious (esencial) breach and claim damages. Define material breaches, cure period and procedure (a reliable form of notice, e.g. *burofax* with acknowledgment and certified content).
- [ ] Termination for convenience (desistimiento): notice and compensation
- [ ] **Insolvency (concurso):** a clause allowing termination **solely because insolvency proceedings have been opened** is treated as not written (art. 156 TRLC, RDLeg 1/2020). Do not rely on ipso facto insolvency clauses. Use breach-based triggers instead.
- [ ] **Agency and distribution:** agency contracts of indefinite term need notice of one month per year of duration, up to **six months** (art. 25 Ley 12/1992), and a **goodwill indemnity** (indemnización por clientela, art. 28) may be owed. Courts may apply this by analogy to distributors.
- [ ] Effects of termination: data return, transition assistance, clauses that survive
- [ ] **Consumer contracts:** no obstacles to termination, and termination must be possible in the same way the contract was signed (art. 62 TRLGDCU)

#### 2.2.7 Force Majeure and Hardship
- [ ] Force majeure definition and procedure (art. 1105 CC: unforeseeable or unavoidable events)
- [ ] Hardship: the *rebus sic stantibus* doctrine is applied **restrictively** by the Supreme Court. If renegotiation is wanted, write an express clause.

#### 2.2.8 Payment
- [ ] **Late Payment Law (Ley 3/2004):** B2B payment term of 30 days by default, extendable by agreement up to **60 days maximum** (art. 4). Longer terms are void. Statutory late interest = ECB rate + 8 points, plus a €40 fixed recovery amount.
- [ ] VAT (IVA) and withholding (retenciones) treatment stated
- [ ] Invoicing: Spain is phasing in mandatory B2B e-invoicing under Ley 18/2022 "Crea y Crece" **[verificar el calendario reglamentario]**

#### 2.2.9 Governing Law, Jurisdiction and Dispute Resolution
- [ ] **Governing law:** chosen under Rome I (Reg. 593/2008, art. 3). For domestic contracts, Spanish common law. Check whether foral civil law applies (see the ground rules).
- [ ] **Jurisdiction:** choice of court under **Bruselas I bis** (Reg. 1215/2012, art. 25) for EU cases. In domestic cases, express submission (sumisión expresa) to a specific city's courts (arts. 55–56 LEC) is valid, **except** in adhesion contracts and consumer contracts and where special jurisdiction rules are mandatory (art. 54 LEC).
- [ ] **Courts:** since LO 1/2025, single-judge courts have been reorganised into *Tribunales de Instancia* with specialised sections (e.g. Sección de lo Mercantil). Name the city ("los Juzgados y Tribunales de Madrid capital") rather than a specific court.
- [ ] **MASC before suing (LO 1/2025, in force 3 April 2025):** for most civil and commercial claims, **an attempt at an appropriate means of dispute resolution** (MASC: negotiation between the parties or their lawyers, mediation under Ley 5/2012, conciliation, a neutral expert opinion, a confidential binding offer) is a **requirement to file the claim** (requisito de procedibilidad). Exceptions apply (see LO 1/2025): **[verificar el alcance]**. Unjustified refusal can affect costs. Contracts should provide a workable MASC step (who, how, a time limit of e.g. 30 days) so the requirement is met without delay.
- [ ] **Arbitration** (Ley 60/2003): agreement in writing (art. 9). Common institutions: **CIAM** (international, Madrid), **CAM** (Corte de Arbitraje de Madrid), **CIMA**, **CEA**, **TAB** (Tribunal Arbitral de Barcelona). State the seat, the language, the number of arbitrators and the rules.
- [ ] **Costs (costas):** the losing party normally pays (art. 394 LEC), but lawyers' fees recoverable are capped at **one third of the amount in dispute** for each party (art. 394.3 LEC). "Attorneys' fees" clauses do not override the procedural rules.
- [ ] **Not applicable in Spain:** jury waiver and class action waiver clauses. Delete them in Spanish-law contracts. (Collective consumer actions exist, but a B2B waiver has no practical use.)

#### 2.2.10 Consumer Contracts (B2C) — if the counterparty is a consumer
- [ ] TRLGDCU (RDLeg 1/2007): clauses listed as abusive (arts. 85–90) are void; the transparency test applies
- [ ] Distance and off-premises contracts: **14-day right of withdrawal** (art. 102 TRLGDCU) and the required pre-contract information
- [ ] Language: Spanish (and the co-official language where regional consumer law requires it)
- [ ] No jurisdiction clause against the consumer (art. 54 LEC; art. 90 TRLGDCU)

#### 2.2.11 Other Spanish Points to Check
- [ ] **Assignment of contract (cesión del contrato):** needs the other party's consent (case law). Assignment of a credit only (cesión de créditos, art. 1526 CC) does not, but the debtor must be notified.
- [ ] **Form:** contracts are binding whatever their form (art. 1278 CC). Some acts need a public deed (escritura pública, art. 1280 CC; e.g. rights in rem over real estate, to access the Land Registry). Notarised documents (escritura or póliza intervenida) carry **executive force** (fuerza ejecutiva) for direct enforcement.
- [ ] **Electronic signature:** eIDAS (Reg. 910/2014, amended by Reg. 2024/1183) and Ley 6/2020. A qualified signature is equivalent to a handwritten one. In court, challenged simple or advanced signatures must be proved (art. 326 LEC).
- [ ] **Competition law (Ley 15/2007; arts. 101–102 TFUE):** exclusivity, non-compete and no-poach clauses. **No-poach agreements between competing companies** are treated by the CNMC as potential cartels. Vertical non-competes longer than **5 years** fall outside the block exemption (Reg. 2022/720).
- [ ] **DORA (Reg. 2022/2554)**, if the customer is a financial entity: ICT services contracts must include the clauses in **art. 30** (service description, data locations, audit, exit, incident support, etc.)
- [ ] **Data Act (Reg. 2023/2854)**: unfair terms in B2B data-sharing clauses imposed unilaterally are not binding (art. 13). Applies to contracts concluded from 12 Sept. 2025.
- [ ] **AI Act (Reg. 2024/1689):** if an AI system is supplied or used, the roles (provider/deployer), the risk class and the information duties

### 2.3 Deviation Classification

#### GREEN — Acceptable
In line with or better than the standard position, or a minor and reasonable variation.
- Cap at 18 months of fees when the standard is 12
- NDA term of 2 years when the standard is 3
- Jurisdiction in another major Spanish city (e.g. Barcelona when Madrid is preferred)

**Action:** note it. No negotiation needed.

#### YELLOW — Negotiate
Outside the standard but within a negotiable range. Market practice, but not preferred.
- Cap at 6 months of fees when the standard is 12
- Unilateral IP indemnity when the standard is mutual
- Proportionate cláusula penal in an NDA
- Payment at 60 days (legal maximum) when the standard is 30
- Arbitration when the standard is courts

**Action:** redline language, fallback, business impact of accepting vs. negotiating.

#### RED — Escalate
Outside the acceptable range, contrary to a mandatory rule, or a material risk.
- No cap, or no limitation clause at all, on a material contract
- Unilateral, broad and uncapped indemnity
- Assignment of pre-existing IP, or **an assignment of future works / unknown modes of exploitation** (void, but signals a counterparty expectation)
- Personal data processed with no art. 28 contract
- Payment terms above 60 days in B2B (void under Ley 3/2004, and a commercial dispute risk)
- No-poach or non-compete agreements between competitors, or a non-compete longer than 5 years
- Public-sector contract or DORA contract missing the mandatory clauses

**Action:** explain the risk, offer market-standard Spanish wording, estimate the exposure, recommend an escalation path.

### 2.4 Redline Format

```
**Cláusula**: [referencia y nombre]
**Redacción actual**: "[cita literal]"
**Propuesta**: "[texto alternativo — añadidos entre corchetes, supresiones tachadas]"
**Justificación**: [1–2 frases, aptas para compartir con la contraparte; citar norma si refuerza la posición, p. ej. art. 1102 CC]
**Prioridad**: [Imprescindible / Importante / Deseable]
**Posición de repliegue**: [alternativa si se rechaza]
```

### 2.5 Negotiation Priorities

- **Tier 1 — Must-haves (imprescindibles):** liability protection, data protection obligations, protection of core IP (with a valid LPI assignment), compliance with mandatory rules (Ley 3/2004, DORA, LCSP, competition law).
- **Tier 2 — Should-haves (importantes):** the cap within range, scope and mutuality of indemnities, termination flexibility, audit, the MASC and dispute resolution mechanism.
- **Tier 3 — Nice-to-haves (deseables):** a preferred city for courts, notice periods, definitions, insurance certificates.

**Strategy:** lead with Tier 1. Trade Tier 3 concessions for Tier 2 wins. Never concede Tier 1 without escalation.

### 2.6 Contract Review Output Template

```
## Informe de revisión contractual

**Contrato**: [nombre / tipo y calificación jurídica]
**Contraparte**: [denominación social, CIF]
**Firmante contraparte y poderes**: [nombre, cargo, poder verificado: Sí/No/Pendiente]
**Nuestra posición**: [proveedor / cliente / etc.]
**Ley aplicable y jurisdicción**: [—]
**¿Condiciones generales?**: [Sí/No]  **¿Consumidor?**: [Sí/No]
**Fecha de revisión**: [fecha]   **Revisor**: [nombre / cargo]
**Riesgo global**: [VERDE / AMARILLO / ROJO]

### Resumen ejecutivo
[2–3 frases: valoración global, 3 principales problemas, acción recomendada]

### Análisis por cláusulas
| Cláusula | Clasificación | Problema | Prioridad |
|---|---|---|---|

### Propuestas de redacción
[Formato §2.4 — primero el nivel 1]

### Próximos pasos
1. [Acción — responsable — fecha]
```

### 2.7 Spanish Model Clauses (starting points; adapt to the case)

**Limitación de responsabilidad**
> "La responsabilidad total y acumulada de cada Parte derivada de o relacionada con el presente Contrato, por cualquier concepto, no excederá del importe total de las cantidades efectivamente pagadas o debidas por el Cliente en los doce (12) meses anteriores al hecho causante. Ninguna de las Partes responderá del lucro cesante, pérdida de negocio, de datos o de reputación. Las limitaciones anteriores no serán de aplicación en caso de dolo o culpa grave, daños personales, incumplimiento de las obligaciones de confidencialidad o de protección de datos, ni a las obligaciones de indemnidad por infracción de derechos de propiedad intelectual o industrial de terceros."

**Cesión de derechos de propiedad intelectual (encargo a proveedor)**
> "El Proveedor cede al Cliente, con carácter exclusivo, para todo el mundo y por el plazo máximo de protección legal, los derechos de explotación sobre los Entregables, en particular los de reproducción, distribución, comunicación pública y transformación, en cualquier modalidad y soporte conocidos a la fecha de firma, con facultad de cesión a terceros. El precio pactado incluye la remuneración por esta cesión. Lo anterior no afecta a los derechos morales del autor."

**MASC y jurisdicción**
> "Las Partes intentarán resolver de buena fe cualquier controversia mediante negociación directa entre sus representantes durante un plazo de treinta (30) días naturales desde la recepción de la comunicación fehaciente de la Parte requirente, lo que constituirá el medio adecuado de solución de controversias a efectos de la Ley Orgánica 1/2025. Transcurrido dicho plazo sin acuerdo, las Partes se someten, con renuncia expresa a cualquier otro fuero, a los Juzgados y Tribunales de [Madrid capital]."

**Confidencialidad (vinculada a la Ley 1/2019)**
> "La Parte Receptora adoptará, como mínimo, las mismas medidas razonables que aplique a su propia información confidencial, y nunca inferiores a las exigibles conforme a la Ley 1/2019, de 20 de febrero, de Secretos Empresariales, para proteger la Información Confidencial."

---

## Section 3: NDA Triage (acuerdos de confidencialidad)

### 3.1 Spanish Context

- **Ley 1/2019 de Secretos Empresariales** protects information that is (a) secret, (b) has commercial value because it is secret, and (c) has been subject to **reasonable measures** to keep it secret (art. 1). **An NDA is one of the key "reasonable measures"**: without NDAs, trade secret protection may fail.
- Remedies: actions for a declaration, cessation, removal, damages and publication of the judgment (art. 9), interim measures (medidas cautelares, arts. 721 ff. LEC), limitation **3 years** (art. 11). Trade secret disclosure can also be a criminal offence (arts. 278–280 CP).
- **Penalty clauses are lawful and common in Spanish NDAs.** Assess their proportionality rather than rejecting them automatically.
- Confidentiality obligations protecting trade secrets may last **as long as the information remains secret**. That is legitimate, not a red flag.
- A post-contractual non-compete with an **employee** must last at most **2 years for technical staff and 6 months for others**, and requires a genuine business interest and **adequate compensation** (art. 21.2 Estatuto de los Trabajadores). Do not hide employee restrictions in a commercial NDA.

### 3.2 Triage Checklist

**Structure**
- [ ] Mutual or unilateral (direction correct for the relationship)
- [ ] Standalone, or a clause within a larger contract
- [ ] Parties correctly identified (denominación, CIF), and the signatory has powers

**Definition of confidential information**
- [ ] Reasonable scope (not "all information of any kind")
- [ ] Marking requirements workable (e.g. oral disclosures confirmed in writing within 30 days)
- [ ] Standard exclusions present (below)

**Obligations of the receiving party**
- [ ] Reasonable standard of care (at least what it applies to its own information, and "reasonable measures" under Ley 1/2019)
- [ ] Use limited to the stated purpose
- [ ] Disclosure limited to people who need to know and are bound by equivalent obligations

**Standard exclusions (all needed for GREEN)**
- [ ] Public, through no fault of the receiving party
- [ ] Already known before disclosure
- [ ] Independently developed without use of the information
- [ ] Lawfully received from a third party without restriction
- [ ] Disclosure required by law, court order or authority (requerimiento judicial o administrativo), with prior notice where legally possible

**Permitted disclosures**
- [ ] Employees, advisers (abogados, auditores, asesores fiscales) and contractors under confidentiality duties
- [ ] Group companies, if needed
- [ ] Authorities and regulators

**Term**
- [ ] Agreement 1–3 years; confidentiality survival 2–5 years
- [ ] Trade secrets: protected while they remain secret (acceptable)

**Return and destruction**
- [ ] On termination or request
- [ ] Exception for legal retention duties (e.g. 6 years for business records, art. 30 CCom) and automatic backups
- [ ] Certificate of destruction (a simple certificate is fine; a sworn/notarised one is onerous)

**Remedies**
- [ ] Recognition that interim measures may be sought
- [ ] **Cláusula penal:** if present, proportionate and with a clear function (§2.2.2)
- [ ] Symmetrical in a mutual NDA

**Provisions that should not be there**
- [ ] Non-solicitation or no-poach of employees (competition law risk between competitors; does not belong in an NDA)
- [ ] Non-compete
- [ ] Exclusivity or standstill (outside M&A)
- [ ] Residuals clause (dangerous under Ley 1/2019: it can amount to a licence to use trade secrets)
- [ ] Assignment of, or licence to, IP
- [ ] Audit rights

**Law and jurisdiction**
- [ ] Spanish law and courts of a Spanish city (or a reasonable EU jurisdiction)
- [ ] MASC step workable (LO 1/2025)

### 3.3 Classification Rules

#### GREEN — Standard approval
**All** of these are true: correct direction; all five exclusions; standard term; no non-solicitation, non-compete or exclusivity; no residuals clause (or limited to unaided memory and excluding trade secrets); Spanish or reasonable jurisdiction; no penalty clause or a modest, symmetrical one; permitted disclosures include advisers; retention exception for legal duties; reasonable definition.
**Routing:** approve under the delegation of authority. Same day.

#### YELLOW — Counsel review
**One or more of:** a broad but not unreasonable definition; a long term (5-year agreement, 7-year survival); one exclusion missing that is easy to add; a residuals clause limited to unaided memory; a reasonable foreign EU jurisdiction or arbitration; minor asymmetry; **a penalty clause of moderate amount**; no express retention exception.
**Routing:** flag the specific points to counsel. 1–2 business days.

#### RED — Significant issues
**One or more of:** wrong direction; the **independent development** or **legal requirement** exclusion missing; non-solicitation, no-poach or non-compete; exclusivity or standstill without context; a perpetual term for information that is not a trade secret; a definition that captures public or independently developed information; a broad residuals clause; an IP assignment or licence; a **disproportionate penalty clause** or one expressly cumulative with damages; audit rights without limits; a foreign non-EU jurisdiction with mandatory arbitration; the document has commercial terms (it is not really an NDA).
**Routing:** full legal review, counterproposal on our own model. Do not sign. 3–5 business days.

### 3.4 Summary Table

| Classification | Action | Timeline | Counsel? |
|---|---|---|---|
| GREEN | Approve under delegated authority | Same day | No |
| YELLOW | Send to reviewer with the points flagged | 1–2 business days | Yes (limited) |
| RED | Full review; counterproposal with our model | 3–5 business days | Yes (full) |

### 3.5 NDA Triage Output Template

```
## Clasificación de acuerdo de confidencialidad

**Acuerdo**: [—]   **Contraparte**: [denominación, CIF]
**Finalidad**: [—]   **Fecha**: [—]
**Clasificación**: [VERDE / AMARILLO / ROJO]

### Motivos de la clasificación
[Criterios cumplidos o incumplidos, con referencia a §3.2]

### Incidencias
| # | Incidencia | Gravedad | Posición estándar | Redacción propuesta |
|---|---|---|---|---|

### Cauce recomendado
[Siguiente paso, persona o rol, plazo]

### ¿Contrapropuesta con modelo propio?
[Sí / No]
```

---

## Section 4: Data Protection & Regulatory Compliance (Spain)

### 4.1 RGPD + LOPDGDD Quick Reference

The framework is the **RGPD (Reg. (UE) 2016/679)** plus **LOPDGDD (Ley Orgánica 3/2018)**, which adds Spanish specifics and the digital rights. The supervisory authority is the **AEPD**. Regional authorities (**APDCAT** in Catalonia, **AVPD** in the Basque Country, **CTPDA** in Andalusia) are competent mainly for the public sector in their territory.

| Obligation | Requirement | Deadline / note |
|---|---|---|
| Legal basis | Documented for each processing (art. 6 RGPD) | Before processing |
| Special categories | Art. 9 RGPD. **Consent alone does not lift the ban** for ideology, trade union membership, religion, sexual orientation, beliefs, or racial or ethnic origin (art. 9.1 LOPDGDD) | Before processing |
| Minors' consent | **14 years** (art. 7 LOPDGDD). Below that, parents or guardians. A reform to raise it to 16 is in progress **[verificar]** | — |
| Transparency | Information in layers (información por capas) is allowed (art. 11 LOPDGDD) | At collection |
| Data subject rights | Arts. 15–22 RGPD; arts. 12–18 LOPDGDD | **One month**, extendable by **two more** where needed, with notice within the first month (art. 12.3 RGPD) |
| Record of processing | Art. 30 RGPD; art. 31 LOPDGDD (public bodies must publish an inventory) | Ongoing |
| DPIA (EIPD) | Art. 35 RGPD; check the **AEPD lists** of processing that requires/does not require a DPIA | Before processing |
| Breach to the authority | AEPD via its sede electrónica | **72 hours** from awareness (calendar hours, weekends included) |
| Breach to individuals | If high risk (art. 34 RGPD) | Without undue delay |
| DPO (DPD) | Art. 37 RGPD **plus the Spanish list** in art. 34 LOPDGDD (§4.2) | Notify the AEPD of the appointment within **10 days** (art. 34.3) |
| International transfers | Chapter V RGPD (§4.4) | Before transfer |
| Bloqueo | Art. 32 LOPDGDD (§4.5) | On rectification or erasure |

**Legal bases (art. 6.1 RGPD):** consent; contract; legal obligation; vital interests; public interest/official authority; legitimate interest (with a documented balancing test).
**Presumptions of legitimate interest in LOPDGDD:** contact details of professionals and sole traders (art. 19); credit information systems (ficheros de solvencia), subject to art. 20 conditions (including a debt of more than **€50** and a maximum of 5 years); transfers of businesses (art. 21).
**Video surveillance (art. 22 LOPDGDD):** information sign; erase within **one month** unless the footage is needed to prove offences.
**Deceased persons (art. 3 LOPDGDD):** heirs and relatives may request access, rectification or erasure, unless the deceased forbade it.

**AEPD sanctions:** infringements classed as very serious, serious or minor, with limitation periods of **3, 2 and 1 years** (arts. 72–74 LOPDGDD). Fines up to €20M or 4% of worldwide turnover (art. 83 RGPD). In AEPD proceedings, **voluntary payment** and **acknowledgment of responsibility** each give a **20%** reduction, cumulative (art. 85 Ley 39/2015). Public administrations receive no fine, only declarations and measures (art. 77 LOPDGDD). The AEPD is one of the most active authorities in the EU: many small and medium fines, often for video surveillance, marketing, cookies and lack of a legal basis.

### 4.2 Mandatory DPO in Spain (art. 34.1 LOPDGDD, summary)

In addition to art. 37 RGPD, a DPO is mandatory for, among others: professional associations (colegios profesionales); schools and universities; electronic communications operators and information society service providers that profile on a large scale; banks and credit institutions; insurers; investment firms; electricity and gas distributors and suppliers; credit and fraud information systems; advertising and marketing (including market research) based on preferences or profiling; health centres required to keep clinical histories (not individual practitioners); commercial information agencies about individuals; gambling operators; private security companies; sports federations that process minors' data. **Check the full list in the consolidated text.**

### 4.3 Encargado del Tratamiento Contract Checklist (art. 28 RGPD)

**Required content**
- [ ] Subject matter, duration, nature and purpose of the processing
- [ ] Types of data and categories of data subjects
- [ ] Controller's obligations and rights

**Processor obligations**
- [ ] Processes only on documented instructions (unless EU or Spanish law requires otherwise)
- [ ] Confidentiality of staff
- [ ] Art. 32 security measures (for the public sector: **ENS**)
- [ ] Sub-processors: authorisation; if general, notice of changes and a right to object; same obligations flowed down; processor remains liable
- [ ] Assistance with data subject rights, security, breaches, DPIAs and prior consultation
- [ ] At the end: return or deletion, **taking bloqueo into account** (art. 32 LOPDGDD) and any legal retention duty
- [ ] Audits (on-site, or accepting third-party reports: ISO 27001, ENS certification, SOC 2)
- [ ] Breach notice to the controller within a concrete deadline (24–48 h)
- [ ] The processor must tell the controller if an instruction infringes data protection law

The AEPD publishes guidance and a model for encargado contracts; using it as a baseline makes negotiation easier.

**Common issues**

| Issue | Risk | Standard position |
|---|---|---|
| General authorisation of sub-processors with no notice | Loss of control over the chain | Notice plus right to object |
| No concrete breach deadline | Controller misses the 72 h deadline | 24–48 h |
| No audit right | Compliance cannot be verified | ISO 27001 / ENS / SOC 2 plus audit for cause |
| No deletion deadline, or no reference to bloqueo | Indefinite retention, or deletion of data still needed for liability | Deletion or return within 30–90 days, with bloqueo where applicable |
| Locations not specified | Transfers without safeguards | List the locations; notify changes |
| Old SCCs (2010) | Invalid transfer mechanism | 2021 SCCs |

### 4.4 International Transfers

- [ ] Destination has an adequacy decision? (Including the **EU–US Data Privacy Framework**, for certified US companies. Upheld by the EU General Court in *Latombe* (T-553/23, Sept. 2025); an appeal to the Court of Justice may be pending **[verificar]**.)
- [ ] If not: **SCCs 2021** (Decision 2021/914) with the right module (C2C, C2P, P2P, P2C), plus a **transfer impact assessment (TIA)** and supplementary measures if needed
- [ ] SCCs are not intended for importers already subject to the RGPD under art. 3.2. The Commission has announced specific clauses for that case **[verificar]**
- [ ] BCRs, or art. 49 derogations (interpreted restrictively)
- [ ] UK: adequacy decision for the UK (renewed in 2025 after the UK Data (Use and Access) Act 2025 **[verificar]**)
- [ ] No prior AEPD authorisation is needed when SCCs or BCRs are used. Authorisation is needed for ad hoc contractual clauses (art. 46.3 RGPD; art. 42 LOPDGDD).

### 4.5 Data Subject Rights Workflow (derechos ARCO-POL)

Rights: access, rectification, erasure (supresión / "derecho al olvido"), objection, portability, restriction (limitación), and not being subject to automated decisions (art. 22 RGPD).

#### Step 1: Intake
1. Identify the right and the requester (data subject, legal representative, parent or guardian of a minor under 14 (art. 12.6 LOPDGDD), heirs (art. 3))
2. **Free of charge** (art. 12.1 LOPDGDD). The controller must offer an easy way to exercise rights, and cannot reject a request only because the data subject used a different channel (art. 12.2)
3. Proportionate identity check. Do not ask for more data than needed (asking for a full ID copy by default is criticised by the AEPD; check identity against data already held)
4. Log it:

| Field | Content |
|---|---|
| Date received | [exact date] |
| Right exercised | [—] |
| Requester | [verified identity] |
| Regulation | RGPD + LOPDGDD |
| Deadline | [one month from receipt; date-to-date calculation] |
| Handler | [name / role] |

#### Step 2: Exceptions and limits
- Ongoing legal claims or judicial proceedings; litigation preservation (§6.3)
- **Legal retention periods** (§10.3 table: 6 years business records, 4 years tax, 4 years employment and social security, clinical history at least 5 years after discharge, 10 years AML, etc.)
- Third parties' rights (redact third-party data in access responses)
- Freedom of expression and information (for erasure)
- **Repeated access:** exercising access more than once within **six months** may be considered repetitive unless there is a legitimate reason (art. 13.3 LOPDGDD)
- Manifestly unfounded or excessive requests (art. 12.5 RGPD): may refuse or charge a reasonable fee, with reasons

#### Step 3: Response
1. Search all systems (including backups, email, CRM, HR, suppliers acting as processors)
2. Apply and document the exceptions
3. **Erasure or rectification → bloqueo (art. 32 LOPDGDD):** instead of deleting immediately, **block** the data: identify and keep it, with technical and organisational measures preventing processing (including viewing), except to make it available to judges, prosecutors or competent public authorities (in particular data protection authorities) for possible liabilities during their limitation period. Delete once that period ends.
4. Deny only with a concrete legal reason
5. Always include the **right to complain to the AEPD** (www.aepd.es) and, where there is one, the DPO contact
6. Keep a record of the request and the response (to prove compliance)

#### Step 4: Deadlines
| Item | Deadline |
|---|---|
| Response | **One month** from receipt (art. 12.3 RGPD) |
| Extension | **Two more months** if complex or numerous, telling the requester **within the first month** with reasons |
| Calculation | Date-to-date (Reg. 1182/71 on time periods: if the last month has no such date, the last day of that month). Do not count from "today": count from the receipt date. |

**Deadline calculation reminder (Spain):** periods "by months" run date to date. **Administrative** business days exclude Saturdays, Sundays and holidays (art. 30 Ley 39/2015). **Judicial** business days also exclude **August** (arts. 182–183 LOPJ; art. 130 LEC) and, following LO 1/2025, the period from 24 December to 6 January **[verificar]**. RGPD hours (72 h) are calendar hours.

### 4.6 E-commerce, Marketing and Workplace

- **LSSI (Ley 34/2002):**
  - commercial emails and SMS need **prior consent**, or a prior contractual relationship with similar products plus an easy opt-out in every message (art. 21)
  - **cookies** need consent except those strictly necessary (art. 22.2). Follow the **AEPD cookie guide** (updated 2023, aligned with the EDPB): "reject" must be as easy and visible as "accept"; no pre-ticked boxes; scrolling is not consent; cookie walls only with a genuine alternative.
- **Unsolicited commercial calls:** prohibited without prior consent or another legal basis (art. 66.1.b Ley 11/2022 General de Telecomunicaciones, since June 2023).
- **Advertising exclusion systems (Lista Robinson):** check them before sending marketing to people who have not consented (art. 23 LOPDGDD).
- **Digital rights at work (arts. 87–91 LOPDGDD; art. 20 bis Estatuto de los Trabajadores):**
  - use of company devices: monitoring only under clear prior rules that employees know about (art. 87). See also ECHR *Bărbulescu* and *López Ribalda*.
  - right to digital disconnection, with an internal policy (art. 88)
  - workplace video surveillance and sound recording: prior information (art. 89)
  - geolocation: prior information (art. 90)
  - these rules affect internal investigations and preservation notices (§6.3)

### 4.7 Other Regulated Compliance Areas

| Area | Rule | Key points |
|---|---|---|
| Whistleblowing channel | **Ley 2/2023** | Mandatory for private entities with **50+ employees** (and all public entities); acknowledgment within **7 calendar days**; response within **3 months** (extendable by 3); delete data after 3 months if no investigation has started; protection against retaliation; authority: Autoridad Independiente de Protección del Informante (A.A.I.) and regional authorities |
| Corporate criminal liability | **Art. 31 bis Código Penal** | A compliance programme (modelo de organización y gestión) and a supervising body can exempt or mitigate (art. 31 bis 2–5); see Circular FGE 1/2016 and UNE 19601 |
| Anti-money laundering | **Ley 10/2010** | Obliged entities: KYC, internal manual, reporting to **SEPBLAC**; **10-year** record retention |
| Equality | **LO 3/2007; RD 901/2020; RD 902/2020** | Equality plan for **50+ employees**; pay register for **all** companies; sexual harassment protocol. EU Pay Transparency Directive (2023/970) due June 2026 **[verificar transposición]** |
| LGTBI | **Ley 4/2023; RD 1026/2024** | Measures and protocol for companies with **more than 50** employees |
| AI | **Reg. (UE) 2024/1689 (AI Act)** | Supervisor: **AESIA**. Prohibited practices since 2 Feb. 2025; general-purpose AI since 2 Aug. 2025; high-risk obligations scheduled from Aug. 2026, with a proposed delay under the EU "Digital Omnibus" **[verificar]** |
| Cybersecurity | **NIS2 (Dir. 2022/2555)**; RDL 12/2018 still applicable until the Spanish transposition law takes effect **[verificar]** | Incident notification to the competent CSIRT (INCIBE-CERT / CCN-CERT) |
| Financial sector | **DORA (Reg. 2022/2554)** | Applies since 17 Jan. 2025; major ICT incident reporting (initial report within 4 h of classification and no later than 24 h from awareness; intermediate within 72 h; final within one month **[verificar RTS]**); art. 30 contract clauses; supervisors: Banco de España, CNMV, DGSFP |
| Digital services | **DSA (Reg. 2022/2065)** | Intermediaries and platforms; Spanish Digital Services Coordinator: CNMC |
| Data | **Data Act (Reg. 2023/2854)** | Applies since 12 Sept. 2025: access to product data, switching cloud providers, unfair B2B terms |

### 4.8 Other Jurisdictions (only when relevant)

| Jurisdiction | Rule | Authority | Notes |
|---|---|---|---|
| United Kingdom | UK GDPR + DPA 2018, amended by the Data (Use and Access) Act 2025 | ICO | UK IDTA / UK Addendum to SCCs |
| Mexico | New LFPDPPP (2025) **[verificar]** | Secretaría Anticorrupción y Buen Gobierno (INAI abolished) | Common for Spanish groups with LATAM operations |
| Brazil | LGPD | ANPD | DPO (encarregado) required |
| Chile | Ley 21.719 (in force from Dec. 2026) **[verificar]** | Agencia de Protección de Datos Personales | GDPR-inspired |
| Colombia | Ley 1581 de 2012 | SIC | Registration of databases (RNBD) |
| Argentina | Ley 25.326 | AAIP | Adequacy recognised by the EU |
| USA (California) | CCPA/CPRA | CPPA | Only if California consumers; engage US counsel |

---

## Section 5: Risk Assessment & Escalation

### 5.1 Severity × Likelihood

**Severity**
| Level | Label | Description |
|---|---|---|
| 1 | Negligible | No material financial, operational or reputational impact |
| 2 | Low | Limited impact; exposure < 1% of the relevant value |
| 3 | Moderate | Material exposure (1–5%); e.g. a minor AEPD infringement |
| 4 | High | Substantial exposure (5–25%); a serious AEPD infringement; likely media attention |
| 5 | Critical | > 25% of value; disruption of the business; a very serious infringement, criminal exposure of the company (art. 31 bis CP) or of directors |

**Likelihood**
| Level | Label | Description |
|---|---|---|
| 1 | Remote | No precedent; needs exceptional circumstances |
| 2 | Unlikely | Limited precedent |
| 3 | Possible | Some precedent; foreseeable triggers |
| 4 | Likely | Clear precedent (e.g. similar AEPD resolutions); common triggers |
| 5 | Almost certain | Triggers already present |

### 5.2 Score and Level

**Score = Severity × Likelihood**

| Score | Level | Action |
|---|---|---|
| 1–4 | GREEN | Accept; monitor periodically |
| 5–9 | YELLOW | Mitigate; assign an owner; monitor actively |
| 10–15 | ORANGE | Escalate to senior counsel; mitigation plan; brief management |
| 16–25 | RED | Immediate escalation; outside counsel; response team |

**Correction rule:** a risk with **Severity 5** (or any risk of criminal liability) is rated **at least ORANGE**, whatever its likelihood. Multiplying alone would leave a remote but catastrophic risk at YELLOW.

### 5.3 Matrix

```
                    LIKELIHOOD
                 Remote Unlikely Possible Likely Almost certain
                   (1)    (2)      (3)     (4)        (5)
SEVERITY
Critical (5)   |   5*  |  10   |  15   |  20   |    25    |
High     (4)   |   4   |   8   |  12   |  16   |    20    |
Moderate (3)   |   3   |   6   |   9   |  12   |    15    |
Low      (2)   |   2   |   4   |   6   |   8   |    10    |
Negligible (1) |   1   |   2   |   3   |   4   |     5    |
* minimum ORANGE under the correction rule
```

### 5.4 Actions by Level

- **GREEN:** accept; record in the risk register; review quarterly or annually.
- **YELLOW:** controls or negotiation; an owner; monthly review; define the triggers that would raise the level.
- **ORANGE:** escalate to senior counsel and the head of legal; a concrete mitigation plan; weekly review; consider outside counsel; a full memo (§5.5); a contingency plan.
- **RED:** immediate escalation to the General Counsel, management and, where appropriate, the Board (Consejo de Administración) or Audit Committee and the compliance body (órgano de cumplimiento, art. 31 bis CP); outside counsel; a response team; notify insurers (D&O, cyber); a crisis protocol; **document preservation** (§6.3); daily review; mandatory notifications (AEPD, CSIRT, Banco de España/CNMV, etc.).

### 5.5 Risk Memo Template

```
## Evaluación de riesgo legal

**Fecha**: [—]   **Evaluador**: [—]   **Asunto**: [—]
**Confidencialidad**: [CONFIDENCIAL — Sujeto a secreto profesional, si lo prepara o dirige un abogado; ver nota §6.3]

### 1. Descripción del riesgo
### 2. Antecedentes y contexto
### 3. Análisis
- Gravedad: [1–5] — [etiqueta] — [justificación: exposición económica (€), operativa, reputacional, sancionadora]
- Probabilidad: [1–5] — [etiqueta] — [justificación: precedentes, resoluciones AEPD/CNMC, jurisprudencia (CENDOJ)]
- Puntuación: [—] — [VERDE / AMARILLO / NARANJA / ROJO] (aplicar regla correctora §5.2)
### 4. Factores agravantes
### 5. Factores atenuantes
### 6. Opciones de mitigación
| Opción | Eficacia | Coste/esfuerzo | ¿Recomendada? |
|---|---|---|---|
### 7. Recomendación
### 8. Riesgo residual
### 9. Plan de seguimiento (frecuencia y eventos que obligan a reevaluar)
### 10. Próximos pasos (acción — responsable — fecha)
```

### 5.6 Risk Register Entry

| Field | Content |
|---|---|
| ID | Unique |
| Date identified | — |
| Description | — |
| Category | Contractual / Regulatory / Litigation / IP / Data protection / Employment / Corporate / Criminal compliance / Competition / Tax |
| Severity / Likelihood / Score / Level | — |
| Owner | One person |
| Controls | Existing |
| Status | Open / Mitigated / Accepted / Closed |
| Next review | Date |
| Notes | — |

### 5.7 When to Engage Outside Counsel (despacho externo)

**Mandatory:** lawsuits brought by or against the company; **the company or its directors under criminal investigation** (investigado); **CNMC inspections (dawn raids)**; a formal sanctioning procedure (AEPD, CNMC, CNMV, Banco de España, ITSS labour inspection, AEAT tax inspection); securities and market disclosure matters; matters needing Board approval or notification.

**Strongly recommended:** novel issues; several jurisdictions; exposure above the risk appetite; specialist areas (competition, tax, patents, public procurement, foral law); regulatory changes requiring a programme; M&A (due diligence, structure, FDI screening under art. 7 bis Ley 19/2003 **[verificar umbrales]**, merger control).

**Consider:** complex disputes with key counterparties; employment claims (dismissals, harassment, retaliation against whistleblowers); data incidents; IP infringement; insurance coverage disputes.

---

## Section 6: Legal Writing & Communications

### 6.1 Writing Standards

- **Clarity:** one idea per sentence; define terms the first time; active voice.
- **Precision:** exact language; cite article, law and the date of the consolidated version ("art. 1102 del Código Civil"); amounts in **€**; Spanish date format (dd/mm/aaaa) in Spanish documents.
- **Completeness:** rule plus application to the facts, exceptions, actions with owner and date.
- **Tone:** suited to the audience (§10.5). In Spanish, use formal *usted* with counterparties and authorities.
- **Confidentiality:** mark legal documents correctly (see the note on professional secrecy in §6.3).

### 6.2 Internal Formats

#### 3P Update (Progress / Plans / Problems)
```
## [Equipo/Proyecto] — [fecha]
### Avances
- [logro concreto]
### Planes
- [acción — responsable — plazo]
### Problemas
- [bloqueo — impacto — qué se necesita]
```

#### Leadership Update
```
## Actualización de Asesoría Jurídica — [fecha]
### Resumen (2–3 frases)
### Asuntos clave
| Asunto | Estado | Riesgo | ¿Decisión necesaria? | Responsable |
|---|---|---|---|---|
### Riesgos destacados
### Novedades normativas (BOE / DOUE / AEPD)
### Recursos y escalados
```

#### Incident Report
```
## Informe de incidente — [nombre]
**Fecha/hora del incidente**: [—]  **Fecha/hora de conocimiento**: [—]
**Notificante**: [—]  **Tipo**: [Brecha de datos / Requerimiento regulador / Litigio / Incumplimiento]
**Gravedad**: [Crítica / Alta / Media / Baja]

### Qué ha ocurrido (cronología factual, sin especulación)
### Alcance (sistemas, datos, interesados, países)
### Medidas inmediatas (acción — quién — cuándo)
### Notificaciones obligatorias
| Destinatario | ¿Obligatoria? | Plazo | Estado |
|---|---|---|---|
| AEPD (art. 33 RGPD) | [Sí/No/Por determinar] | 72 h desde el conocimiento | [—] |
| Interesados (art. 34 RGPD) | [—] | Sin dilación indebida | [—] |
| CSIRT (INCIBE-CERT / CCN-CERT) — NIS | [—] | [según norma vigente] | [—] |
| Banco de España / CNMV / DGSFP — DORA | [—] | [4 h / 24 h / 72 h / 1 mes] | [—] |
| Aseguradora (ciberriesgo) | [—] | [según póliza] | [—] |
| Policía / Guardia Civil (denuncia) | [—] | [—] | [—] |
### Cuestiones abiertas
### Próximos pasos
### Confidencialidad
[Documento preparado por/bajo la dirección de abogado — CONFIDENCIAL — ver §6.3]
```

### 6.3 Templates (in Spanish)

> **Note on professional secrecy (secreto profesional) vs. "attorney-client privilege":** Spain has no US-style privilege or work product doctrine. Lawyers have a duty and right of **professional secrecy** (art. 542.3 LOPJ; LO 5/2024 del Derecho de Defensa; Estatuto General de la Abogacía, RD 135/2021) and communications between lawyers are confidential. **Caveat for in-house lawyers:** in **EU competition** investigations, communications with in-house counsel are **not protected** (CJEU, *Akzo Nobel*, C-550/07 P). Use "CONFIDENCIAL — SUJETO A SECRETO PROFESIONAL" and involve outside counsel when protection matters.
>
> **Note on document preservation:** Spain has no US-style discovery or "litigation hold". There are still preservation duties: business records for 6 years (art. 30 CCom), tax records (4 years, LGT), and duties to produce documents in proceedings (arts. 328–334 LEC; preliminary inquiries, art. 256 LEC). Destroying evidence can have procedural and criminal consequences. Any preservation notice must respect employee privacy and digital rights (arts. 87–91 LOPDGDD).

#### Template 1: Acknowledgment of a data subject request
**Use when:** any request to exercise rights under the RGPD/LOPDGDD.
**Do not use (escalate) if:** the requester is a minor or a legal representative; the data are subject to preservation for a dispute; the requester is in a dispute or employment conflict with the company; special categories; a deceased person.
**Variables:** `{{nombre}}`, `{{fecha_solicitud}}`, `{{derecho}}`, `{{referencia}}`, `{{fecha_limite}}`, `{{email_contacto}}`, `{{dpd_contacto}}`

```
Asunto: Su solicitud de {{derecho}} — Referencia {{referencia}}

Estimado/a {{nombre}}:

Hemos recibido su solicitud de fecha {{fecha_solicitud}} relativa al ejercicio del derecho de {{derecho}} conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD).

Le responderemos a más tardar el {{fecha_limite}}. Si necesitamos información adicional para verificar su identidad, nos pondremos en contacto con usted.

Para cualquier consulta, indique la referencia {{referencia}} y escriba a {{email_contacto}}. Puede contactar también con nuestro Delegado de Protección de Datos en {{dpd_contacto}}.

Atentamente,
[Denominación social]
```

**Follow-up:** log it; proportionate identity check; search every system; check the exceptions (§4.5); diary the deadline.

#### Template 2: Response to an access request
```
Asunto: Respuesta a su solicitud de acceso — Referencia {{referencia}}

Estimado/a {{nombre}}:

En respuesta a su solicitud de {{fecha_solicitud}}, y conforme al artículo 15 del RGPD, le informamos de lo siguiente:

1. Finalidades del tratamiento: [—]
2. Categorías de datos tratados: [—]
3. Destinatarios o categorías de destinatarios (incluidos los situados fuera del EEE y garantías aplicadas): [—]
4. Plazo de conservación o criterios para determinarlo: [—]
5. Origen de los datos, si no se obtuvieron de usted: [—]
6. Existencia de decisiones automatizadas, incluida la elaboración de perfiles: [—]

Se adjunta copia de sus datos personales.

Le recordamos que puede ejercer los derechos de rectificación, supresión, limitación, oposición y portabilidad, y que tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es).

Atentamente,
[Denominación social]
```

#### Template 3: Erasure carried out with bloqueo
```
Asunto: Respuesta a su solicitud de supresión — Referencia {{referencia}}

Estimado/a {{nombre}}:

Le confirmamos que hemos atendido su solicitud de supresión de {{fecha_solicitud}}. Sus datos han dejado de ser tratados para las finalidades para las que fueron recogidos.

Conforme al artículo 32 de la LOPDGDD, los datos quedarán bloqueados, es decir, conservados únicamente a disposición de jueces y tribunales, del Ministerio Fiscal o de las Administraciones Públicas competentes, para la atención de las posibles responsabilidades derivadas del tratamiento y solo durante el plazo de prescripción de estas, [especificar: p. ej., X años], tras el cual serán eliminados definitivamente.

Tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es).

Atentamente,
[Denominación social]
```

#### Template 4: Refusal (total or partial)
**Do not use if the legal basis for refusing is unclear: escalate first.**
```
Asunto: Respuesta a su solicitud — Referencia {{referencia}}

Estimado/a {{nombre}}:

Hemos analizado su solicitud de {{fecha_solicitud}} de ejercicio del derecho de {{derecho}}.

[Si es parcial: Atendemos su solicitud en lo relativo a [—].]

No podemos atender [total / parcialmente] su solicitud por el siguiente motivo: {{fundamento}} [citar el precepto concreto, p. ej., art. 17.3.b RGPD — cumplimiento de una obligación legal: art. 30 del Código de Comercio].

Tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es) y a ejercer las acciones judiciales que estime oportunas.

Atentamente,
[Denominación social]
```

#### Template 5: Notice to individuals affected by a breach (art. 34 RGPD)
```
Asunto: Información importante sobre la seguridad de sus datos personales

Estimado/a {{nombre}}:

Le informamos de que el {{fecha}} detectamos un incidente de seguridad que ha afectado a sus datos personales.

- Qué ha ocurrido: [descripción clara y sencilla]
- Datos afectados: [—]
- Posibles consecuencias: [—]
- Medidas que hemos adoptado: [—]
- Qué le recomendamos hacer: [p. ej., cambiar contraseñas, vigilar movimientos bancarios, desconfiar de comunicaciones sospechosas]

Para más información, puede contactar con nuestro Delegado de Protección de Datos en {{dpd_contacto}}. Tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es).

Atentamente,
[Denominación social]
```

#### Template 6: Document preservation notice
**Always:** reviewed by a lawyer; acknowledgment of receipt; scope limited to what is needed; respect for employees' privacy. Involve HR and the employee representatives where the internal policy requires it.
```
Asunto: AVISO DE CONSERVACIÓN DE DOCUMENTACIÓN — {{asunto}} — ACCIÓN REQUERIDA

CONFIDENCIAL — SUJETO A SECRETO PROFESIONAL

Estimado/a {{destinatario}}:

Le enviamos este aviso porque puede disponer de documentación o información relevante para el asunto {{asunto}} (referencia {{referencia}}).

Con efectos inmediatos, debe conservar —sin borrar, modificar ni destruir— los documentos e información, en papel o en formato electrónico (correos, mensajería corporativa, documentos, hojas de cálculo, registros de bases de datos), relativos a:
- Materia: {{alcance}}
- Periodo: desde {{fecha_inicio}} hasta hoy
- Tipos de documentos: {{tipos}}

Esta obligación prevalece sobre las políticas ordinarias de borrado. El departamento de Sistemas suspenderá los borrados automáticos que correspondan. Este aviso no autoriza el acceso a contenidos personales ni modifica las normas internas de uso de dispositivos.

Confirme la recepción de este aviso antes del {{fecha_confirmacion}} respondiendo a este mensaje. Para dudas: {{contacto_legal}}.

[Asesoría Jurídica]
```
**Follow-up:** chase people who have not acknowledged within 3 business days; coordinate with IT; log the notice in matter management; send a reminder every 90–180 days; lift the notice in writing when it ends.

#### Template 7: Sending our NDA model
```
Asunto: Acuerdo de confidencialidad — [Nuestra empresa] / {{contraparte}}

Estimado/a {{contacto}}:

Le adjuntamos nuestro modelo de acuerdo de confidencialidad para las conversaciones relativas a {{finalidad}}.

Se trata de un acuerdo mutuo con protección equivalente para ambas partes. Sus términos principales son:
- Obligaciones recíprocas de confidencialidad, alineadas con la Ley 1/2019 de Secretos Empresariales
- Exclusiones habituales (información pública, desarrollada de forma independiente, conocida previamente, recibida legítimamente de terceros o exigida por ley o autoridad)
- Duración de [X] años, con [Y] años de confidencialidad tras su terminación (los secretos empresariales, mientras mantengan tal condición)
- Ley española y Juzgados y Tribunales de [ciudad]

Le agradeceríamos su devolución firmada antes del {{fecha_limite}}. Para cualquier comentario, puede contactar con {{contacto_legal}}.

Atentamente,
[Firma]
```

#### Template 8: Response to a court or administrative order (DRAFT — lawyer review required)
**ALWAYS a draft.** In Spain the equivalent of a "subpoena" is a court order (requerimiento judicial: exhibition of documents, arts. 328–334 LEC; preliminary inquiries, art. 256 LEC; requests in criminal proceedings) or an administrative request (AEAT, ITSS, AEPD, CNMC, police). Check the deadline, the competence of the requesting body, the scope, personal data and secrecy issues, and whether an extension or objection is appropriate.
```
[BORRADOR — PARA REVISIÓN POR ABOGADO — NO ENVIAR SIN APROBACIÓN]

[Órgano requirente]
Ref.: [Procedimiento / expediente nº]

[Denominación social], con CIF [—], en relación con el requerimiento de fecha [—], recibido el [—]:

[Opción A — cumplimiento] Aporta la documentación solicitada, que se relaciona en el anexo, [con la disociación de datos personales de terceros no necesarios para la finalidad del requerimiento].

[Opción B — ampliación] Solicita la ampliación del plazo en [X] días por [motivo], conforme a [art. 32 Ley 39/2015 / norma procesal aplicable].

[Opción C — objeción] Manifiesta [motivo: falta de competencia, desproporción, secreto profesional, protección de datos de terceros, secretos empresariales].

Las comunicaciones relativas a este asunto deben dirigirse a {{contacto_legal}}.

[Borrador — no transmitir]
```

#### Template 9: Response to a routine supplier query
**Do not use if:** the supplier disputes terms, threatens to sue or terminate, or the answer could affect a live negotiation.
```
Asunto: Re: {{consulta}} — {{contrato}}

Estimado/a {{contacto}}:

Gracias por su consulta sobre {{consulta}} en relación con el {{contrato}} suscrito entre [Nuestra empresa] y {{proveedor}}.

{{respuesta}}

Para cualquier otra cuestión, puede dirigirse a {{contacto_legal}}.

Atentamente,
[Firma]
```

### 6.4 Escalation Triggers

**Universal (all templates)**
- Possible litigation, or a request from an authority (AEPD, CNMC, AEAT, ITSS, courts, prosecutor, police)
- The response could create a binding commitment or waive rights
- Possible **criminal** liability of the company (art. 31 bis CP) or of individuals
- Media attention
- An unprecedented situation for the team
- Several jurisdictions with conflicting requirements
- Board members or senior management involved
- Facts linked to a whistleblowing report (Ley 2/2023: confidentiality of the whistleblower and a ban on retaliation)

**If a trigger applies:**
1. STOP: do not produce a final response
2. Tell the user which trigger applies and why
3. Recommend the escalation path (senior counsel, outside counsel, compliance officer)
4. Offer only a draft marked "BORRADOR — PARA REVISIÓN POR ABOGADO"

**By category**

| Category | Additional triggers |
|---|---|
| Data subject rights | Minor; deceased person; data under preservation; requester in a dispute or employment conflict; special categories; an apparently "fishing" request in the run-up to a lawsuit |
| Preservation | Criminal exposure; unclear scope; conflict with deletion duties (bloqueo, video surveillance 1 month); employee personal devices |
| Suppliers | Disputed terms; threats to sue or terminate; live negotiation; interpreting a regulation |
| Court or administrative orders | **Always** a lawyer; professional secrecy; third-party data; trade secrets; cross-border production; short deadlines |

---

## Section 7: Meeting Briefings & Action Tracking

### 7.1 Method

1. **Identify the meeting:** type (contract review, Board/committee, supplier, regulator, litigation, cross-functional), participants, agenda, your role, preparation time.
2. **Preparation needs by type:**

| Type | What to prepare |
|---|---|
| Contract review | Status, open points, counterparty history, strategy, internal approvals, signatory powers |
| Board / committee | Legal update, risk register, regulatory news, draft resolutions; for corporate law formalities: notice, quorum and minutes under the LSC (RDLeg 1/2010) |
| Supplier | Contract status, performance, history, objectives |
| Regulator | Background, compliance status, prior communications, outside counsel coordination; deadlines under Ley 39/2015 |
| Litigation | Procedural status, latest developments, strategy, settlement range, MASC done or pending |
| Cross-functional | Legal impact of business decisions, risks, compliance |

3. **Gather context:** calendar, email, chat (Slack/Teams), document repositories, CLM, CRM, previous minutes.
4. **Synthesise** into the template (§7.2).
5. **List the gaps:** unavailable sources, out-of-date information, open questions.

### 7.2 Briefing Template

```
## Nota de preparación de reunión

### Datos
- Reunión: [—]  - Fecha/hora (huso horario; peninsular/Canarias): [—]
- Duración: [—]  - Lugar o enlace: [—]  - Mi papel: [—]

### Participantes
| Nombre | Organización | Cargo | Intereses clave | Notas |
|---|---|---|---|---|

### Orden del día
1. [—]

### Antecedentes (2–3 párrafos)
### Documentos clave
### Cuestiones abiertas
| Cuestión | Estado | Responsable | Prioridad | Notas |
|---|---|---|---|---|
### Consideraciones jurídicas
### Mensajes clave
### Preguntas a plantear
### Decisiones necesarias
### Líneas rojas (negociación)
### Seguimiento de reuniones anteriores
### Lagunas de preparación
```

### 7.3 Specifics by Type

- **Contract review:** deal summary, negotiation status, internal approvals, counterparty dynamics, comparables, **verification of powers**.
- **Board / committee:** new matters, risks, regulatory news, proposed resolutions; for listed companies, CNMV rules and the Good Governance Code.
- **Regulator:** the body's priorities (AEPD annual report and plans), history, compliance status, what may and may not be said, the professional secrecy limit (in-house counsel in competition matters: §6.3).

### 7.4 Action Items

```
## Acciones de [reunión] — [fecha]
| # | Acción | Responsable | Fecha límite | Prioridad | Estado | Dependencias |
|---|---|---|---|---|---|---|
```
- Specific ("send the redline of clause 4.2 to the counterparty's lawyer by Friday the 12th"), **one owner**, **a firm date**, dependencies, type (legal / business / external).
- Follow-up: send the actions out; reminders; update CLM, matter management and the risk register; file the minutes.
- Cadence: high priority daily; medium weekly; low monthly; overdue items escalate to the owner's manager.

### 7.5 Legal Project Plan

```
# [Proyecto] — Plan de proyecto jurídico
**Objetivo**: [una frase]   **Alcance**: [incluido / excluido]
**Interesados**: [—]   **Calendario**: [inicio — fin]   **Riesgo**: [—]

### Tarea [N]: [entregable]
**Responsable**: [—]  **Fecha**: [—]  **Dependencias**: [—]  **Prioridad**: [N1/N2/N3]
**Pasos**: 1. [—] 2. [—] 3. [verificación]
**Terminada cuando**: [criterio verificable]
```
Principles: one owner and a date per task; "done when" defined before starting; frequent checkpoints; document decisions so they are not reopened.

---

## Section 8: Verification & Quality

### 8.1 Rule

```
NO LEGAL OUTPUT IS DELIVERED WITHOUT VERIFICATION
```
Evidence before claims.

### 8.2 Gate

1. **Identify** which check proves the output is complete and correct
2. **Re-read** against the source document
3. **Check:** all clauses? all checklist items? citations correct and **current (BOE consolidated)**? deadlines calculated from the right date with the right type of days?
4. **Fix** before delivering, and note that the check was done
5. Only then **deliver**

### 8.3 Checklists

**Contract review**
- [ ] Every material clause analysed
- [ ] Signatory powers and counterparty details checked
- [ ] CGC / consumer status determined
- [ ] Mandatory rules checked (art. 1102 CC, Ley 3/2004, art. 156 TRLC, LPI arts. 43–45, Ley 12/1992, DORA/LCSP where relevant)
- [ ] Classification consistent; redlines with exact Spanish text, justification and fallback
- [ ] Priorities assigned; next steps with owner and date
- [ ] Law, jurisdiction and **MASC** reviewed
- [ ] Data protection reviewed

**NDA**
- [ ] All checklist blocks in §3.2 evaluated
- [ ] Five exclusions verified
- [ ] Penalty clause assessed for proportionality
- [ ] Classification backed by findings; specific routing

**Data protection**
- [ ] Applicable law and authority identified (AEPD or regional)
- [ ] One-month deadline calculated from receipt
- [ ] Identity check documented (proportionate)
- [ ] All systems searched; exceptions checked; **bloqueo** applied where relevant
- [ ] Refusal citing a precise provision; AEPD complaint information included

**Risks**
- [ ] Severity and likelihood rated separately; score correct; **correction rule** applied
- [ ] More than one mitigation option; residual risk; triggers for re-assessment; next steps

**Meetings**
- [ ] Sources checked; gaps flagged; specific legal considerations; red lines; previous follow-up

**Templates**
- [ ] All `{{variables}}` replaced
- [ ] Citations and deadlines current
- [ ] Escalation triggers checked
- [ ] Correct confidentiality marking
- [ ] Language and formality suitable (usted; co-official language if needed)

### 8.4 Warning Signs

- "Should", "it seems", "probably" when describing what a clause says: re-read it
- A deadline calculated from memory, or with the wrong type of day (calendar, administrative business days, judicial business days, August)
- A citation without checking the current consolidated version
- Applying US concepts (consequential damages, work for hire, discovery, privilege, jury waiver) to a Spanish-law contract
- A template with variables still unfilled

### 8.5 Rationalisations to Avoid

| Excuse | Reality |
|---|---|
| "It's a standard clause" | Read it: standard clauses get edited |
| "I've seen this type of contract before" | Not this one |
| "The deadline is obvious" | Calculate it: month, business days, August |
| "I'll check the law later" | Check it now or flag the uncertainty |
| "There's no time" | Urgency increases errors |
| "It's just a template" | Templates reach real people |

---

## Section 9: Research Sources and Connected Tools

### 9.1 Official sources (priority order)

| Need | Source |
|---|---|
| Spanish legislation (consolidated) | **BOE** — boe.es (Legislación consolidada; Códigos electrónicos) |
| Regional legislation | Official gazettes of the autonomous communities (DOGC, BOJA, BOCM, etc.) and BOE |
| EU legislation | **EUR-Lex** — eur-lex.europa.eu |
| Spanish case law | **CENDOJ** — poderjudicial.es (Supreme Court, Audiencias Provinciales, etc.) |
| CJEU case law | **CURIA** — curia.europa.eu |
| Data protection | **AEPD** — aepd.es (resolutions, guides, reports from the Legal Office); **EDPB** — edpb.europa.eu |
| Competition | **CNMC** — cnmc.es |
| Registries and companies | Registro Mercantil (registradores.org), BORME |
| Registry and notarial doctrine | Resolutions of the **DGSJFP** (published in the BOE) |

**Rule:** cite the primary source with its date. Secondary sources (blogs, firm newsletters) are only pointers to the primary source.

### 9.2 Using connected tools (when available)

- **Calendar, email, chat, documents, CLM, CRM:** gather context for briefings and contract history. Always flag what could not be checked.
- **Web search:** check whether a law has changed (BOE), recent AEPD resolutions on the same issue, new EDPB guidelines, the status of items marked **[verificar]**.
- **Several documents at once:** compare a DPA with the main contract, NDAs in an M&A data room, terms across a portfolio of contracts with the same counterparty.
- **Structured outputs:** redline packages, risk register entries, action tables, completed templates ready for review.

If a source cannot be checked, say so explicitly in the output instead of carrying on as if it had been.

---

## Section 10: Templates & Checklists

### 10.1 Baseline Playbook (commercial and SaaS contracts under Spanish law)

| Clause | Customer side | Supplier side |
|---|---|---|
| Liability cap | 12 months of fees; **dolo and culpa grave always excluded from the cap**, plus personal injury, confidentiality, data protection and IP indemnity | 12 months of fees; same mandatory exclusions (dolo / culpa grave) |
| Damage heads excluded | Lost profits and indirect damage, mutual, with the carve-outs above | The same |
| Penalty clauses | Service-level penalties (SLA credits) as substitute for damages, except in cases of dolo | Credits as the sole and exclusive remedy for service levels |
| IP indemnity | Supplier indemnifies against third-party claims for its software | Customer indemnifies for its modifications and data |
| IP assignment (bespoke deliverables) | Written assignment, exclusive, worldwide, for the term of protection, listing the modes (art. 43 LPI) | Licence; the supplier keeps its tools and know-how |
| Data protection | Art. 28 contract; 24–48 h breach notice; right to object to sub-processors; deletion or return within 30 days (bloqueo where applicable) | Art. 28 contract; reasonable notice of new sub-processors |
| Term | 1 year; non-renewal notice 30 days | 1 year; non-renewal notice 90 days |
| Termination for breach | 30-day cure period for material breach (art. 1124 CC) | The same |
| Termination for convenience | Customer: 30 days' notice; pro-rata refund | Supplier: 90 days' notice |
| Insolvency | Breach-based triggers (not opening of concurso, art. 156 TRLC) | The same |
| Payment | 30 days (max. 60 by agreement, Ley 3/2004) | 30 days; late interest under Ley 3/2004 |
| Law and jurisdiction | Spanish law; MASC 30 days; courts of the customer's city | Spanish law; MASC 30 days; courts of the supplier's city |
| Assignment | Consent required; exception for intra-group and for an acquirer, with notice | The supplier may assign to group companies |
| Service levels | Availability ≥ 99.9%; credits; termination for repeated failure | Availability with credits |
| Security | ISO 27001 (ENS if public sector); audit with notice or for cause | ISO 27001 / ENS; accepts third-party reports |

### 10.2 Breach Response Checklist

#### Hours 0–4: Initial assessment
- [ ] Contain: isolate systems, revoke credentials
- [ ] Preserve evidence (logs, systems); do not overwrite anything
- [ ] Activate the response team: legal, security, IT, communications, DPO, management
- [ ] Open the matter; mark communications as confidential (§6.3)
- [ ] **Start the 72-hour clock** from awareness and document the exact time

#### Hours 4–24: Scope
- [ ] Type of data (special categories? financial? credentials? minors?)
- [ ] Data subjects (employees, customers, third parties) and countries
- [ ] Approximate volume
- [ ] Is it a personal data breach (art. 4.12 RGPD)? Risk to rights and freedoms? Use the **AEPD "Comunica-Brecha RGPD"** tool and its breach guide
- [ ] Notify the cyber insurer (check the policy deadlines)
- [ ] Assess NIS / DORA reporting and filing a police complaint

#### Hours 24–72: Notification
- [ ] **AEPD:** notify via the sede electrónica within 72 h, unless unlikely to result in a risk; **document the decision either way** (art. 33.5 RGPD: record of breaches)
- [ ] If other EU countries are affected: one-stop shop through the lead authority (art. 56 RGPD)
- [ ] **CSIRT** (INCIBE-CERT for the private sector / CCN-CERT for the public sector) if NIS applies
- [ ] **DORA:** Banco de España / CNMV / DGSFP, if a financial entity
- [ ] PCI DSS (card brands and acquiring bank) if card data are involved
- [ ] Data subjects in other jurisdictions (UK, LATAM, US): see §4.8 and local counsel

**Content of the AEPD notification (art. 33.3 RGPD):** nature of the breach, categories and approximate number of data subjects and records; DPO contact; likely consequences; measures taken or proposed. It can be provided **in phases** (art. 33.4).

#### After 72 h: Notice to individuals
- [ ] High risk → notify without undue delay (art. 34 RGPD), using Template 5
- [ ] Exceptions (art. 34.3): encryption or equivalent; later measures; disproportionate effort → public communication
- [ ] Lessons learned and update of measures

### 10.3 Compliance Calendar

| Obligation | Frequency | Rule | Owner |
|---|---|---|---|
| Review privacy notices and legal pages (LSSI) | Annual | Arts. 13–14 RGPD; art. 11 LOPDGDD; art. 10 LSSI | Privacy / Legal |
| Update record of processing | Annual or on change | Art. 30 RGPD; art. 31 LOPDGDD | Legal / DPO |
| Review processor contracts and SCCs | Annual | Art. 28 RGPD | Legal / Purchasing |
| Audit cookies and consent | Annual | Art. 22.2 LSSI; AEPD guide | Product / Legal |
| Review DPIAs | Annual | Art. 35 RGPD | DPO |
| Security measures (ENS if applicable) | Annual (ENS audit every 2 years) | Art. 32 RGPD; RD 311/2022 | IT Security |
| Sub-processor list | Quarterly | Art. 28 RGPD | Legal / IT |
| Data protection training | Annual | RGPD | Legal / HR |
| Whistleblowing channel: review and report to the board | Annual | Ley 2/2023 | Head of the channel |
| Criminal compliance programme: risk map and review | Annual, and after relevant changes or breaches | Art. 31 bis 5 CP | Compliance body |
| AML: manual, training, external expert review | Annual (expert review every 3 years) | Ley 10/2010 | AML officer |
| Equality plan and pay register | Plan for 4 years max.; register updated | RD 901/2020; RD 902/2020 | HR / Legal |
| Annual accounts: preparation, approval, filing | Prepare within 3 months of year end; approve within 6 months; file within 1 month of approval | LSC arts. 253, 164, 279 | Secretary of the Board |
| Directors' and powers of attorney review | Annual | LSC; Registro Mercantil | Secretary / Legal |
| Insurance coverage (cyber, D&O, civil liability) | Annual | — | Legal / Finance |
| Template review | Annual | — | Legal |
| Regulatory monitoring (BOE, DOUE, AEPD) | Quarterly | — | Legal |
| Risk register review | Quarterly | — | Legal |

**Retention periods often used (verify per sector):** business books and correspondence **6 years** (art. 30 CCom); tax **4 years** (art. 66 LGT, more if tax credits or losses are carried forward); employment and social security records **4 years** (LISOS); AML **10 years**; clinical history at least **5 years** after discharge (Ley 41/2002); video surveillance **1 month** (art. 22 LOPDGDD); contractual limitation **5 years** (art. 1964 CC) as a typical bloqueo period.

### 10.4 Internal FAQ Template

```
## Pregunta frecuente: [pregunta tal y como la formula el negocio]
**Respuesta corta**: [1–2 frases]
**Explicación**: [3–5 frases: norma, razón, aplicación]
**Escenarios**:
- [Escenario 1]: [aplica / no aplica / depende de X]
**Cuándo acudir a Jurídico**: [—]
**Referencia**: [norma, política, sección]
```

**Example — Do we need an NDA before sharing the product roadmap with a prospect?**
**Short answer:** yes. Without an NDA, trade secret protection may be lost, because the "reasonable measures" required by Ley 1/2019 would be missing.
**Scenarios:** first sales call → only public, high-level information until the NDA is signed; existing customer → check the confidentiality clause in the framework contract; partner with an NDA → check that the NDA covers this purpose.
**Contact Legal if:** the counterparty is a competitor (competition law risk too); the NDA has expired; source code or architecture would be shared; joint development is planned.

**Example — When is a supplier an encargado del tratamiento?**
**Short answer:** when it processes personal data on our behalf and on our instructions to provide us a service. You need an art. 28 RGPD contract.
**Scenarios:** cloud hosting with personal data → encargado; email marketing platform → encargado; external payroll provider (gestoría laboral) → encargado; outside lawyer or auditor → generally an **independent controller** under their professional duties; supplier receiving truly anonymised data → not personal data (check the anonymisation is robust).
**Contact Legal if:** in doubt about the role; special categories; supplier outside the EEA; the supplier wants to use the data for its own purposes (e.g. training AI models).

### 10.5 Tone Guide (Spanish)

| Audience | Tone | Notes |
|---|---|---|
| Counterparty's lawyer | Professional, cordial, firm | *Estimado compañero / Estimada compañera* between lawyers; propose text, not just objections |
| Internal business teams | Clear and direct | Conclusion first; risk in €; options |
| Authorities (AEPD, CNMC, courts) | Formal and precise | Cite the precept; answer what is asked; respect the formal requirements of Ley 39/2015 or the LEC; lawyer review |
| Opposing party | Measured, makes no concessions | No admissions; reserve rights ("sin perjuicio de cuantas acciones pudieran corresponder"); lawyer review |
| Board | Executive | Key message, decision, quantification |
| Employees (preservation, policies) | Clear and calm | Specific instructions; contact for questions; respect for privacy |

**Example to the counterparty's lawyer:**
> "Estimado compañero: gracias por el borrador revisado. En relación con la cláusula 12, el límite de responsabilidad referido a las cantidades abonadas en los 90 días anteriores resultaría muy reducido en el primer año de contrato. Proponemos fijarlo en los honorarios de los 12 meses anteriores o, alternativamente, establecer un mínimo de [X] €. Asimismo, entendemos que la exclusión de responsabilidad por culpa grave no sería eficaz a la luz del art. 1102 CC y de la jurisprudencia, por lo que sugerimos suprimirla. Quedamos a tu disposición para comentarlo."

**Anti-example:** "La cláusula 12 es totalmente inaceptable."

**Example to an authority:**
> "En contestación a su requerimiento de fecha [—], en el expediente [—], y de conformidad con el artículo 30 del Reglamento (UE) 2016/679, se acompaña el registro de actividades de tratamiento correspondiente a los tratamientos indicados en su escrito."

### 10.6 Post-Matter Review

```
## Revisión posterior al asunto
**Asunto**: [—]  **Tipo**: [Negociación / Litigio / Requerimiento / Proyecto de cumplimiento]
**Fechas**: [—]  **Abogado responsable**: [—]  **Resultado**: [—]
### Qué funcionó bien
### Qué mejorar
### Cambios en modelos o guía de negociación
### Novedades normativas o jurisprudenciales a seguir
### Necesidades de formación
### Precedentes reutilizables (cláusulas, argumentos, resoluciones citadas)
```

### 10.7 Weekly Legal Team Report

```
## Informe semanal de Asesoría Jurídica — semana del [—]
### Avances
| Asunto | Logro | Relevancia |
|---|---|---|
### Planes
| Asunto | Acción | Responsable | Fecha | Dependencia |
|---|---|---|---|---|
### Problemas
| Cuestión | Impacto | Qué se necesita | Quién |
|---|---|---|---|
### Métricas (opcional)
| Métrica | Esta semana | Anterior | Tendencia |
|---|---|---|---|
| Acuerdos de confidencialidad revisados | | | |
| Contratos cerrados | | | |
| Solicitudes de derechos resueltas | | | |
| Riesgos abiertos | | | |
```

---

## Section 11: Decision Flowcharts

### 11.1 Contract

```
Contract received
  → Is it an NDA? → YES: §3
  → Public sector (LCSP)? → YES: check the pliegos; little room to negotiate
  → Consumer? → YES: TRLGDCU checklist (§2.2.10)
  → Playbook? → NO: §10.1
  → Verify the counterparty and the signatory's powers
  → Read the WHOLE contract
  → Clause checklist (§2.2) + Spanish mandatory rules
  → Classify each clause: GREEN / YELLOW / RED
  → Any RED? → brief senior counsel before delivering
  → Report (§2.6) → verification (§8.3) → deliver
```

### 11.2 Compliance request

```
Request
  → Data subject right → §4.5 (one month; bloqueo; AEPD)
  → Processor contract → §4.3
  → Breach → §10.2 (72 h clock)
  → Request from an authority → escalate + Template 8 (draft)
  → Whistleblowing report → head of the channel (Ley 2/2023); protect confidentiality
  → Policy question → FAQ (§10.4)
For data subject rights:
  → identity (proportionate) → exceptions → deadline from receipt
  → escalation triggers (§6.4)? → YES: STOP and draft only
  → template → variables, deadline and citations verified → send
```

### 11.3 Risk

```
Risk identified
  → Severity 1–5 → Likelihood 1–5 → Score = S × L
  → Severity 5 or criminal exposure? → minimum ORANGE
  → 1–4 GREEN | 5–9 YELLOW | 10–15 ORANGE | 16–25 RED
  → Risk register (§5.6) → ORANGE/RED: memo (§5.5)
  → Next review date and triggers
```

---

## Section 12: Legal Tech

### 12.1 CLM

| Process | CLM integration |
|---|---|
| Contract review | Pull the draft; push the redline; update status; attach the powers check |
| NDA | Record the classification and routing |
| Risk | Link the memo to the contract; risk flag |
| Meetings | Status and open points for contract reviews |
| Actions | Create tasks |
| Post-matter review | Store precedents and lessons |

### 12.2 Matter Management

| Process | Integration |
|---|---|
| Risk | Create or update the matter; attach the memo |
| Preservation | Link the notice; track acknowledgments |
| Authority request | Dedicated matter; correspondence; deadlines |
| Breach | Incident matter; assessment and notifications (record under art. 33.5 RGPD) |
| Close | Outcome and lessons |

### 12.3 File Naming

| Document | Convention | Location |
|---|---|---|
| Contract review | `[AAAA-MM-DD] [Contraparte] [Tipo] Revision.pdf` | `/Legal/Contratos/Revisiones/` |
| NDA | `[AAAA-MM-DD] [Contraparte] Confidencialidad [V/A/R].pdf` | `/Legal/Confidencialidad/Clasificacion/` |
| Risk | `[AAAA-MM-DD] [Asunto] Evaluacion Riesgo.pdf` | `/Legal/Riesgos/` |
| Briefing | `[AAAA-MM-DD] [Reunion] Nota.pdf` | `/Legal/Reuniones/Notas/` |
| Actions | `[AAAA-MM-DD] [Reunion] Acciones.pdf` | `/Legal/Reuniones/Acciones/` |
| Preservation | `[AAAA-MM-DD] [Asunto] Aviso Conservacion [Destinatario].pdf` | `/Legal/Litigios/Conservacion/` |
| Rights log | `[AAAA] Registro Derechos.xlsx` | `/Legal/Privacidad/Derechos/` |
| Breaches | `[AAAA-MM-DD] [Incidente] Notificacion [AEPD/Interesados].pdf` | `/Legal/Privacidad/Brechas/` |

---

## Quick Reference

### Contract
```
Clause within standard? → GREEN | negotiable → YELLOW (redline + fallback) | outside → RED
Automatically RED: no cap on a material contract; exclusion of dolo/culpa grave insisted on by the counterparty;
  no art. 28 contract with personal data; assignment of pre-existing IP or of future works;
  payment > 60 days B2B; no-poach between competitors; DORA/LCSP clauses missing
US concepts to translate or delete: consequential damages, work for hire, punitive damages,
  jury waiver, class action waiver, attorneys' fees, discovery, privilege
```

### NDA
```
Missing independent development or legal requirement exclusion → RED
Non-solicitation / non-compete / exclusivity → RED
Perpetual term without trade secret justification → RED
Hidden IP assignment or licence → RED
Disproportionate or cumulative penalty clause → RED; moderate penalty → YELLOW
One exclusion missing → at least YELLOW
Everything standard → GREEN
```

### Data protection deadlines
```
Data subject rights: 1 month from receipt (+2 months, notified within the first month)
Access repeated within < 6 months: may be considered repetitive (art. 13.3 LOPDGDD)
Breach to AEPD: 72 calendar hours from awareness
Breach to data subjects: without undue delay if high risk
DPO appointment to AEPD: 10 days
Video surveillance: delete within 1 month
Whistleblowing channel: acknowledgment 7 days; response 3 months (+3)
```

### Risk
```
1–4 GREEN | 5–9 YELLOW | 10–15 ORANGE | 16–25 RED
Severity 5 or criminal exposure → at least ORANGE
```

### Outside counsel
```
MANDATORY: litigation, criminal investigation, dawn raid (CNMC), sanctioning proceedings, Board-level matters
RECOMMENDED: novel issues, multi-jurisdiction, specialist areas, M&A
CONSIDER: complex disputes, employment, data incidents, IP, insurance
```

---

## Common Mistakes

| Mistake | Fix |
|---|---|
| Applying US concepts to Spanish contracts | Translate to the Spanish concept (lucro cesante, cesión LPI, secreto profesional) or delete |
| Treating "30 days" and "one month" as the same | RGPD: one month, date to date |
| Deleting data at once after an erasure request | Apply bloqueo (art. 32 LOPDGDD) during the limitation period |
| Accepting an exclusion of liability for culpa grave or dolo | Void under art. 1102 CC and case law; remove it |
| Relying on an "IP assignment" with no modes, term or territory | Art. 43 LPI: default 5 years and the country where granted; list the modes |
| Assuming contractors' work belongs to the company | Without a written assignment, no transfer of rights |
| Relying on ipso facto insolvency termination | Art. 156 TRLC: treated as not written |
| Filing a claim without attempting MASC | LO 1/2025: requirement to file |
| Assuming in-house counsel's emails are protected in competition investigations | Akzo Nobel: they are not; involve outside counsel |
| Accepting B2B payment terms above 60 days | Ley 3/2004: void |
| Not checking the signatory's powers | Ask for the escritura de poder or check the Registro Mercantil |
| Treating every penalty clause as RED | Lawful in Spain; assess proportionality and function |
| Citing a law without checking the consolidated version | BOE "última actualización" |

---

## Appendix A: Glossary (ES ↔ EN)

| Spanish | English | Note |
|---|---|---|
| Responsable / Encargado del tratamiento | Controller / Processor | Arts. 4.7–4.8 RGPD |
| Delegado de Protección de Datos (DPD) | Data Protection Officer | Art. 37 RGPD; art. 34 LOPDGDD |
| Bloqueo de datos | Data blocking (restricted retention) | Art. 32 LOPDGDD; no direct EU-wide equivalent |
| EIPD | DPIA | Art. 35 RGPD |
| Brecha de seguridad | Personal data breach | Art. 4.12 RGPD |
| Secreto empresarial | Trade secret | Ley 1/2019 |
| Cláusula penal | Penalty / liquidated damages clause | Arts. 1152–1155 CC |
| Daño emergente / Lucro cesante | Actual loss / Lost profit | Art. 1106 CC |
| Dolo / Culpa grave | Wilful misconduct / Gross negligence | Art. 1102 CC |
| Cesión de derechos de explotación | Assignment of copyright exploitation rights | Arts. 43–57 LPI |
| Derechos morales | Moral rights | Art. 14 LPI; cannot be waived |
| Condiciones generales de la contratación | Standard terms | Ley 7/1998 |
| Resolución por incumplimiento | Termination for breach | Art. 1124 CC |
| Desistimiento | Termination for convenience / withdrawal | — |
| Indemnización por clientela | Goodwill indemnity (agency) | Art. 28 Ley 12/1992 |
| Concurso de acreedores | Insolvency proceedings | TRLC |
| Sumisión expresa | Choice of court | Art. 55 LEC; art. 25 Bruselas I bis |
| MASC | Appropriate means of dispute resolution | LO 1/2025 |
| Costas | Legal costs | Art. 394 LEC |
| Medidas cautelares | Interim measures / injunctions | Arts. 721 ff. LEC |
| Requerimiento judicial / administrativo | Court / administrative order or request | Not a "subpoena" |
| Secreto profesional | Professional secrecy | ≈ privilege, with differences (§6.3) |
| Escritura pública / Poder notarial | Public deed / Notarised power of attorney | — |
| Burofax | Registered communication with certified content | Common way to give notice with proof |
| Sistema interno de información | Whistleblowing channel | Ley 2/2023 |
| Modelo de organización y gestión | Criminal compliance programme | Art. 31 bis CP |
| Prescripción / Caducidad | Limitation period / Time bar | Prescripción can be interrupted (art. 1973 CC); caducidad cannot |

## Appendix B: Authorities

| Area | Authority | Website |
|---|---|---|
| Data protection (Spain) | Agencia Española de Protección de Datos (AEPD) | [aepd.es](https://aepd.es) |
| Data protection (Catalonia) | Autoritat Catalana de Protecció de Dades (APDCAT) | [apdcat.gencat.cat](https://apdcat.gencat.cat) |
| Data protection (Basque Country) | Autoridad Vasca de Protección de Datos (AVPD) | [avpd.eus](https://avpd.eus) |
| Data protection (Andalusia) | Consejo de Transparencia y Protección de Datos de Andalucía | [ctpdandalucia.es](https://ctpdandalucia.es) |
| Data protection (EU) | European Data Protection Board (EDPB) | [edpb.europa.eu](https://edpb.europa.eu) |
| Competition, DSA | Comisión Nacional de los Mercados y la Competencia (CNMC) | [cnmc.es](https://cnmc.es) |
| AI | Agencia Española de Supervisión de la Inteligencia Artificial (AESIA) | [aesia.digital.gob.es](https://aesia.digital.gob.es) |
| Whistleblower protection | Autoridad Independiente de Protección del Informante (A.A.I.) | [verificar web] |
| Securities | Comisión Nacional del Mercado de Valores (CNMV) | [cnmv.es](https://cnmv.es) |
| Banking | Banco de España | [bde.es](https://bde.es) |
| Insurance | Dirección General de Seguros y Fondos de Pensiones (DGSFP) | [dgsfp.mineco.gob.es](https://dgsfp.mineco.gob.es) |
| AML | SEPBLAC | [sepblac.es](https://sepblac.es) |
| Cybersecurity (private sector) | INCIBE-CERT | [incibe.es](https://incibe.es) |
| Cybersecurity (public sector) | CCN-CERT | [ccn-cert.cni.es](https://ccn-cert.cni.es) |
| Consumers | Ministry responsible for consumer affairs and regional consumer authorities | [consumo.gob.es](https://consumo.gob.es) |
| Official gazette | Boletín Oficial del Estado | [boe.es](https://boe.es) |
| Case law | CENDOJ (Consejo General del Poder Judicial) | [poderjudicial.es](https://poderjudicial.es) |

---

## Metadata

**Version:** 2.0-es
**Based on:** legal-super-skill v1.0 by get-zeked (MIT), rewritten for Spanish and EU law.
**Main changes from v1.0:** Spanish law as the default framework; US concepts replaced (consequential damages, work for hire, privilege, litigation hold, subpoena, jury and class action waivers, attorneys' fees); LOPDGDD and AEPD practice added (bloqueo, DPO list, minors at 14, repeated access, video surveillance, LSSI, Robinson list, digital rights at work); Ley 1/2019 trade secrets; cláusula penal; LPI assignment rules; Ley 3/2004; art. 156 TRLC; Ley 12/1992; MASC (LO 1/2025); Ley 2/2023; art. 31 bis CP; DORA, Data Act, AI Act, NIS; Spanish templates; risk correction rule; RGPD deadline corrected to "one month" (+2), not "30 days (+60)"; vendor-specific tool references replaced with official Spanish and EU sources.
**License:** MIT
