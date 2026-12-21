<div align="center">

# ⚖️ Legal Super-Skill — España

**Una habilidad de Claude para el trabajo jurídico con Derecho español y de la UE**
*Contratos · Acuerdos de confidencialidad · RGPD + LOPDGDD · Práctica de la AEPD · Cumplimiento normativo · Plantillas en español*

[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg)](LICENSE)
[![Habilidad de Claude](https://img.shields.io/badge/Claude-habilidad-D97757)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Derecho español](https://img.shields.io/badge/Derecho-espa%C3%B1ol%20%2B%20UE-C60B1E)](#qué-cubre)
[![Puntos por verificar](https://img.shields.io/github/issues/tsu007/legal-spain-super-skill/verificar?label=puntos%20por%20verificar&color=FBCA04)](https://github.com/tsu007/legal-spain-super-skill/issues?q=is%3Aissue+is%3Aopen+label%3Averificar)
[![Se aceptan colaboraciones](https://img.shields.io/badge/colaboraciones-bienvenidas-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) · **Español** · 🌐 [Web](https://tsu007.github.io/legal-spain-super-skill/es/)

</div>

> **No constituye asesoramiento jurídico.** La habilidad genera borradores que debe revisar un abogado colegiado. El Derecho español cambia con frecuencia: comprueba siempre el texto consolidado en el [BOE](https://www.boe.es/buscar/legislacion.php) antes de apoyarte en una cita.

Una *habilidad* (en inglés, *skill*) es un conjunto de instrucciones que Claude carga cuando una tarea lo requiere. Esta le indica cómo trabajar con Derecho español.

## Por qué esta habilidad

La mayoría de las instrucciones jurídicas para IA parten del Derecho estadounidense. Aplicadas a un contrato español, proponen figuras que aquí no funcionan: exclusiones de daños indirectos al estilo de EE. UU., obras "por encargo" que pasan automáticamente al cliente, renuncias al jurado u órdenes de conservación de pruebas propias del proceso estadounidense. Esta habilidad fija **el Derecho español y de la UE como marco por defecto** e indica a Claude qué usar en su lugar:

| Figura estadounidense | Lo que usa la habilidad para España |
|---|---|
| Daños indirectos (*consequential damages*) | Daño emergente y lucro cesante (art. 1106 CC); el dolo nunca se excluye (art. 1102 CC) |
| Obra por encargo (*work for hire*) | Cesión escrita de derechos de explotación conforme a la LPI (arts. 43, 45, 51 y 97) |
| Privilegio abogado-cliente (*attorney-client privilege*) | Secreto profesional, con el límite de la sentencia *Akzo Nobel* para el abogado interno |
| Citación y orden de conservación de pruebas (*subpoena*, *litigation hold*) | Requerimientos judiciales o administrativos y un aviso de conservación de documentos que respeta los derechos digitales de los trabajadores |
| "Borrar a petición del interesado" | Supresión con bloqueo (art. 32 LOPDGDD) |
| Demandar directamente | Intento previo de un medio adecuado de solución de controversias, MASC (LO 1/2025) |

## Qué cubre

- **Contratos:** revisión y propuestas de redacción conforme al Código Civil y al Código de Comercio, con las normas imperativas (art. 1102 CC, Ley 3/2004, art. 156 TRLC, arts. 43–45 LPI, Ley 12/1992), el MASC previo a la vía judicial (LO 1/2025) y cláusulas modelo
- **Acuerdos de confidencialidad:** clasificación en VERDE / AMARILLO / ROJO conforme a la Ley 1/2019 de Secretos Empresariales
- **Protección de datos:** RGPD + LOPDGDD y práctica de la AEPD: derechos de los interesados con bloqueo, delegado de protección de datos, notificación de brechas, LSSI y cookies, derechos digitales en el trabajo
- **Cumplimiento normativo:** sistema interno de información o canal de denuncias (Ley 2/2023), responsabilidad penal de la persona jurídica (art. 31 bis CP), prevención del blanqueo de capitales, igualdad, Reglamento DORA (resiliencia operativa digital), Directiva NIS2 (ciberseguridad), Reglamento de Datos y Reglamento de Inteligencia Artificial
- **Evaluación de riesgos, preparación de reuniones, comunicaciones internas** y plantillas en español para interesados, contrapartes y autoridades

Las instrucciones internas de la habilidad están en inglés. Las plantillas, las cláusulas modelo y los términos jurídicos españoles están en español, y Claude responde en el idioma del usuario.

**Texto completo en español:** hay una traducción de consulta de toda la habilidad en [`docs/SKILL.es.md`](docs/SKILL.es.md), también en la [web](https://tsu007.github.io/legal-spain-super-skill/es/skill/). Sirve para leerla y revisarla; Claude sigue el original en inglés, que prevalece si hay diferencias.

## Instalación

**Claude Code, como complemento** (*plugin*, recomendado). En una sesión de Claude Code:

```text
/plugin marketplace add tsu007/legal-spain-super-skill
/plugin install legal-spain-super-skill@legal-spain-super-skill
```

Para actualizarla más adelante: `/plugin marketplace update legal-spain-super-skill`.

**Claude Code, como habilidad suelta** (para todos los proyectos):

```bash
mkdir -p ~/.claude/skills/legal-spain-super-skill
curl -L -o ~/.claude/skills/legal-spain-super-skill/SKILL.md https://raw.githubusercontent.com/tsu007/legal-spain-super-skill/main/SKILL.md
```

**Un solo proyecto:** coloca el archivo en `.claude/skills/legal-spain-super-skill/SKILL.md` dentro del proyecto.

**Claude.ai:** descarga [`SKILL.md`](SKILL.md), guárdalo en una carpeta llamada `legal-spain-super-skill`, comprime la carpeta en un archivo .zip y súbelo como habilidad personalizada en los ajustes de Claude.ai.

Claude carga la habilidad por sí solo cuando una petición trata de trabajo jurídico en España. También puedes pedírsela por su nombre.

## Ejemplos de peticiones

- "Revisa este contrato de software como servicio desde la posición del cliente y propón una nueva redacción de las cláusulas problemáticas."
- "Clasifica este acuerdo de confidencialidad en verde, amarillo o rojo."
- "Un cliente pide la supresión de sus datos. Prepara la respuesta con bloqueo."
- "Esta mañana hemos sufrido un ataque de secuestro de datos (*ransomware*). ¿Qué hay que notificar, a quién y en qué plazo?"
- "Prepara la nota para la reunión con la AEPD del jueves."
- "Evalúa el riesgo de no tener canal de denuncias con 60 empleados."

## Ejemplos de resultados

La carpeta [`examples/es/`](examples/es/) muestra, con empresas ficticias, lo que produce la habilidad. También están en la [web](https://tsu007.github.io/legal-spain-super-skill/es/#examples).

- [Revisión de un contrato de software como servicio](examples/es/contract-review.md): posición del cliente, tres propuestas de redacción imprescindibles y próximos pasos
- [Clasificación de un acuerdo de confidencialidad](examples/es/nda-triage.md): un acuerdo de la contraparte clasificado en ROJO, con los motivos y las propuestas de redacción
- [Ataque de secuestro de datos](examples/es/breach-response.md): qué notificar, a quién y en qué plazo
- [Solicitud de supresión con bloqueo](examples/es/erasure-request.md): registro, cálculo del plazo y carta de respuesta
- [Evaluación de riesgo](examples/es/risk-memo.md): empresa de 60 empleados sin canal de denuncias

## Se buscan colaboraciones: correcciones, comentarios y mejoras

La habilidad mejora con la revisión de profesionales del Derecho español. Toda ayuda es bienvenida:

- **Correcciones:** un artículo mal citado, una norma desactualizada, un plazo que ha cambiado. [Enviar una corrección](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=correction.yml).
- **Sugerencias:** temas que faltan, mejores plantillas, normas sectoriales (sanidad, finanzas, sector público, Derecho foral). [Enviar una sugerencia](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=suggestion.yml).
- **Cambios directos:** propón cambios en `SKILL.md` mediante una solicitud de cambios (*pull request*). Consulta la [guía para colaborar](CONTRIBUTING.md).
- **Preguntas e ideas:** usa el [foro de debate](https://github.com/tsu007/legal-spain-super-skill/discussions) del repositorio (*Discussions*).

Cada corrección debe apoyarse en una **fuente primaria**: BOE, EUR-Lex, CENDOJ, CURIA o la AEPD. Respeta el [código de conducta](CODE_OF_CONDUCT.md).

Cada punto marcado **[verificar]** en `SKILL.md` tiene su propia [incidencia abierta con la etiqueta `verificar`](https://github.com/tsu007/legal-spain-super-skill/issues?q=is%3Aissue+is%3Aopen+label%3Averificar). Confirmar cualquiera de ellos es una buena forma de empezar a colaborar.

## Créditos y licencia

Basada en `legal-super-skill` v1.0 de [get-zeked](https://github.com/get-zeked) (licencia MIT) y reescrita para el Derecho español y de la UE. Se publica bajo [licencia MIT](LICENSE). Los cambios figuran en el [registro de cambios](CHANGELOG.md).
