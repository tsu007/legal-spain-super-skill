# Example: erasure request with bloqueo

> **Fictional example.** The shop, customer and dates below are invented to show the skill's output format. It is not legal advice.

## Prompt

> Una clienta de nuestra tienda online, Laura Ejemplo, nos pide por email que borremos todos sus datos. Fue clienta de 2022 a 2025 y tiene facturas. ¿Qué hacemos?

## Output

### 1. Intake log (§4.5, step 1)

| Field | Content |
|---|---|
| Date received | 03/11/2026 |
| Right exercised | Erasure (art. 17 RGPD) |
| Requester | Laura Ejemplo, identity checked against the email and order history already held (no ID copy requested) |
| Regulation | RGPD + LOPDGDD |
| Deadline | **03/12/2026** (one month, date to date, from receipt) |
| Handler | Privacy team |

### 2. Exceptions and limits (step 2)

| Data | Decision | Basis |
|---|---|---|
| Marketing profile and newsletter subscription | Erase | No legal basis remains once she objects or withdraws consent |
| Account and order history | Erase, and **block** (bloqueo) | Art. 32 LOPDGDD: kept only for possible claims, during the 5-year contractual limitation period (art. 1964.2 CC) from the last order |
| Invoices | **Keep** (restricted access) | Legal obligation: art. 30 CCom (6 years) and tax rules (4 years, art. 66 LGT). Art. 17.3.b RGPD |
| Data held by processors (email platform, payment provider) | Instruct them to erase or block | Art. 28 contracts |

### 3. Response letter (Template 3, §6.3)

```
Asunto: Respuesta a su solicitud de supresión — Referencia SUP-2026-0142

Estimada Sra. Ejemplo:

Le confirmamos que hemos atendido su solicitud de supresión de 3 de noviembre de 2026. Sus datos han dejado de ser tratados para las finalidades para las que fueron recogidos, incluidas las comunicaciones comerciales.

Conforme al artículo 32 de la LOPDGDD, los datos de su cuenta y de sus pedidos quedarán bloqueados, es decir, conservados únicamente a disposición de jueces y tribunales, del Ministerio Fiscal o de las Administraciones Públicas competentes, para la atención de las posibles responsabilidades derivadas del tratamiento, durante el plazo de prescripción de cinco años, tras el cual serán eliminados definitivamente.

Las facturas emitidas se conservarán durante el plazo legalmente exigido por la normativa mercantil y tributaria (artículo 30 del Código de Comercio y artículo 66 de la Ley General Tributaria), conforme al artículo 17.3.b) del RGPD.

Tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es).

Atentamente,
Ejemplo Tienda Online, S.L.
```

### Checks run before delivery (§8.3)

- [x] Deadline calculated from the receipt date, not from today
- [x] Identity check proportionate and documented
- [x] All systems and processors included
- [x] Bloqueo applied, and the legal retention of invoices cited with precise provisions
- [x] AEPD complaint information included
- [x] All template variables replaced
