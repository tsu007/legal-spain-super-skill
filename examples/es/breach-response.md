# Ejemplo: ataque de secuestro de datos — qué notificar, a quién y en qué plazo

> **Ejemplo ficticio.** La empresa, el incidente y las fechas son inventados y solo muestran el formato de los resultados de la habilidad. No constituye asesoramiento jurídico.

## Petición

> Esta mañana a las 7:40 el equipo de sistemas ha detectado un programa de secuestro de datos (*ransomware*) en nuestros servidores de Recursos Humanos. Somos una empresa de logística de 300 empleados, sin actividad financiera. ¿Qué tenemos que notificar, a quién y en qué plazo?

## Resultado

**Conclusión:** trátese como una brecha de datos personales mientras no se demuestre lo contrario. El plazo de 72 horas para notificar a la AEPD empieza a contar desde que se tuvo **conocimiento** de que había datos personales afectados, que con estos hechos es hoy a las 7:40. Fecha límite: **jueves 17/12/2026 a las 7:40**. Los fines de semana y los festivos cuentan.

### 1. Informe de incidente (apartado 6.2)

```
## Informe de incidente — Secuestro de datos en los servidores de RR. HH.
**Fecha/hora del incidente**: por determinar (cifrado detectado el 14/12/2026)
**Fecha/hora de conocimiento**: 14/12/2026, 7:40
**Notificante**: Responsable de Sistemas
**Tipo**: Brecha de datos personales (disponibilidad; confidencialidad por determinar)
**Gravedad**: Alta
```

### 2. Mapa de notificaciones

| Destinatario | ¿Obligatoria? | Plazo | Estado |
|---|---|---|---|
| **AEPD** (art. 33 RGPD), a través de su sede electrónica | **Sí, salvo que sea improbable que haya riesgo.** Los datos de RR. HH. (nóminas, cuentas bancarias, bajas médicas, que son datos de salud) hacen probable el riesgo | 72 horas: 17/12/2026, 7:40. La primera notificación puede ser parcial y completarse después (art. 33.4) | Pendiente |
| **Empleados** (art. 34 RGPD) | Probablemente sí, si se confirma la extracción de datos (cuentas bancarias, datos de salud) | Sin dilación indebida, en cuanto se confirme la extracción | Pendiente del análisis forense |
| **INCIBE-CERT** | Solo si la empresa está incluida en el ámbito de la normativa NIS vigente **[verificar]**. Una empresa de logística puede estarlo como operador de transporte, según su tamaño y actividad | Según la normativa vigente | Valorar hoy |
| **Aseguradora de ciberriesgos** | Revisar la póliza: los plazos de aviso suelen ser de 24 a 72 horas y condicionan la cobertura | Según la póliza | Hoy |
| **Policía o Guardia Civil** (denuncia) | Recomendable: la exigen las aseguradoras y sirve como prueba | Sin plazo legal | Recomendada |
| **Representantes de los trabajadores** | Valorar informar al comité de empresa, según los acuerdos internos | — | Por decidir |
| Banco de España / CNMV (Reglamento DORA) | No: no es una entidad financiera | — | No aplica |

### 3. Primeras 72 horas (apartado 10.2)

**Horas 0 a 4**
- [x] Aislar los servidores afectados y revocar las credenciales comprometidas
- [ ] Conservar las pruebas: no borrar ni reinstalar nada antes de obtener una copia forense
- [ ] Equipo de respuesta: Asesoría Jurídica, Sistemas, delegado de protección de datos, RR. HH., Comunicación y Dirección
- [ ] Abrir el expediente e iniciar el registro de brechas (art. 33.5 RGPD)
- [ ] **No contactar ni pagar a los atacantes** sin la Asesoría Jurídica, la Dirección, el abogado externo y la aseguradora

**Horas 4 a 24**
- [ ] Confirmar qué datos había en los servidores: nóminas, cuentas bancarias, documentos de identidad, bajas médicas (datos de salud, art. 9 RGPD), afiliación sindical para las cuotas descontadas en nómina (categoría especial)
- [ ] Buscar indicios de extracción de datos (tráfico de salida, vigilancia de los sitios donde se publican datos robados)
- [ ] Número de personas afectadas (empleados, antiguos empleados, familiares que constan en los expedientes)
- [ ] Utilizar la herramienta *Comunica-Brecha RGPD* de la AEPD como apoyo para decidir si se informa a los empleados

**Horas 24 a 72**
- [ ] Presentar la notificación a la AEPD con lo que se sepa: naturaleza, categorías y número aproximado, contacto del delegado de protección de datos, consecuencias probables y medidas adoptadas (art. 33.3)
- [ ] Documentar el razonamiento de cada decisión de notificar o no notificar

**Después de las 72 horas**
- [ ] Si hay alto riesgo, informar a los empleados (plantilla 5, apartado 6.3): qué ha ocurrido, datos afectados, consecuencias, medidas y recomendaciones (vigilar los movimientos bancarios, desconfiar de mensajes fraudulentos)
- [ ] Completar la notificación a la AEPD a medida que se conozcan los hechos
- [ ] Lecciones aprendidas: copias de seguridad, segmentación de la red, autenticación de doble factor y conservación de datos antiguos de RR. HH.

### 4. Supuestos de escalado detectados (apartado 6.4)

- Posible delito cometido por terceros (denuncia)
- Probable atención mediática si se publican los datos
- Categorías especiales de datos (salud, afiliación sindical)

**Recomendación:** informar ya a la Dirección y contratar a un despacho externo con experiencia en respuesta a incidentes. Puntuación de riesgo: gravedad 4 × probabilidad 4 = **16 (ROJO)**.
