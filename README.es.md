<div align="center">

# ⚖️ Legal Super-Skill — España

**Una skill de Claude para trabajo jurídico con Derecho español y de la UE**
*Contratos · NDA · RGPD + LOPDGDD · Práctica de la AEPD · Cumplimiento · Plantillas en español*

[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg)](LICENSE)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-D97757)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Derecho español](https://img.shields.io/badge/Derecho-espa%C3%B1ol%20%2B%20UE-C60B1E)](#qué-cubre)
[![Puntos por verificar](https://img.shields.io/github/issues/tsu007/legal-spain-super-skill/verificar?label=puntos%20por%20verificar&color=FBCA04)](https://github.com/tsu007/legal-spain-super-skill/issues?q=is%3Aissue+is%3Aopen+label%3Averificar)
[![Se aceptan colaboraciones](https://img.shields.io/badge/colaboraciones-bienvenidas-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) · **Español** · 🌐 [Web](https://tsu007.github.io/legal-spain-super-skill/es/)

</div>

> **No constituye asesoramiento jurídico.** La skill genera borradores para revisión por un abogado colegiado. El Derecho español cambia con frecuencia: comprueba siempre el texto consolidado en el [BOE](https://www.boe.es/buscar/legislacion.php) antes de apoyarte en una cita.

## Por qué esta skill

La mayoría de prompts y skills jurídicas para IA parten del Derecho estadounidense. Aplicadas a un contrato español, proponen exclusiones de "consequential damages", cláusulas de "work for hire", renuncias al jurado o un "litigation hold" al estilo de EE. UU., que no funcionan en Derecho español. Esta skill fija **el Derecho español y de la UE como marco por defecto** e indica a Claude qué usar en su lugar:

| Concepto estadounidense | Lo que usa la skill para España |
|---|---|
| Consequential damages | Daño emergente y lucro cesante (art. 1106 CC); sin exclusión del dolo (art. 1102 CC) |
| Work for hire | Cesión escrita de derechos de explotación conforme a la LPI (arts. 43, 45, 51 y 97) |
| Attorney-client privilege | Secreto profesional, con el límite de *Akzo Nobel* para el abogado interno |
| Subpoena / litigation hold | Requerimientos judiciales o administrativos y aviso de conservación que respeta los derechos digitales de los trabajadores |
| "Borrar a petición" | Supresión con bloqueo (art. 32 LOPDGDD) |
| Demandar directamente | Intento previo de MASC (LO 1/2025) |

## Qué cubre

- **Contratos:** revisión y redlines conforme al Código Civil y al Código de Comercio, con normas imperativas (art. 1102 CC, Ley 3/2004, art. 156 TRLC, arts. 43–45 LPI, Ley 12/1992), MASC previo a la vía judicial (LO 1/2025) y cláusulas modelo en español
- **NDA:** clasificación VERDE / AMARILLO / ROJO conforme a la Ley 1/2019 de Secretos Empresariales
- **Protección de datos:** RGPD + LOPDGDD y práctica de la AEPD: derechos de los interesados con bloqueo, DPD, notificación de brechas, LSSI y cookies, derechos digitales en el trabajo
- **Cumplimiento:** canal de denuncias (Ley 2/2023), *compliance* penal (art. 31 bis CP), prevención del blanqueo, igualdad, DORA, NIS2, Data Act, Reglamento de IA
- **Evaluación de riesgos, preparación de reuniones, comunicaciones internas** y plantillas en español para interesados, contrapartes y autoridades

El texto principal está en inglés. Las plantillas y cláusulas modelo, en español.

## Instalación

**Claude Code, como plugin** (recomendado). En una sesión de Claude Code:

```text
/plugin marketplace add tsu007/legal-spain-super-skill
/plugin install legal-spain-super-skill@legal-spain-super-skill
```

Para actualizar más adelante: `/plugin marketplace update legal-spain-super-skill`.

**Claude Code, como skill** (todos los proyectos):

```bash
mkdir -p ~/.claude/skills/legal-spain-super-skill
curl -L -o ~/.claude/skills/legal-spain-super-skill/SKILL.md https://raw.githubusercontent.com/tsu007/legal-spain-super-skill/main/SKILL.md
```

**Un solo proyecto:** coloca el archivo en `.claude/skills/legal-spain-super-skill/SKILL.md` dentro del proyecto.

**Claude.ai:** descarga [`SKILL.md`](SKILL.md), guárdalo en una carpeta llamada `legal-spain-super-skill`, comprímela en zip y súbela como skill personalizada en los ajustes de Claude.ai.

Claude carga la skill automáticamente cuando una petición trata de trabajo jurídico en España, o puedes pedirla por su nombre.

## Ejemplos de peticiones

- "Revisa este contrato SaaS desde el lado del cliente y propón redlines."
- "Clasifica este NDA en verde, amarillo o rojo."
- "Un cliente pide la supresión de sus datos. Prepara la respuesta con bloqueo."
- "Esta mañana hemos sufrido un ataque de ransomware. ¿Qué hay que notificar, a quién y en qué plazo?"
- "Prepara la nota para la reunión con la AEPD del jueves."
- "Evalúa el riesgo de no tener canal de denuncias con 60 empleados."

## Ejemplos de resultados

La carpeta [`examples/`](examples/) muestra lo que produce la skill, con empresas ficticias. También están en la [web](https://tsu007.github.io/legal-spain-super-skill/es/#examples).

- [Revisión de contrato SaaS](examples/contract-review.md): lado cliente, tres redlines imprescindibles en español y próximos pasos
- [Triaje de un NDA](examples/nda-triage.md): un NDA de la contraparte clasificado en ROJO, con motivos y redlines
- [Incidente de ransomware](examples/breach-response.md): qué notificar, a quién y en qué plazo
- [Solicitud de supresión con bloqueo](examples/erasure-request.md): registro, cálculo del plazo y carta de respuesta
- [Evaluación de riesgo](examples/risk-memo.md): sin canal de denuncias con 60 empleados

## Se buscan colaboraciones: correcciones, comentarios y mejoras

La skill mejora con la revisión de profesionales del Derecho español. Toda ayuda es bienvenida:

- **Correcciones:** un artículo mal citado, una norma desactualizada, un plazo que ha cambiado. [Abrir una corrección](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=correction.yml).
- **Sugerencias:** temas que faltan, mejores plantillas, normas sectoriales (sanidad, finanzas, sector público, Derecho foral). [Abrir una sugerencia](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=suggestion.yml).
- **Pull requests:** cambios directos en `SKILL.md`. Consulta [CONTRIBUTING.md](CONTRIBUTING.md).
- **Preguntas e ideas:** usa [Discussions](https://github.com/tsu007/legal-spain-super-skill/discussions).

Cada corrección debe apoyarse en una **fuente primaria**: BOE, EUR-Lex, CENDOJ, CURIA o la AEPD. Sigue el [Código de Conducta](CODE_OF_CONDUCT.md).

Los puntos marcados **[verificar]** en `SKILL.md` tienen cada uno su propia [issue con la etiqueta `verificar`](https://github.com/tsu007/legal-spain-super-skill/issues?q=is%3Aissue+is%3Aopen+label%3Averificar). Confirmar cualquiera de ellos es una buena primera colaboración.

## Créditos y licencia

Basada en `legal-super-skill` v1.0 de [get-zeked](https://github.com/get-zeked) (MIT), reescrita para el Derecho español y de la UE. Publicada bajo [licencia MIT](LICENSE). Los cambios figuran en el [CHANGELOG](CHANGELOG.md).
