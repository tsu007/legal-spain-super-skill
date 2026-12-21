# Ejemplo: revisión de un contrato de software como servicio (posición del cliente)

> **Ejemplo ficticio.** Las empresas y el contrato son inventados y solo muestran el formato de los resultados de la habilidad. No constituye asesoramiento jurídico.

## Petición

> Revisa este contrato de software como servicio de Ejemplo Nube, S.L. desde nuestra posición de cliente. Lo vamos a usar para gestionar los datos de nuestros clientes. Valor aproximado: 48.000 € al año. *(Se adjunta el contrato.)*

## Resultado

```
## Informe de revisión contractual

**Contrato**: Contrato de suscripción de software como servicio (servicios + licencia de uso)
**Contraparte**: Ejemplo Nube, S.L. (CIF B00000001, ficticio)
**Firmante de la contraparte y poderes**: Director Comercial — poder no aportado (pendiente)
**Nuestra posición**: Cliente
**Ley aplicable y jurisdicción**: Ley española; Juzgados de Valencia
**¿Condiciones generales?**: Sí (modelo estándar del proveedor)   **¿Consumidor?**: No
**Fecha de revisión**: 15/12/2026   **Revisor**: Asesoría Jurídica
**Riesgo global**: ROJO
```

### Resumen

El contrato es el modelo estándar del proveedor y está muy inclinado a su favor. Antes de firmar hay que resolver tres puntos: el límite de responsabilidad es muy bajo e intenta excluir la culpa grave; no hay contrato de encargado del tratamiento aunque se van a tratar datos de clientes; y el pago a 90 días supera el máximo que permite la Ley de morosidad entre empresas. Recomendación: negociar, empezando por los puntos de nivel 1.

### Análisis por cláusulas

| Cláusula | Clasificación | Problema | Prioridad |
|---|---|---|---|
| 9. Limitación de responsabilidad | ROJO | Límite de tres meses de cuotas (≈12.000 €); excluye la "negligencia grave" | N1 |
| 11. Protección de datos | ROJO | Solo una cláusula genérica; sin el contenido del art. 28 RGPD | N1 |
| 6. Pago | ROJO | 90 días desde la factura: supera el máximo de 60 días (art. 4 de la Ley 3/2004) | N1 |
| 14. Resolución | AMARILLO | El proveedor puede resolver si el cliente es declarado en concurso (ineficaz conforme al art. 156 TRLC); sin asistencia para la salida | N2 |
| 10. Indemnidad | AMARILLO | El cliente mantiene indemne al proveedor por "cualquier uso"; el proveedor no responde de infracciones de propiedad intelectual | N2 |
| 3. Duración | AMARILLO | Prórroga automática de dos años con seis meses de preaviso | N2 |
| 18. Jurisdicción | VERDE | Ley española, Juzgados de Valencia; sin paso previo de MASC | N3 |
| — Firma | Pendiente | No se ha aportado el poder del firmante | N1 |

### Propuestas de redacción (primero el nivel 1)

**Cláusula**: 9. Limitación de responsabilidad
**Redacción actual**: "La responsabilidad total del Proveedor no excederá del importe abonado en los tres (3) meses anteriores y en ningún caso responderá por negligencia grave, lucro cesante o pérdida de datos."
**Propuesta**: "La responsabilidad total ~~del Proveedor~~ [de cada Parte] no excederá del importe abonado en los ~~tres (3)~~ [doce (12)] meses anteriores ~~y en ningún caso responderá por negligencia grave, lucro cesante o pérdida de datos~~. [Ninguna de las Partes responderá del lucro cesante. Las limitaciones anteriores no se aplicarán en caso de dolo o culpa grave, incumplimiento de las obligaciones de confidencialidad o de protección de datos, ni a la pérdida de datos imputable al Proveedor.]"
**Justificación**: La exclusión de responsabilidad por culpa grave no sería eficaz (art. 1102 CC y jurisprudencia), y un límite de tres meses no guarda proporción con el riesgo de un servicio que alojará datos de clientes.
**Prioridad**: Imprescindible
**Posición de repliegue**: límite de doce meses con un mínimo de 50.000 €; pérdida de datos con un sublímite propio.

**Cláusula**: 11. Protección de datos
**Redacción actual**: "El Proveedor cumplirá la normativa de protección de datos aplicable."
**Propuesta**: [Sustituir por un anexo de encargado del tratamiento conforme al art. 28.3 RGPD: instrucciones documentadas, confidencialidad, medidas del art. 32, subencargados con aviso y derecho de oposición, asistencia, notificación de brechas en 24 horas, devolución o supresión al término con bloqueo cuando proceda, y auditoría.]
**Justificación**: El tratamiento de los datos de nuestros clientes por cuenta nuestra exige un contrato de encargo con el contenido mínimo del art. 28.3 RGPD.
**Prioridad**: Imprescindible
**Posición de repliegue**: aceptar el contrato de encargo estándar del proveedor si cubre el art. 28.3 y fija un plazo concreto de notificación de brechas.

**Cláusula**: 6. Pago
**Redacción actual**: "Las facturas se abonarán a noventa (90) días desde su emisión."
**Propuesta**: "Las facturas se abonarán a ~~noventa (90)~~ [treinta (30)] días desde su ~~emisión~~ [recepción]."
**Justificación**: El plazo máximo que pueden pactar las empresas es de 60 días (art. 4 de la Ley 3/2004); los plazos superiores son nulos.
**Prioridad**: Imprescindible
**Posición de repliegue**: 60 días.

### Próximos pasos

1. Pedir la escritura de poder del firmante — Asesoría Jurídica — 18/12/2026
2. Enviar las propuestas de nivel 1 y nuestro anexo de encargado del tratamiento — Asesoría Jurídica — 18/12/2026
3. Pedir a Sistemas el certificado ISO 27001 del proveedor y la ubicación de los datos — Sistemas — 22/12/2026
4. Reunión de negociación sobre los puntos de nivel 2 — Asesoría Jurídica y Compras — semana del 11/01/2027
