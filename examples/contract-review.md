# Example: SaaS contract review (customer side)

> **Fictional example.** The companies and contract below are invented to show the skill's output format. It is not legal advice.

## Prompt

> Revisa este contrato SaaS de Ejemplo Cloud, S.L. desde nuestro lado (cliente). Lo vamos a usar para gestionar los datos de nuestros clientes. Valor aproximado: 48.000 € al año. *(Contract attached.)*

## Output

```
## Informe de revisión contractual

**Contrato**: Contrato de suscripción SaaS (servicios + licencia de uso)
**Contraparte**: Ejemplo Cloud, S.L. (CIF B00000001, ficticio)
**Firmante contraparte y poderes**: Director Comercial — poder no aportado (Pendiente)
**Nuestra posición**: Cliente
**Ley aplicable y jurisdicción**: Ley española; Juzgados de Valencia
**¿Condiciones generales?**: Sí (modelo estándar del proveedor)   **¿Consumidor?**: No
**Fecha de revisión**: 15/12/2026   **Revisor**: Asesoría Jurídica
**Riesgo global**: ROJO
```

### Resumen ejecutivo

The contract is the supplier's standard terms and leans heavily its way. Three issues must be fixed before signing: the liability cap is very low and tries to exclude gross negligence; there is no processor (encargado) agreement although customer data will be processed; and payment is at 90 days, which the Late Payment Law does not allow in B2B. Recommendation: negotiate, starting with Tier 1.

### Análisis por cláusulas

| Cláusula | Clasificación | Problema | Prioridad |
|---|---|---|---|
| 9. Limitación de responsabilidad | ROJO | Cap of 3 months' fees (≈12.000 €); excludes "negligencia grave" | N1 |
| 11. Protección de datos | ROJO | Generic clause only; no art. 28 RGPD content | N1 |
| 6. Pago | ROJO | 90 days from invoice: above the 60-day maximum (art. 4 Ley 3/2004) | N1 |
| 14. Resolución | AMARILLO | Supplier may terminate if the customer enters concurso (ineffective under art. 156 TRLC); no exit assistance | N2 |
| 10. Indemnidad | AMARILLO | Customer indemnifies supplier for "cualquier uso"; supplier gives no IP indemnity | N2 |
| 3. Duración | AMARILLO | Automatic renewal for 2 years with 6 months' notice | N2 |
| 18. Jurisdicción | VERDE | Spanish law, Valencia courts; no MASC step | N3 |
| — Firma | Pendiente | Signatory's power of attorney not provided | N1 |

### Redlines (Tier 1 first)

**Cláusula**: 9. Limitación de responsabilidad
**Redacción actual**: "La responsabilidad total del Proveedor no excederá del importe abonado en los tres (3) meses anteriores y en ningún caso responderá por negligencia grave, lucro cesante o pérdida de datos."
**Propuesta**: "La responsabilidad total ~~del Proveedor~~ [de cada Parte] no excederá del importe abonado en los ~~tres (3)~~ [doce (12)] meses anteriores ~~y en ningún caso responderá por negligencia grave, lucro cesante o pérdida de datos~~. [Ninguna de las Partes responderá del lucro cesante. Las limitaciones anteriores no se aplicarán en caso de dolo o culpa grave, incumplimiento de las obligaciones de confidencialidad o de protección de datos, ni a la pérdida de datos imputable al Proveedor.]"
**Justificación**: La exclusión de responsabilidad por culpa grave no sería eficaz (art. 1102 CC y jurisprudencia), y un límite de tres meses no guarda proporción con el riesgo de un servicio que alojará datos de clientes.
**Prioridad**: Imprescindible
**Posición de repliegue**: límite de 12 meses con un mínimo de 50.000 €; pérdida de datos con un sublímite propio.

**Cláusula**: 11. Protección de datos
**Redacción actual**: "El Proveedor cumplirá la normativa de protección de datos aplicable."
**Propuesta**: [Sustituir por un Anexo de Encargado del Tratamiento conforme al art. 28.3 RGPD: instrucciones documentadas, confidencialidad, medidas del art. 32, subencargados con aviso y derecho de oposición, asistencia, notificación de brechas en 24 h, devolución o supresión al término con bloqueo cuando proceda, auditoría.]
**Justificación**: El tratamiento de datos de nuestros clientes por cuenta nuestra exige un contrato de encargo con el contenido mínimo del art. 28.3 RGPD.
**Prioridad**: Imprescindible
**Posición de repliegue**: aceptar el DPA estándar del proveedor si cubre el art. 28.3 y fija un plazo concreto de notificación de brechas.

**Cláusula**: 6. Pago
**Redacción actual**: "Las facturas se abonarán a noventa (90) días desde su emisión."
**Propuesta**: "Las facturas se abonarán a ~~noventa (90)~~ [treinta (30)] días desde su ~~emisión~~ [recepción]."
**Justificación**: El plazo máximo pactado entre empresas es de 60 días (art. 4 Ley 3/2004); los plazos superiores son nulos.
**Prioridad**: Imprescindible
**Posición de repliegue**: 60 días.

### Próximos pasos

1. Request the signatory's power of attorney (escritura de poder) — Legal — 18/12/2026
2. Send Tier 1 redlines and our processor annex — Legal — 18/12/2026
3. Ask IT for the supplier's ISO 27001 certificate and data locations — IT — 22/12/2026
4. Negotiation call on Tier 2 points — Legal + Purchasing — w/c 11/01/2027
