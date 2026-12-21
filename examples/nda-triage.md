# Example: NDA triage

> **Fictional example.** The companies, people and NDA below are invented to show the skill's output format. It is not legal advice.

## Prompt

> Clasifica este NDA que nos ha enviado Ejemplo Innovación, S.L. para hablar de una posible integración de nuestro software con su plataforma. *(NDA text attached.)*

## Output

```
## Triaje de NDA

**Acuerdo**: Acuerdo de confidencialidad unilateral (modelo de la contraparte)
**Contraparte**: Ejemplo Innovación, S.L. (CIF B00000000, ficticio)
**Finalidad**: Explorar una integración técnica entre ambas plataformas
**Fecha**: 14/12/2026
**Clasificación**: ROJO
```

### Motivos de la clasificación

The NDA fails four RED criteria in §3.3:

1. **Wrong direction.** It is unilateral in favour of the counterparty, but both sides will share technical information for an integration. A mutual NDA is needed.
2. **No independent development exclusion.** Only three of the five standard exclusions are present (public information, prior knowledge, legal requirement).
3. **Non-solicitation of employees for 24 months** (clause 7). This does not belong in an NDA, and between companies that may compete for the same staff it is a competition law risk (art. 1 Ley 15/2007).
4. **Penalty clause of €500,000 per breach, expressly cumulative with damages** (clause 9). Penalty clauses are lawful in Spain (arts. 1152–1155 CC), but this one is disproportionate to an exploratory discussion and adds to, rather than replaces, damages.

Also noted (YELLOW on their own): perpetual confidentiality for all information, not only trade secrets (clause 5); courts of the counterparty's city (acceptable).

### Incidencias

| # | Incidencia | Gravedad | Posición estándar | Redline propuesto |
|---|---|---|---|---|
| 1 | NDA unilateral | R | Mutuo para intercambios bidireccionales | Convertir en mutuo: "cada una de las Partes, en su condición de Parte Receptora…" |
| 2 | Faltan las exclusiones de desarrollo independiente y de recepción de un tercero | R | Las cinco exclusiones | Añadir: "…haya sido desarrollada de forma independiente por la Parte Receptora sin utilizar la Información Confidencial, o haya sido recibida legítimamente de un tercero sin obligación de confidencialidad" |
| 3 | No captación de empleados 24 meses (cl. 7) | R | No procede en un NDA | Suprimir la cláusula 7 |
| 4 | Cláusula penal de 500.000 € acumulable (cl. 9) | R | Sin penalidad, o moderada y sustitutiva | Suprimir; como repliegue, 30.000 € sustitutiva de la indemnización salvo dolo |
| 5 | Confidencialidad perpetua (cl. 5) | A | 3 años tras la terminación; secretos empresariales mientras lo sean | "…durante tres (3) años desde la terminación, salvo los secretos empresariales, que se protegerán mientras conserven tal condición conforme a la Ley 1/2019" |

### Ruta recomendada

Do not sign. Send our mutual NDA model to the counterparty (Template 7 in §6.3) within 3–5 business days, with a short cover note explaining that a mutual agreement fits a two-way integration discussion. Owner: Legal counsel (contracts).

### ¿Contrapropuesta con modelo propio?

Yes.

### Checks run before delivery (§8.3)

- [x] All blocks of the §3.2 checklist evaluated
- [x] Five standard exclusions checked: two missing (independent development, third-party receipt)
- [x] Penalty clause assessed for proportionality and function
- [x] Classification supported by the findings above
- [x] Routing names a role and a timeline
