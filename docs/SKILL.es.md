# Legal Super-Skill — España (traducción de consulta)

> **Traducción de consulta.** Este documento es la traducción al español de [`SKILL.md`](../SKILL.md), el archivo que Claude carga y sigue. Sirve para leer y revisar la habilidad en español. **No lo instales como habilidad**: Claude usa la versión inglesa. Si ambas versiones difieren, prevalece `SKILL.md`. Si detectas una diferencia, [abre una corrección](https://github.com/tsu007/legal-spain-super-skill/issues/new?template=correction.yml).
>
> Las plantillas y las cláusulas modelo son las mismas en las dos versiones, porque ya estaban redactadas en español.

## Presentación

Esta es una guía de trabajo para asesorías jurídicas internas y abogados cuyo marco jurídico por defecto es el **Derecho español dentro de la UE**. Cubre la revisión de contratos, la clasificación de acuerdos de confidencialidad, la protección de datos, la evaluación de riesgos, las comunicaciones, la preparación de reuniones y los controles de calidad, siempre con referencia a las leyes españolas, los reglamentos de la UE y la práctica de la AEPD.

**Principio básico:** todo resultado jurídico (propuesta de redacción, clasificación de un acuerdo de confidencialidad, informe de riesgo, respuesta en materia de protección de datos, nota de reunión) debe ser concreto, citar un precepto preciso, permitir actuar y estar comprobado antes de entregarse.

**Reglas básicas de uso de esta habilidad**
1. **Marco por defecto:** Derecho español (Derecho común: Código Civil; Derecho mercantil: Código de Comercio y leyes especiales) más el Derecho de la UE directamente aplicable (RGPD, Reglamento Roma I, Reglamento Bruselas I bis, Reglamento DORA, Reglamento de Datos, Reglamento de Inteligencia Artificial, Reglamento de Servicios Digitales). Otros ordenamientos, solo cuando los hechos lo exijan (apartado 4.8).
2. **Idioma:** responde al usuario en su idioma. Redacta **en español** (castellano) los documentos dirigidos a contrapartes, interesados, trabajadores, juzgados o autoridades españoles. Valora las lenguas cooficiales para materiales dirigidos a consumidores o al sector público autonómico (Cataluña, Comunidad Valenciana, Islas Baleares, País Vasco, Navarra, Galicia). Los documentos en otros idiomas que se presenten ante un juzgado español requieren traducción (art. 144 LEC).
3. **Derecho civil foral o especial:** Cataluña (Codi Civil de Catalunya), Aragón, Navarra, País Vasco, Galicia e Islas Baleares tienen Derecho civil propio en algunas materias (familia, sucesiones y algunas obligaciones, como la compraventa catalana y la rescisión por lesión). Señálalo cuando una de las partes o el objeto del contrato esté vinculado a uno de esos territorios.
4. **Vigencia de las normas:** el Derecho español cambia con frecuencia. Cita el **texto consolidado del BOE** (boe.es → "Legislación consolidada", comprobando la fecha de "última actualización") y, para el Derecho de la UE, **EUR-Lex**. Los puntos marcados **[verificar]** estaban en evolución al redactar este texto: comprueba su estado antes de apoyarte en ellos.
5. **No sustituye a un abogado:** los resultados son borradores para revisión por un abogado colegiado. Los asuntos con un supuesto de escalado (apartado 6.4) deben indicarlo expresamente.

**Usa esta habilidad para:**
- Revisar y proponer nueva redacción de contratos sujetos a Derecho español o con partes españolas
- Examinar y clasificar acuerdos de confidencialidad (VERDE / AMARILLO / ROJO)
- Cumplimiento del RGPD + LOPDGDD, asuntos ante la AEPD y contratos de encargado del tratamiento
- Solicitudes de ejercicio de derechos, incluido el bloqueo (art. 32 LOPDGDD)
- Brechas de datos personales y notificación de incidentes conforme a NIS y DORA
- Evaluación de riesgos, escalado, responsabilidad penal de la persona jurídica (art. 31 bis CP) y canales de denuncias
- Notas de reunión, seguimiento de acciones y comunicaciones jurídicas internas y externas en español

---

## Apartado 1: Mapa de contenidos

| Contenido | Apartado |
|---|---|
| Método de revisión de contratos y particularidades españolas (poderes, forma, condiciones generales, concurso) | 2 |
| Listas de comprobación de cláusulas adaptadas al Derecho español (responsabilidad, cláusula penal, propiedad intelectual, jurisdicción, MASC) | 2.2 |
| Formato de las propuestas de redacción y cláusulas modelo en español | 2.4, 2.7 |
| Clasificación de acuerdos de confidencialidad conforme a la Ley 1/2019 de Secretos Empresariales | 3 |
| Referencia rápida de RGPD + LOPDGDD y obligación de designar delegado de protección de datos (art. 34 LOPDGDD) | 4.1–4.2 |
| Lista de comprobación del encargado del tratamiento (art. 28 RGPD) y transferencias internacionales | 4.3–4.4 |
| Procedimiento de ejercicio de derechos, plazos y bloqueo | 4.5 |
| LSSI, cookies, llamadas comerciales, Lista Robinson y derechos digitales en el trabajo | 4.6 |
| Otras materias reguladas (canal de denuncias, blanqueo, igualdad, Reglamento de IA, DORA, NIS) | 4.7 |
| Ordenamientos no españoles (solo cuando proceda) | 4.8 |
| Matriz de gravedad × probabilidad, registro de riesgos y criterios para acudir a un despacho externo | 5 |
| Normas de redacción, formatos internos, plantillas en español y supuestos de escalado | 6 |
| Notas de reunión, acciones y planes de proyecto | 7 |
| Comprobación antes de la entrega | 8 |
| Fuentes de consulta y herramientas conectadas | 9 |
| Posiciones de partida, respuesta a brechas, calendario de cumplimiento, preguntas frecuentes y guía de tono | 10 |
| Diagramas de decisión | 11 |
| Herramientas jurídicas y criterios de archivo | 12 |
| Glosario español-inglés y autoridades | Anexos A–B |

---

## Apartado 2: Revisión de contratos y propuestas de redacción (Derecho español)

### 2.1 Método de revisión

Antes de revisar un contrato:
1. **Identifica el tipo de contrato** y su calificación en Derecho español: arrendamiento de servicios (art. 1544 CC), contrato de obra, compraventa mercantil (arts. 325 y ss. CCom), licencia, agencia (Ley 12/1992), distribución (atípico; se aplican por analogía las normas de agencia), franquicia, suministro, software como servicio (atípico: servicios más licencia), *joint venture* o UTE, o contrato del sector público (Ley 9/2017, LCSP: rigen los *pliegos*, que por lo general **no se negocian**).
2. **Identifica tu posición:** proveedor o cliente, licenciante o licenciatario, responsable o encargado del tratamiento.
3. **Comprueba la contraparte y al firmante:** datos de la sociedad (denominación, CIF/NIF, domicilio, datos registrales) y si el firmante tiene **poder suficiente** (administrador o apoderado con *escritura de poder*; consúltalo en el Registro Mercantil o pide copia). Un contrato firmado sin poder puede no obligar a la sociedad hasta que lo ratifique (art. 1259 CC).
4. **Comprueba si existe un manual de negociación** de la organización. Si no existe, usa las posiciones de partida del apartado 10.1.
5. **Lee el contrato completo antes de señalar nada.** Las cláusulas se influyen entre sí: una obligación de indemnidad sin límite puede quedar matizada por la cláusula de limitación de responsabilidad, y los anexos pueden prevalecer sobre el cuerpo del contrato.
6. **Comprueba si son condiciones generales de la contratación.** Si las cláusulas están predispuestas e impuestas para una pluralidad de contratos, se aplica la Ley 7/1998 (LCGC), **también entre empresas**: para incorporarse, deben ser transparentes, claras y aceptadas (arts. 5 y 7 LCGC), y las dudas se interpretan contra quien las redactó (art. 6.2 LCGC; art. 1288 CC). El control de abusividad (TRLGDCU, RDLeg 1/2007) protege **solo a los consumidores**. Si la contraparte es un consumidor, utiliza la lista del apartado 2.2.10.
7. **Analiza cada cláusula relevante** frente al manual o las posiciones de partida y, después, **valora el equilibrio del conjunto.**

**Reglas de interpretación que conviene tener presentes:** si los términos son claros, prevalece su sentido literal (art. 1281 CC). Si no lo son, atiende a la intención común, a los actos de las partes (art. 1282 CC) y a la interpretación sistemática (art. 1285 CC). La autonomía de la voluntad tiene como límites la ley, la moral y el orden público (art. 1255 CC). La validez y el cumplimiento no pueden dejarse al arbitrio de una de las partes (art. 1256 CC).

### 2.2 Lista de comprobación de cláusulas

#### 2.2.1 Limitación de responsabilidad
- [ ] Límite: importe fijo en euros, múltiplo de las cuotas o sin límite
- [ ] Recíproco o asimétrico
- [ ] Exclusiones del límite (lo que queda sin límite)
- [ ] Partidas de daño excluidas, expresadas **en términos españoles**: *daño emergente* y *lucro cesante* (art. 1106 CC), y daños indirectos. El concepto estadounidense de *consequential damages* (daños indirectos o consecuenciales) no tiene equivalente exacto: defínelo o enumera las partidas excluidas (lucro cesante, pérdida de negocio, pérdida de datos, daño reputacional).
- [ ] Límite por reclamación, por año o acumulado
- [ ] **Límites imperativos:** la responsabilidad por **dolo** **no puede excluirse ni renunciarse de antemano** (art. 1102 CC). La jurisprudencia suele extender esta regla a la **culpa grave**, por lo que las exclusiones por culpa grave corren el riesgo de ser nulas. Tampoco puede excluirse la responsabilidad por **daños personales** ni la responsabilidad por productos frente a consumidores (TRLGDCU).
- [ ] Recuerda la regla general: el deudor de buena fe responde de los daños previsibles; el deudor doloso, de todos los que conocidamente se deriven del incumplimiento (art. 1107 CC). Los tribunales pueden moderar la responsabilidad por negligencia (art. 1103 CC).
- [ ] **En Derecho español no existen los daños punitivos:** suprime esas referencias o considéralas sin efecto.

**Problemas habituales:** límites muy bajos en comparación con el valor del contrato; exclusiones asimétricas; exclusiones tan amplias que el límite desaparece; cláusulas que pretenden excluir la responsabilidad por dolo o culpa grave (nulas, y restan credibilidad en la negociación); redacciones al estilo estadounidense sobre *consequential damages* sin definirlos.

#### 2.2.2 Cláusula penal e indemnizaciones pactadas
- [ ] Existencia de cláusula penal (arts. 1152 a 1155 CC). **Las cláusulas penales son válidas y habituales en España**, también en acuerdos de confidencialidad y en niveles de servicio.
- [ ] Función: sustitutiva de la indemnización de daños (regla por defecto: la pena sustituye a la indemnización salvo pacto en contrario, art. 1152 CC) o acumulativa o punitiva (debe pactarse **expresamente**)
- [ ] Importe proporcionado al daño previsible
- [ ] Moderación: el juez puede reducir la pena cuando la obligación se haya cumplido **en parte o irregularmente** (art. 1154 CC). El Tribunal Supremo no la modera cuando la pena se pactó precisamente para el incumplimiento producido, por lo que conviene definir el supuesto con precisión.
- [ ] Relación con el límite de responsabilidad (¿la pena está dentro o fuera del límite?)

#### 2.2.3 Indemnidad (mantener indemne)
- [ ] Recíproca o unilateral
- [ ] Supuestos: reclamaciones de terceros por propiedad intelectual o industrial, brechas de datos, daños personales, incumplimiento normativo, incumplimiento de garantías
- [ ] Con límite o sin él; relación con el apartado 2.2.1
- [ ] Procedimiento: plazo de aviso, dirección de la defensa, colaboración, prohibición de transigir sin consentimiento
- [ ] Deber de mitigar el daño (derivado de la buena fe, art. 1258 CC; conviene recogerlo expresamente)
- [ ] Duración tras la terminación. Ten en cuenta los plazos de prescripción: **cinco años** para las acciones contractuales (art. 1964.2 CC) y **un año** para la responsabilidad extracontractual (art. 1968 CC).

**Problemas habituales:** indemnidad por "cualquier incumplimiento" (convierte una responsabilidad limitada en ilimitada); falta de control de la defensa; duración indefinida.

#### 2.2.4 Propiedad intelectual e industrial
- [ ] Cada parte conserva su propiedad intelectual o industrial previa
- [ ] **Cesión de derechos de explotación** de propiedad intelectual conforme a la **LPI (RDLeg 1/1996)**:
  - debe constar **por escrito** (art. 45 LPI)
  - se limita a los derechos y modalidades de explotación **expresamente** previstos; si no se indica la duración o el ámbito territorial, se entiende limitada a **cinco años** y al **país en que se realice** (art. 43.2 LPI)
  - es **nula** la cesión de la **obra futura** en su conjunto y la de modalidades de explotación desconocidas al tiempo de la cesión (art. 43.3 a 43.5 LPI)
  - los **derechos morales** (paternidad, integridad) son **irrenunciables e inalienables** (art. 14 LPI). Usa con cautela las cláusulas de compromiso de no ejercitarlos.
- [ ] **En Derecho español no existe la "obra por encargo" estadounidense (*work for hire*).** En su lugar:
  - obras de trabajadores asalariados: los derechos de explotación se transmiten al empresario para el ejercicio de su actividad habitual, en la medida prevista en el contrato de trabajo (art. 51 LPI)
  - los **programas de ordenador** creados por un trabajador en el ejercicio de sus funciones pertenecen en exclusiva al empresario (art. 97.4 LPI)
  - las **invenciones** realizadas por trabajadores en el marco de funciones de investigación pertenecen al empresario (arts. 15 a 17 de la Ley 24/2015 de Patentes), y en algunos casos el trabajador tiene derecho a una remuneración
  - **colaboradores externos** (autónomos, consultores, agencias): **sin una cesión escrita y expresa no se transmite nada.** Es una carencia frecuente.
- [ ] Licencias: alcance, exclusividad, territorio, duración, sublicencia y modalidades de explotación
- [ ] Componentes de código abierto y obligaciones de sus licencias
- [ ] Cláusulas sobre sugerencias y comentarios del cliente: alcance y si equivalen a una cesión

#### 2.2.5 Protección de datos
- [ ] Papeles bien calificados: **responsable**, **encargado**, corresponsables (art. 26 RGPD) o responsables independientes
- [ ] Existe contrato de encargado del tratamiento (art. 28.3 RGPD), incorporado o como anexo (lista en el apartado 4.3)
- [ ] Subencargados: autorización previa (específica o general) con aviso y derecho de oposición
- [ ] Notificación de brechas del encargado al responsable "sin dilación indebida" (art. 33.2 RGPD). Fija un plazo **concreto** (24 a 48 horas) para que el responsable pueda cumplir su plazo de 72 horas ante la AEPD.
- [ ] Transferencias internacionales (apartado 4.4)
- [ ] Devolución o supresión al terminar el contrato. **Ten en cuenta el bloqueo** (art. 32 LOPDGDD): puede ser necesario bloquear los datos (conservarlos con acceso restringido, solo a disposición de jueces, Ministerio Fiscal y autoridades competentes) durante el plazo de prescripción de las posibles responsabilidades, en lugar de suprimirlos de inmediato.
- [ ] Medidas de seguridad (art. 32 RGPD). Para clientes del **sector público**, el **ENS (RD 311/2022)** es obligatorio para los proveedores incluidos en su ámbito. En los demás casos, la referencia habitual es la norma ISO/IEC 27001 (para proveedores estadounidenses puede aceptarse el informe SOC 2).
- [ ] Derecho de auditoría

#### 2.2.6 Duración y resolución
- [ ] Duración inicial, prórrogas y preaviso de no renovación
- [ ] **Contratos de duración indefinida:** por lo general, pueden extinguirse unilateralmente con un preaviso razonable (no se admiten las vinculaciones perpetuas). Fija el plazo de preaviso expresamente.
- [ ] **Resolución por incumplimiento:** el art. 1124 CC permite a la parte perjudicada resolver por incumplimiento grave (esencial) y reclamar daños. Define los incumplimientos esenciales, el plazo de subsanación y el procedimiento (una forma fehaciente de comunicación, como el burofax con acuse de recibo y certificación de contenido).
- [ ] Desistimiento unilateral: preaviso y compensación
- [ ] **Concurso de acreedores:** se tiene por no puesta la cláusula que permita resolver el contrato **por la sola declaración de concurso** (art. 156 TRLC, RDLeg 1/2020). No confíes en cláusulas de resolución automática por concurso; usa supuestos basados en el incumplimiento.
- [ ] **Agencia y distribución:** los contratos de agencia de duración indefinida exigen un preaviso de un mes por cada año de vigencia, con un máximo de **seis meses** (art. 25 de la Ley 12/1992), y puede deberse una **indemnización por clientela** (art. 28). Los tribunales pueden aplicarlo por analogía a los distribuidores.
- [ ] Efectos de la terminación: devolución de datos, asistencia para la transición y cláusulas que subsisten
- [ ] **Contratos con consumidores:** no pueden ponerse obstáculos a la terminación, y debe poder terminarse por el mismo medio por el que se celebró el contrato (art. 62 TRLGDCU)

#### 2.2.7 Fuerza mayor y alteración de las circunstancias
- [ ] Definición y procedimiento de fuerza mayor (art. 1105 CC: sucesos imprevisibles o inevitables)
- [ ] Alteración sobrevenida de las circunstancias: el Tribunal Supremo aplica la cláusula *rebus sic stantibus* de forma **restrictiva**. Si se quiere un mecanismo de renegociación, pacta una cláusula expresa.

#### 2.2.8 Pago
- [ ] **Ley de morosidad (Ley 3/2004):** entre empresas, plazo de pago de 30 días por defecto, ampliable por pacto hasta un **máximo de 60 días** (art. 4). Los plazos superiores son nulos. Interés legal de demora: tipo del BCE más 8 puntos, y una cantidad fija de 40 € por costes de cobro.
- [ ] Tratamiento del IVA y de las retenciones
- [ ] Facturación: España está implantando la factura electrónica obligatoria entre empresas conforme a la Ley 18/2022 "Crea y Crece" **[verificar el calendario reglamentario]**

#### 2.2.9 Ley aplicable, jurisdicción y solución de controversias
- [ ] **Ley aplicable:** elegida conforme al Reglamento Roma I (Reglamento 593/2008, art. 3). En contratos internos, Derecho común español. Comprueba si es aplicable algún Derecho civil foral o especial (ver las reglas básicas).
- [ ] **Jurisdicción:** elección de foro conforme al **Reglamento Bruselas I bis** (Reglamento 1215/2012, art. 25) en los casos con elemento europeo. En los internos, la sumisión expresa a los juzgados de una ciudad concreta (arts. 55 y 56 LEC) es válida, **salvo** en contratos de adhesión y con consumidores y cuando haya fueros imperativos (art. 54 LEC).
- [ ] **Juzgados:** desde la LO 1/2025, los juzgados unipersonales se han reorganizado en *Tribunales de Instancia* con secciones especializadas (por ejemplo, la Sección de lo Mercantil). Indica la ciudad ("los Juzgados y Tribunales de Madrid capital") en lugar de un juzgado concreto.
- [ ] **MASC antes de demandar (LO 1/2025, en vigor desde el 3 de abril de 2025):** en la mayoría de las reclamaciones civiles y mercantiles, **haber intentado un medio adecuado de solución de controversias** (MASC: negociación entre las partes o sus abogados, mediación conforme a la Ley 5/2012, conciliación, opinión de un experto independiente, oferta vinculante confidencial) es un **requisito de procedibilidad** para presentar la demanda. Hay excepciones (ver la LO 1/2025) **[verificar el alcance]**. La negativa injustificada puede tener consecuencias en las costas. Los contratos deben prever un paso de MASC práctico (quién, cómo y en qué plazo, por ejemplo 30 días) para cumplir el requisito sin retrasos.
- [ ] **Arbitraje** (Ley 60/2003): convenio por escrito (art. 9). Instituciones habituales: **CIAM** (internacional, Madrid), **CAM** (Corte de Arbitraje de Madrid), **CIMA**, **CEA** y **TAB** (Tribunal Arbitral de Barcelona). Indica la sede, el idioma, el número de árbitros y el reglamento.
- [ ] **Costas:** por regla general las paga la parte vencida (art. 394 LEC), pero los honorarios de abogado repercutibles tienen como límite **la tercera parte de la cuantía** del proceso por cada litigante (art. 394.3 LEC). Las cláusulas sobre honorarios al estilo estadounidense (*attorneys' fees*) no desplazan las normas procesales.
- [ ] **Sin aplicación en España:** las renuncias al jurado (*jury waiver*) y a las acciones colectivas (*class action waiver*). Suprímelas en contratos sujetos a Derecho español. (Existen acciones colectivas de consumidores, pero una renuncia entre empresas carece de utilidad práctica.)

#### 2.2.10 Contratos con consumidores — si la contraparte es un consumidor
- [ ] TRLGDCU (RDLeg 1/2007): las cláusulas abusivas de la lista legal (arts. 85 a 90) son nulas, y se aplica el control de transparencia
- [ ] Contratos a distancia y fuera del establecimiento: **derecho de desistimiento de 14 días** (art. 102 TRLGDCU) y la información precontractual obligatoria
- [ ] Idioma: castellano (y la lengua cooficial cuando la normativa autonómica de consumo lo exija)
- [ ] Sin cláusula de sumisión en perjuicio del consumidor (art. 54 LEC; art. 90 TRLGDCU)

#### 2.2.11 Otras particularidades españolas que conviene comprobar
- [ ] **Cesión del contrato:** requiere el consentimiento de la otra parte (jurisprudencia). La cesión de un crédito (art. 1526 CC) no lo requiere, pero debe notificarse al deudor.
- [ ] **Forma:** los contratos obligan cualquiera que sea su forma (art. 1278 CC). Algunos actos requieren escritura pública (art. 1280 CC; por ejemplo, los derechos reales sobre inmuebles, para acceder al Registro de la Propiedad). Los documentos intervenidos por notario (escritura o póliza intervenida) llevan aparejada **fuerza ejecutiva** para la ejecución directa.
- [ ] **Firma electrónica:** Reglamento eIDAS (Reglamento 910/2014, modificado por el Reglamento 2024/1183) y Ley 6/2020. La firma cualificada equivale a la manuscrita. En juicio, si se impugna una firma simple o avanzada, hay que probarla (art. 326 LEC).
- [ ] **Derecho de la competencia (Ley 15/2007; arts. 101 y 102 TFUE):** cláusulas de exclusividad, de no competencia y de no captación de empleados. La CNMC trata los **pactos de no captación entre empresas competidoras** como posibles cárteles. Las obligaciones de no competencia verticales de más de **cinco años** quedan fuera de la exención por categorías (Reglamento 2022/720).
- [ ] **Reglamento DORA (Reglamento 2022/2554)**, si el cliente es una entidad financiera: los contratos de servicios de TIC deben incluir las cláusulas del **art. 30** (descripción del servicio, ubicación de los datos, auditoría, salida, apoyo ante incidentes, etc.)
- [ ] **Reglamento de Datos (Reglamento 2023/2854)**: no vinculan las cláusulas abusivas sobre datos impuestas unilateralmente entre empresas (art. 13). Se aplica a los contratos celebrados desde el 12 de septiembre de 2025.
- [ ] **Reglamento de Inteligencia Artificial (Reglamento 2024/1689):** si se suministra o utiliza un sistema de IA, los papeles (proveedor o responsable del despliegue), la categoría de riesgo y los deberes de información

### 2.3 Clasificación de las desviaciones

#### VERDE — Aceptable
Conforme con la posición estándar o mejor que ella, o una variación menor y razonable.
- Límite de 18 meses de cuotas cuando el estándar es de 12
- Acuerdo de confidencialidad de 2 años cuando el estándar es de 3
- Jurisdicción en otra gran ciudad española (por ejemplo, Barcelona cuando se prefiere Madrid)

**Acción:** dejar constancia. No hace falta negociar.

#### AMARILLO — Negociar
Fuera del estándar pero dentro de un margen negociable. Práctica de mercado, aunque no preferida.
- Límite de 6 meses de cuotas cuando el estándar es de 12
- Indemnidad por propiedad intelectual unilateral cuando el estándar es recíproca
- Cláusula penal proporcionada en un acuerdo de confidencialidad
- Pago a 60 días (máximo legal) cuando el estándar es de 30
- Arbitraje cuando el estándar son los juzgados

**Acción:** propuesta de redacción, posición de repliegue e impacto para el negocio de aceptar o negociar.

#### ROJO — Escalar
Fuera del margen aceptable, contrario a una norma imperativa o con un riesgo relevante.
- Sin límite, o sin cláusula de limitación, en un contrato relevante
- Indemnidad unilateral, amplia y sin límite
- Cesión de propiedad intelectual previa, o **cesión de obra futura o de modalidades de explotación desconocidas** (nula, pero revela lo que espera la contraparte)
- Tratamiento de datos personales sin contrato del art. 28
- Plazos de pago superiores a 60 días entre empresas (nulos conforme a la Ley 3/2004, y fuente de conflictos)
- Pactos de no captación o de no competencia entre competidores, o no competencia de más de cinco años
- Contrato del sector público o sujeto a DORA sin las cláusulas obligatorias

**Acción:** explicar el riesgo, ofrecer una redacción española habitual en el mercado, estimar la exposición y recomendar el cauce de escalado.

### 2.4 Formato de las propuestas de redacción

```
**Cláusula**: [referencia y nombre]
**Redacción actual**: "[cita literal]"
**Propuesta**: "[texto alternativo — añadidos entre corchetes, supresiones tachadas]"
**Justificación**: [1–2 frases, aptas para compartir con la contraparte; citar norma si refuerza la posición, p. ej. art. 1102 CC]
**Prioridad**: [Imprescindible / Importante / Deseable]
**Posición de repliegue**: [alternativa si se rechaza]
```

### 2.5 Prioridades de negociación

- **Nivel 1 — Imprescindibles:** protección frente a la responsabilidad, obligaciones de protección de datos, protección de la propiedad intelectual esencial (con una cesión válida conforme a la LPI) y cumplimiento de normas imperativas (Ley 3/2004, DORA, LCSP, Derecho de la competencia).
- **Nivel 2 — Importantes:** límite dentro del margen, alcance y reciprocidad de la indemnidad, flexibilidad para terminar, auditoría, MASC y mecanismo de solución de controversias.
- **Nivel 3 — Deseables:** ciudad preferida para los juzgados, plazos de preaviso, definiciones y certificados de seguro.

**Estrategia:** empieza por el nivel 1. Cede en el nivel 3 para obtener el nivel 2. No cedas nunca en el nivel 1 sin escalarlo.

### 2.6 Plantilla del informe de revisión contractual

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

### 2.7 Cláusulas modelo en español (puntos de partida; adáptalas al caso)

**Limitación de responsabilidad**
> "La responsabilidad total y acumulada de cada Parte derivada de o relacionada con el presente Contrato, por cualquier concepto, no excederá del importe total de las cantidades efectivamente pagadas o debidas por el Cliente en los doce (12) meses anteriores al hecho causante. Ninguna de las Partes responderá del lucro cesante, pérdida de negocio, de datos o de reputación. Las limitaciones anteriores no serán de aplicación en caso de dolo o culpa grave, daños personales, incumplimiento de las obligaciones de confidencialidad o de protección de datos, ni a las obligaciones de indemnidad por infracción de derechos de propiedad intelectual o industrial de terceros."

**Cesión de derechos de propiedad intelectual (encargo a proveedor)**
> "El Proveedor cede al Cliente, con carácter exclusivo, para todo el mundo y por el plazo máximo de protección legal, los derechos de explotación sobre los Entregables, en particular los de reproducción, distribución, comunicación pública y transformación, en cualquier modalidad y soporte conocidos a la fecha de firma, con facultad de cesión a terceros. El precio pactado incluye la remuneración por esta cesión. Lo anterior no afecta a los derechos morales del autor."

**MASC y jurisdicción**
> "Las Partes intentarán resolver de buena fe cualquier controversia mediante negociación directa entre sus representantes durante un plazo de treinta (30) días naturales desde la recepción de la comunicación fehaciente de la Parte requirente, lo que constituirá el medio adecuado de solución de controversias a efectos de la Ley Orgánica 1/2025. Transcurrido dicho plazo sin acuerdo, las Partes se someten, con renuncia expresa a cualquier otro fuero, a los Juzgados y Tribunales de [Madrid capital]."

**Confidencialidad (vinculada a la Ley 1/2019)**
> "La Parte Receptora adoptará, como mínimo, las mismas medidas razonables que aplique a su propia información confidencial, y nunca inferiores a las exigibles conforme a la Ley 1/2019, de 20 de febrero, de Secretos Empresariales, para proteger la Información Confidencial."

---

## Apartado 3: Clasificación de acuerdos de confidencialidad

### 3.1 Contexto español

- La **Ley 1/2019 de Secretos Empresariales** protege la información que (a) es secreta, (b) tiene valor empresarial precisamente por ser secreta y (c) ha sido objeto de **medidas razonables** para mantenerla en secreto (art. 1). **Un acuerdo de confidencialidad es una de las principales "medidas razonables"**: sin estos acuerdos, la protección como secreto empresarial puede decaer.
- Acciones: declarativa, de cesación, de remoción, de indemnización y de publicación de la sentencia (art. 9); medidas cautelares (arts. 721 y ss. LEC); prescripción de **tres años** (art. 11). La revelación de secretos empresariales también puede ser delito (arts. 278 a 280 CP).
- **Las cláusulas penales son válidas y habituales en los acuerdos de confidencialidad españoles.** Valora su proporcionalidad en lugar de rechazarlas de forma automática.
- Las obligaciones de confidencialidad que protegen secretos empresariales pueden durar **mientras la información siga siendo secreta**. Es legítimo, no una señal de alarma.
- El pacto de no competencia postcontractual con un **trabajador** no puede durar más de **dos años para los técnicos y seis meses para los demás trabajadores**, y requiere un interés industrial o comercial efectivo y una **compensación económica adecuada** (art. 21.2 del Estatuto de los Trabajadores). No incluyas restricciones a trabajadores dentro de un acuerdo de confidencialidad entre empresas.

### 3.2 Lista de comprobación

**Estructura**
- [ ] Recíproco o unilateral (en el sentido adecuado a la relación)
- [ ] Acuerdo independiente o cláusula dentro de un contrato más amplio
- [ ] Partes bien identificadas (denominación, CIF) y firmante con poder

**Definición de la información confidencial**
- [ ] Alcance razonable (no "toda la información de cualquier naturaleza")
- [ ] Requisitos de identificación practicables (por ejemplo, confirmar por escrito en 30 días la información comunicada verbalmente)
- [ ] Exclusiones habituales presentes (ver más abajo)

**Obligaciones de la parte receptora**
- [ ] Diligencia razonable (al menos la que aplica a su propia información y las "medidas razonables" de la Ley 1/2019)
- [ ] Uso limitado a la finalidad pactada
- [ ] Revelación limitada a quienes necesiten conocerla y estén sujetos a obligaciones equivalentes

**Exclusiones habituales (todas son necesarias para el VERDE)**
- [ ] Información pública sin culpa de la parte receptora
- [ ] Información ya conocida antes de la revelación
- [ ] Información desarrollada de forma independiente sin utilizar la información recibida
- [ ] Información recibida legítimamente de un tercero sin restricciones
- [ ] Revelación exigida por la ley, una resolución judicial o una autoridad (requerimiento judicial o administrativo), con aviso previo cuando sea legalmente posible

**Revelaciones permitidas**
- [ ] Empleados, asesores (abogados, auditores, asesores fiscales) y colaboradores sujetos a deber de confidencialidad
- [ ] Sociedades del grupo, si es necesario
- [ ] Autoridades y organismos reguladores

**Duración**
- [ ] Acuerdo de 1 a 3 años; confidencialidad de 2 a 5 años tras la terminación
- [ ] Secretos empresariales: protegidos mientras sigan siéndolo (aceptable)

**Devolución y destrucción**
- [ ] Al terminar o a petición de la otra parte
- [ ] Excepción por deberes legales de conservación (por ejemplo, seis años para la documentación empresarial, art. 30 CCom) y copias de seguridad automáticas
- [ ] Certificado de destrucción (un certificado simple es aceptable; uno jurado o notarial es gravoso)

**Remedios**
- [ ] Reconocimiento de que pueden solicitarse medidas cautelares
- [ ] **Cláusula penal:** si existe, proporcionada y con una función clara (apartado 2.2.2)
- [ ] Simétricos en un acuerdo recíproco

**Disposiciones que no deberían figurar**
- [ ] No captación de empleados (riesgo de Derecho de la competencia entre competidores; no es propia de un acuerdo de confidencialidad)
- [ ] No competencia
- [ ] Exclusividad o compromiso de no adquisición (*standstill*) fuera de operaciones societarias
- [ ] Cláusula de conocimientos residuales (peligrosa conforme a la Ley 1/2019: puede equivaler a una licencia para usar secretos empresariales)
- [ ] Cesión o licencia de propiedad intelectual o industrial
- [ ] Derechos de auditoría

**Ley aplicable y jurisdicción**
- [ ] Ley española y juzgados de una ciudad española (o una jurisdicción razonable de la UE)
- [ ] Paso de MASC practicable (LO 1/2025)

### 3.3 Reglas de clasificación

#### VERDE — Aprobación ordinaria
Se cumple **todo** lo siguiente: sentido correcto; las cinco exclusiones; duración estándar; sin no captación, no competencia ni exclusividad; sin cláusula de conocimientos residuales (o limitada a la memoria no asistida y excluyendo los secretos empresariales); jurisdicción española o razonable; sin cláusula penal o con una modesta y simétrica; revelaciones permitidas que incluyen a los asesores; excepción de conservación por deberes legales; definición razonable.
**Cauce:** aprobación conforme a la delegación de facultades. El mismo día.

#### AMARILLO — Revisión por un abogado
**Uno o varios de estos supuestos:** definición amplia pero no irrazonable; duración larga (acuerdo de cinco años, confidencialidad de siete); falta una exclusión fácil de añadir; cláusula de conocimientos residuales limitada a la memoria no asistida; jurisdicción razonable de otro país de la UE o arbitraje; pequeña asimetría; **cláusula penal de importe moderado**; sin excepción expresa de conservación.
**Cauce:** señalar los puntos concretos al abogado. De 1 a 2 días hábiles.

#### ROJO — Problemas relevantes
**Uno o varios de estos supuestos:** sentido equivocado; falta la exclusión de **desarrollo independiente** o la de **exigencia legal**; no captación o no competencia; exclusividad o compromiso de no adquisición sin contexto; duración perpetua para información que no es secreto empresarial; definición que abarca información pública o desarrollada de forma independiente; cláusula amplia de conocimientos residuales; cesión o licencia de propiedad intelectual; **cláusula penal desproporcionada** o expresamente acumulable a la indemnización; auditorías sin límites; jurisdicción de un país de fuera de la UE con arbitraje obligatorio; el documento contiene condiciones comerciales (en realidad no es un acuerdo de confidencialidad).
**Cauce:** revisión jurídica completa y contrapropuesta con nuestro modelo. No firmar. De 3 a 5 días hábiles.

### 3.4 Cuadro resumen

| Clasificación | Acción | Plazo | ¿Abogado? |
|---|---|---|---|
| VERDE | Aprobar conforme a la delegación de facultades | El mismo día | No |
| AMARILLO | Enviar al revisor con los puntos señalados | 1–2 días hábiles | Sí (revisión limitada) |
| ROJO | Revisión completa; contrapropuesta con nuestro modelo | 3–5 días hábiles | Sí (revisión completa) |

### 3.5 Plantilla de clasificación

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

## Apartado 4: Protección de datos y cumplimiento normativo (España)

### 4.1 Referencia rápida de RGPD + LOPDGDD

El marco está formado por el **RGPD (Reglamento (UE) 2016/679)** y la **LOPDGDD (Ley Orgánica 3/2018)**, que añade particularidades españolas y los derechos digitales. La autoridad de control es la **AEPD**. Las autoridades autonómicas (**APDCAT** en Cataluña, **AVPD** en el País Vasco y el **CTPDA** en Andalucía) son competentes sobre todo para el sector público de su territorio.

| Obligación | Requisito | Plazo / nota |
|---|---|---|
| Base jurídica | Documentada para cada tratamiento (art. 6 RGPD) | Antes del tratamiento |
| Categorías especiales | Art. 9 RGPD. **El consentimiento por sí solo no levanta la prohibición** para tratar datos de ideología, afiliación sindical, religión, orientación sexual, creencias u origen racial o étnico (art. 9.1 LOPDGDD) | Antes del tratamiento |
| Consentimiento de menores | **14 años** (art. 7 LOPDGDD). Por debajo de esa edad, sus progenitores o tutores. Hay una reforma en tramitación para elevarla a 16 **[verificar]** | — |
| Transparencia | Se admite la información por capas (art. 11 LOPDGDD) | En la recogida |
| Derechos de los interesados | Arts. 15 a 22 RGPD; arts. 12 a 18 LOPDGDD | **Un mes**, prorrogable **dos meses más** cuando sea necesario, avisando dentro del primer mes (art. 12.3 RGPD) |
| Registro de actividades de tratamiento | Art. 30 RGPD; art. 31 LOPDGDD (los organismos públicos deben publicar un inventario) | Permanente |
| Evaluación de impacto (EIPD) | Art. 35 RGPD; consulta las **listas de la AEPD** de tratamientos que requieren o no requieren evaluación de impacto | Antes del tratamiento |
| Brecha: notificación a la autoridad | A la AEPD por su sede electrónica | **72 horas** desde el conocimiento (horas naturales, incluidos fines de semana) |
| Brecha: comunicación a los interesados | Si hay alto riesgo (art. 34 RGPD) | Sin dilación indebida |
| Delegado de protección de datos (DPD) | Art. 37 RGPD **más la lista española** del art. 34 LOPDGDD (apartado 4.2) | Comunicar el nombramiento a la AEPD en **diez días** (art. 34.3) |
| Transferencias internacionales | Capítulo V RGPD (apartado 4.4) | Antes de la transferencia |
| Bloqueo | Art. 32 LOPDGDD (apartado 4.5) | Al rectificar o suprimir |

**Bases jurídicas (art. 6.1 RGPD):** consentimiento; contrato; obligación legal; intereses vitales; interés público o ejercicio de poderes públicos; interés legítimo (con una ponderación documentada).
**Presunciones de interés legítimo en la LOPDGDD:** datos de contacto de profesionales y empresarios individuales (art. 19); sistemas de información crediticia (ficheros de solvencia), con las condiciones del art. 20 (entre ellas, una deuda de más de **50 €** y un máximo de cinco años); operaciones mercantiles de transmisión de empresas (art. 21).
**Videovigilancia (art. 22 LOPDGDD):** cartel informativo; supresión en **un mes** salvo que las imágenes se necesiten para acreditar hechos delictivos.
**Personas fallecidas (art. 3 LOPDGDD):** los herederos y familiares pueden solicitar el acceso, la rectificación o la supresión, salvo que el fallecido lo hubiera prohibido.

**Sanciones de la AEPD:** las infracciones se clasifican en muy graves, graves y leves, con plazos de prescripción de **tres, dos y un año** (arts. 72 a 74 LOPDGDD). Multas de hasta 20 millones de euros o el 4 % del volumen de negocio mundial (art. 83 RGPD). En los procedimientos de la AEPD, el **pago voluntario** y el **reconocimiento de responsabilidad** dan derecho, cada uno, a una reducción del **20 %**, acumulables (art. 85 de la Ley 39/2015). A las Administraciones públicas no se les imponen multas, sino declaraciones de infracción y medidas (art. 77 LOPDGDD). La AEPD es una de las autoridades más activas de la UE: muchas multas pequeñas y medianas, a menudo por videovigilancia, comunicaciones comerciales, cookies y falta de base jurídica.

### 4.2 Delegado de protección de datos obligatorio en España (art. 34.1 LOPDGDD, resumen)

Además del art. 37 RGPD, deben designar un delegado de protección de datos, entre otros: los colegios profesionales; los centros docentes y las universidades; los operadores de comunicaciones electrónicas y los prestadores de servicios de la sociedad de la información que elaboren perfiles a gran escala; las entidades de crédito; las aseguradoras; las empresas de servicios de inversión; los distribuidores y comercializadores de electricidad y gas; los sistemas de información crediticia y de prevención del fraude; las entidades de publicidad y prospección comercial (incluida la investigación de mercados) que traten datos basados en preferencias o elaboren perfiles; los centros sanitarios obligados a mantener historias clínicas (no los profesionales individuales); las entidades que emitan informes comerciales sobre personas físicas; los operadores de juego en línea; las empresas de seguridad privada; y las federaciones deportivas que traten datos de menores. **Consulta la lista completa en el texto consolidado.**

### 4.3 Lista de comprobación del contrato de encargado del tratamiento (art. 28 RGPD)

**Contenido obligatorio**
- [ ] Objeto, duración, naturaleza y finalidad del tratamiento
- [ ] Tipos de datos y categorías de interesados
- [ ] Obligaciones y derechos del responsable

**Obligaciones del encargado**
- [ ] Trata los datos solo siguiendo instrucciones documentadas (salvo que el Derecho de la UE o español le obligue a otra cosa)
- [ ] Confidencialidad del personal
- [ ] Medidas de seguridad del art. 32 (en el sector público, el **ENS**)
- [ ] Subencargados: autorización; si es general, aviso de cambios y derecho de oposición; mismas obligaciones trasladadas; el encargado sigue siendo responsable
- [ ] Asistencia en el ejercicio de derechos, la seguridad, las brechas, las evaluaciones de impacto y la consulta previa
- [ ] Al terminar: devolución o supresión, **teniendo en cuenta el bloqueo** (art. 32 LOPDGDD) y los deberes legales de conservación
- [ ] Auditorías (presenciales o aceptando informes de terceros: ISO 27001, certificación ENS, SOC 2)
- [ ] Notificación de brechas al responsable en un plazo concreto (24 a 48 horas)
- [ ] El encargado debe avisar al responsable si una instrucción infringe la normativa de protección de datos

La AEPD publica orientaciones y un modelo de contrato de encargado del tratamiento; tomarlo como referencia facilita la negociación.

**Problemas habituales**

| Problema | Riesgo | Posición estándar |
|---|---|---|
| Autorización general de subencargados sin aviso | Pérdida de control sobre la cadena | Aviso y derecho de oposición |
| Sin plazo concreto para notificar brechas | El responsable incumple el plazo de 72 horas | 24 a 48 horas |
| Sin derecho de auditoría | No puede comprobarse el cumplimiento | ISO 27001 / ENS / SOC 2 y auditoría con causa |
| Sin plazo de supresión o sin referencia al bloqueo | Conservación indefinida, o supresión de datos que aún se necesitan para responder | Supresión o devolución en 30 a 90 días, con bloqueo cuando proceda |
| Ubicaciones no indicadas | Transferencias sin garantías | Enumerar las ubicaciones y avisar de los cambios |
| Cláusulas contractuales tipo antiguas (2010) | Mecanismo de transferencia no válido | Cláusulas tipo de 2021 |

### 4.4 Transferencias internacionales

- [ ] ¿El destino cuenta con una decisión de adecuación? (Incluido el **Marco de Privacidad de Datos UE-EE. UU.**, para empresas estadounidenses certificadas. El Tribunal General de la UE lo confirmó en el asunto *Latombe* (T-553/23, septiembre de 2025); puede haber un recurso pendiente ante el Tribunal de Justicia **[verificar]**.)
- [ ] Si no la tiene: **cláusulas contractuales tipo de 2021** (Decisión 2021/914) con el módulo correcto (responsable a responsable, responsable a encargado, encargado a encargado, encargado a responsable), más una **evaluación de impacto de la transferencia** y medidas complementarias si son necesarias
- [ ] Las cláusulas tipo no están pensadas para importadores que ya están sujetos al RGPD por su art. 3.2. La Comisión ha anunciado cláusulas específicas para ese caso **[verificar]**
- [ ] Normas corporativas vinculantes, o excepciones del art. 49 (de interpretación restrictiva)
- [ ] Reino Unido: decisión de adecuación (renovada en 2025 tras la *Data (Use and Access) Act 2025* **[verificar]**)
- [ ] No hace falta autorización previa de la AEPD cuando se usan cláusulas tipo o normas corporativas vinculantes. Sí para cláusulas contractuales específicas (art. 46.3 RGPD; art. 42 LOPDGDD).

### 4.5 Procedimiento de ejercicio de derechos (derechos ARCO-POL)

Derechos: acceso, rectificación, supresión ("derecho al olvido"), oposición, portabilidad, limitación y derecho a no ser objeto de decisiones automatizadas (art. 22 RGPD).

#### Paso 1: Recepción
1. Identifica el derecho y al solicitante (interesado, representante legal, progenitor o tutor de un menor de 14 años (art. 12.6 LOPDGDD), herederos (art. 3))
2. **Gratuidad** (art. 12.1 LOPDGDD). El responsable debe ofrecer un medio sencillo para ejercer los derechos y no puede rechazar una solicitud solo porque el interesado haya usado otro canal (art. 12.2)
3. Comprobación de identidad proporcionada. No pidas más datos de los necesarios (la AEPD critica que se exija por defecto una copia completa del DNI; comprueba la identidad con los datos que ya constan)
4. Registro:

| Campo | Contenido |
|---|---|
| Fecha de recepción | [fecha exacta] |
| Derecho ejercido | [—] |
| Solicitante | [identidad comprobada] |
| Normativa | RGPD + LOPDGDD |
| Plazo | [un mes desde la recepción; cálculo de fecha a fecha] |
| Responsable de la gestión | [nombre / cargo] |

#### Paso 2: Excepciones y límites
- Reclamaciones o procedimientos judiciales en curso; conservación por un litigio (apartado 6.3)
- **Plazos legales de conservación** (cuadro del apartado 10.3: seis años la documentación mercantil, cuatro años la tributaria, cuatro años la laboral y de Seguridad Social, la historia clínica al menos cinco años desde el alta, diez años la de prevención del blanqueo, etc.)
- Derechos de terceros (oculta los datos de terceros en las respuestas de acceso)
- Libertad de expresión e información (para la supresión)
- **Acceso reiterado:** ejercer el derecho de acceso más de una vez en **seis meses** puede considerarse repetitivo, salvo causa legítima (art. 13.3 LOPDGDD)
- Solicitudes manifiestamente infundadas o excesivas (art. 12.5 RGPD): pueden rechazarse o cobrarse un canon razonable, de forma motivada

#### Paso 3: Respuesta
1. Busca en todos los sistemas (incluidas copias de seguridad, correo electrónico, gestión de clientes, RR. HH. y proveedores que actúen como encargados)
2. Aplica y documenta las excepciones
3. **Supresión o rectificación → bloqueo (art. 32 LOPDGDD):** en lugar de suprimir de inmediato, **bloquea** los datos: identifícalos y consérvalos con medidas técnicas y organizativas que impidan su tratamiento (incluida su visualización), salvo para ponerlos a disposición de jueces y tribunales, del Ministerio Fiscal o de las Administraciones públicas competentes (en particular, las autoridades de protección de datos) para atender posibles responsabilidades durante su plazo de prescripción. Suprímelos al terminar ese plazo.
4. Deniega solo con un motivo jurídico concreto
5. Incluye siempre el **derecho a reclamar ante la AEPD** (www.aepd.es) y, si lo hay, el contacto del delegado de protección de datos
6. Conserva constancia de la solicitud y de la respuesta (para acreditar el cumplimiento)

#### Paso 4: Plazos
| Elemento | Plazo |
|---|---|
| Respuesta | **Un mes** desde la recepción (art. 12.3 RGPD) |
| Prórroga | **Dos meses más** si la solicitud es compleja o hay muchas, avisando al solicitante **dentro del primer mes** con los motivos |
| Cómputo | De fecha a fecha (Reglamento 1182/71 sobre plazos: si en el último mes no existe ese día, el último día del mes). No cuentes desde "hoy": cuenta desde la fecha de recepción. |

**Recordatorio sobre el cómputo de plazos en España:** los plazos por meses se cuentan de fecha a fecha. Los días hábiles **administrativos** excluyen sábados, domingos y festivos (art. 30 de la Ley 39/2015). Los días hábiles **judiciales** excluyen además **agosto** (arts. 182 y 183 LOPJ; art. 130 LEC) y, tras la LO 1/2025, el periodo del 24 de diciembre al 6 de enero **[verificar]**. Las horas del RGPD (72 horas) son horas naturales.

### 4.6 Comercio electrónico, comunicaciones comerciales y ámbito laboral

- **LSSI (Ley 34/2002):**
  - los correos electrónicos y SMS comerciales requieren **consentimiento previo**, o una relación contractual previa sobre productos similares y un medio sencillo de baja en cada mensaje (art. 21)
  - las **cookies** requieren consentimiento, salvo las estrictamente necesarias (art. 22.2). Sigue la **guía de cookies de la AEPD** (actualizada en 2023 y alineada con el CEPD): "rechazar" debe ser tan fácil y visible como "aceptar"; no se admiten casillas premarcadas; seguir navegando no es consentimiento; los muros de cookies solo con una alternativa real.
- **Llamadas comerciales no solicitadas:** prohibidas sin consentimiento previo u otra base jurídica (art. 66.1.b de la Ley 11/2022 General de Telecomunicaciones, desde junio de 2023).
- **Sistemas de exclusión publicitaria (Lista Robinson):** deben consultarse antes de enviar comunicaciones comerciales a quienes no hayan dado su consentimiento (art. 23 LOPDGDD).
- **Derechos digitales en el trabajo (arts. 87 a 91 LOPDGDD; art. 20 bis del Estatuto de los Trabajadores):**
  - uso de dispositivos de la empresa: el control solo es posible con reglas claras previas que los trabajadores conozcan (art. 87). Ver también las sentencias del TEDH *Bărbulescu* y *López Ribalda*.
  - derecho a la desconexión digital, con una política interna (art. 88)
  - videovigilancia y grabación de sonido en el trabajo: información previa (art. 89)
  - geolocalización: información previa (art. 90)
  - estas normas condicionan las investigaciones internas y los avisos de conservación de documentos (apartado 6.3)

### 4.7 Otras materias reguladas

| Materia | Norma | Puntos clave |
|---|---|---|
| Canal de denuncias | **Ley 2/2023** | Obligatorio para entidades privadas con **50 o más trabajadores** (y todas las públicas); acuse de recibo en **siete días naturales**; respuesta en **tres meses** (prorrogables otros tres); supresión de los datos a los tres meses si no se ha iniciado una investigación; protección frente a represalias; autoridad: Autoridad Independiente de Protección del Informante (A.A.I.) y autoridades autonómicas |
| Responsabilidad penal de la persona jurídica | **Art. 31 bis del Código Penal** | Un modelo de organización y gestión con un órgano de supervisión puede eximir o atenuar (art. 31 bis.2 a 5); ver la Circular de la Fiscalía General del Estado 1/2016 y la norma UNE 19601 |
| Prevención del blanqueo de capitales | **Ley 10/2010** | Sujetos obligados: diligencia debida, manual interno, comunicación al **SEPBLAC**; conservación de documentos durante **diez años** |
| Igualdad | **LO 3/2007; RD 901/2020; RD 902/2020** | Plan de igualdad para empresas de **50 o más trabajadores**; registro retributivo para **todas** las empresas; protocolo frente al acoso sexual. Directiva de transparencia retributiva de la UE (2023/970), con plazo de transposición en junio de 2026 **[verificar transposición]** |
| LGTBI | **Ley 4/2023; RD 1026/2024** | Medidas y protocolo para empresas de **más de 50** trabajadores |
| Inteligencia artificial | **Reglamento (UE) 2024/1689** | Autoridad de supervisión: **AESIA**. Prácticas prohibidas desde el 2 de febrero de 2025; modelos de uso general desde el 2 de agosto de 2025; obligaciones de alto riesgo previstas desde agosto de 2026, con una propuesta de aplazamiento en el paquete "Ómnibus Digital" de la UE **[verificar]** |
| Ciberseguridad | **Directiva NIS2 (Directiva 2022/2555)**; el RDL 12/2018 sigue aplicándose hasta que surta efecto la ley española de transposición **[verificar]** | Notificación de incidentes al CSIRT competente (INCIBE-CERT / CCN-CERT) |
| Sector financiero | **Reglamento DORA (Reglamento 2022/2554)** | Se aplica desde el 17 de enero de 2025; notificación de incidentes graves de TIC (notificación inicial en las 4 horas siguientes a su clasificación y nunca más de 24 horas desde el conocimiento; intermedia en 72 horas; final en un mes **[verificar las normas técnicas]**); cláusulas contractuales del art. 30; supervisores: Banco de España, CNMV y DGSFP |
| Servicios digitales | **Reglamento de Servicios Digitales (Reglamento 2022/2065)** | Intermediarios y plataformas; coordinador español de servicios digitales: la CNMC |
| Datos | **Reglamento de Datos (Reglamento 2023/2854)** | Se aplica desde el 12 de septiembre de 2025: acceso a los datos de productos, cambio de proveedor de servicios en la nube y cláusulas abusivas entre empresas |

### 4.8 Otros ordenamientos (solo cuando proceda)

| Territorio | Norma | Autoridad | Notas |
|---|---|---|---|
| Reino Unido | *UK GDPR* y *Data Protection Act 2018*, modificados por la *Data (Use and Access) Act 2025* | ICO | Acuerdo de transferencia internacional del Reino Unido o adenda a las cláusulas tipo |
| México | Nueva LFPDPPP (2025) **[verificar]** | Secretaría Anticorrupción y Buen Gobierno (el INAI ha desaparecido) | Habitual en grupos españoles con actividad en Latinoamérica |
| Brasil | LGPD | ANPD | Encargado de protección de datos (*encarregado*) obligatorio |
| Chile | Ley 21.719 (en vigor desde diciembre de 2026) **[verificar]** | Agencia de Protección de Datos Personales | Inspirada en el RGPD |
| Colombia | Ley 1581 de 2012 | SIC | Inscripción de las bases de datos (RNBD) |
| Argentina | Ley 25.326 | AAIP | Adecuación reconocida por la UE |
| EE. UU. (California) | CCPA/CPRA | CPPA | Solo si hay consumidores de California; contar con abogados estadounidenses |

---

## Apartado 5: Evaluación de riesgos y escalado

### 5.1 Gravedad × probabilidad

**Gravedad**
| Nivel | Denominación | Descripción |
|---|---|---|
| 1 | Insignificante | Sin impacto económico, operativo ni reputacional relevante |
| 2 | Baja | Impacto limitado; exposición inferior al 1 % del valor en juego |
| 3 | Moderada | Exposición relevante (1 % a 5 %); por ejemplo, una infracción leve ante la AEPD |
| 4 | Alta | Exposición considerable (5 % a 25 %); una infracción grave ante la AEPD; probable atención mediática |
| 5 | Crítica | Más del 25 % del valor; perturbación del negocio; infracción muy grave, exposición penal de la sociedad (art. 31 bis CP) o de sus administradores |

**Probabilidad**
| Nivel | Denominación | Descripción |
|---|---|---|
| 1 | Remota | Sin precedentes; requiere circunstancias excepcionales |
| 2 | Improbable | Precedentes limitados |
| 3 | Posible | Algunos precedentes; desencadenantes previsibles |
| 4 | Probable | Precedentes claros (por ejemplo, resoluciones similares de la AEPD); desencadenantes frecuentes |
| 5 | Casi segura | Los desencadenantes ya se han producido |

### 5.2 Puntuación y nivel

**Puntuación = Gravedad × Probabilidad**

| Puntuación | Nivel | Acción |
|---|---|---|
| 1–4 | VERDE | Aceptar; seguimiento periódico |
| 5–9 | AMARILLO | Mitigar; asignar un responsable; seguimiento activo |
| 10–15 | NARANJA | Escalar a un abogado sénior; plan de mitigación; informar a la dirección |
| 16–25 | ROJO | Escalado inmediato; despacho externo; equipo de respuesta |

**Regla correctora:** un riesgo de **gravedad 5** (o cualquier riesgo de responsabilidad penal) se clasifica **como mínimo en NARANJA**, sea cual sea su probabilidad. Si solo se multiplicara, un riesgo remoto pero catastrófico quedaría en AMARILLO.

### 5.3 Matriz

```
                       PROBABILIDAD
                  Remota Improbable Posible Probable Casi segura
                   (1)     (2)       (3)      (4)        (5)
GRAVEDAD
Crítica (5)       |  5*  |  10   |  15   |  20   |    25    |
Alta    (4)       |  4   |   8   |  12   |  16   |    20    |
Moderada (3)      |  3   |   6   |   9   |  12   |    15    |
Baja    (2)       |  2   |   4   |   6   |   8   |    10    |
Insignificante (1)|  1   |   2   |   3   |   4   |     5    |
* mínimo NARANJA por la regla correctora
```

### 5.4 Acciones por nivel

- **VERDE:** aceptar; anotar en el registro de riesgos; revisión trimestral o anual.
- **AMARILLO:** controles o negociación; un responsable; revisión mensual; definir los hechos que elevarían el nivel.
- **NARANJA:** escalar al abogado sénior y al director de la asesoría jurídica; plan de mitigación concreto; revisión semanal; valorar un despacho externo; informe completo (apartado 5.5); plan de contingencia.
- **ROJO:** escalado inmediato al director de la asesoría jurídica, a la dirección y, cuando proceda, al Consejo de Administración o a la Comisión de Auditoría y al órgano de cumplimiento penal (art. 31 bis CP); despacho externo; equipo de respuesta; aviso a las aseguradoras (D&O, ciberriesgos); protocolo de crisis; **conservación de documentos** (apartado 6.3); revisión diaria; notificaciones obligatorias (AEPD, CSIRT, Banco de España, CNMV, etc.).

### 5.5 Plantilla de informe de riesgo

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

### 5.6 Entrada del registro de riesgos

| Campo | Contenido |
|---|---|
| Identificador | Único |
| Fecha de detección | — |
| Descripción | — |
| Categoría | Contractual / Regulatorio / Litigio / Propiedad intelectual / Protección de datos / Laboral / Societario / Cumplimiento penal / Competencia / Tributario |
| Gravedad / Probabilidad / Puntuación / Nivel | — |
| Responsable | Una persona |
| Controles | Existentes |
| Estado | Abierto / Mitigado / Aceptado / Cerrado |
| Próxima revisión | Fecha |
| Notas | — |

### 5.7 Cuándo acudir a un despacho externo

**Obligatorio:** demandas presentadas por la sociedad o contra ella; **la sociedad o sus administradores investigados en un proceso penal**; **inspecciones de la CNMC**; procedimientos sancionadores formales (AEPD, CNMC, CNMV, Banco de España, Inspección de Trabajo, inspección de la AEAT); asuntos de información al mercado de valores; asuntos que requieran aprobación o información al Consejo.

**Muy recomendable:** cuestiones nuevas; varios ordenamientos; exposición superior al apetito de riesgo; materias especializadas (competencia, tributario, patentes, contratación pública, Derecho foral); cambios normativos que exijan un programa de adaptación; operaciones societarias (revisión jurídica previa, estructura, control de inversiones extranjeras conforme al art. 7 bis de la Ley 19/2003 **[verificar umbrales]**, control de concentraciones).

**A valorar:** conflictos complejos con contrapartes clave; reclamaciones laborales (despidos, acoso, represalias contra informantes); incidentes de datos; infracciones de propiedad intelectual; discrepancias con aseguradoras sobre la cobertura.

---

## Apartado 6: Redacción jurídica y comunicaciones

### 6.1 Criterios de redacción

- **Claridad:** una idea por frase; define los términos la primera vez que aparezcan; voz activa.
- **Precisión:** lenguaje exacto; cita el artículo, la norma y la fecha de la versión consolidada ("art. 1102 del Código Civil"); importes en **€**; formato de fecha español (dd/mm/aaaa) en los documentos en español.
- **Exhaustividad:** la norma y su aplicación a los hechos, las excepciones, y las acciones con responsable y fecha.
- **Tono:** adecuado al destinatario (apartado 10.5). En español, trata de *usted* a las contrapartes y a las autoridades.
- **Confidencialidad:** marca correctamente los documentos jurídicos (ver la nota sobre el secreto profesional del apartado 6.3).

### 6.2 Formatos internos

#### Informe de avances, planes y problemas
```
## [Equipo/Proyecto] — [fecha]
### Avances
- [logro concreto]
### Planes
- [acción — responsable — plazo]
### Problemas
- [bloqueo — impacto — qué se necesita]
```

#### Actualización para la dirección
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

#### Informe de incidente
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

### 6.3 Plantillas (en español)

> **Nota sobre el secreto profesional frente al *attorney-client privilege*:** en España no existe el *privilege* ni la doctrina del *work product* de EE. UU. Los abogados tienen el deber y el derecho de **secreto profesional** (art. 542.3 LOPJ; LO 5/2024 del Derecho de Defensa; Estatuto General de la Abogacía, RD 135/2021) y las comunicaciones entre abogados son confidenciales. **Advertencia para los abogados de empresa:** en las investigaciones de **competencia de la UE**, las comunicaciones con los abogados internos **no están protegidas** (TJUE, *Akzo Nobel*, C-550/07 P). Usa "CONFIDENCIAL — SUJETO A SECRETO PROFESIONAL" y cuenta con un despacho externo cuando la protección sea importante.
>
> **Nota sobre la conservación de documentos:** en España no existe el *discovery* ni el *litigation hold* de EE. UU. Aun así, hay deberes de conservación: la documentación mercantil durante seis años (art. 30 CCom), la tributaria durante cuatro años (LGT), y el deber de aportar documentos en los procesos (arts. 328 a 334 LEC; diligencias preliminares, art. 256 LEC). Destruir pruebas puede tener consecuencias procesales y penales. Todo aviso de conservación debe respetar la intimidad y los derechos digitales de los trabajadores (arts. 87 a 91 LOPDGDD).

#### Plantilla 1: Acuse de recibo de una solicitud de ejercicio de derechos
**Cuándo usarla:** cualquier solicitud de ejercicio de derechos conforme al RGPD y la LOPDGDD.
**No la uses (escala el asunto) si:** el solicitante es menor de edad o un representante legal; los datos deben conservarse por un litigio; el solicitante tiene un litigio o un conflicto laboral con la empresa; se trata de categorías especiales de datos; se trata de una persona fallecida.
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

**Seguimiento:** regístrala; comprueba la identidad de forma proporcionada; busca en todos los sistemas; revisa las excepciones (apartado 4.5); anota el plazo en la agenda.

#### Plantilla 2: Respuesta a una solicitud de acceso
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

#### Plantilla 3: Supresión con bloqueo de los datos
```
Asunto: Respuesta a su solicitud de supresión — Referencia {{referencia}}

Estimado/a {{nombre}}:

Le confirmamos que hemos atendido su solicitud de supresión de {{fecha_solicitud}}. Sus datos han dejado de ser tratados para las finalidades para las que fueron recogidos.

Conforme al artículo 32 de la LOPDGDD, los datos quedarán bloqueados, es decir, conservados únicamente a disposición de jueces y tribunales, del Ministerio Fiscal o de las Administraciones Públicas competentes, para la atención de las posibles responsabilidades derivadas del tratamiento y solo durante el plazo de prescripción de estas, [especificar: p. ej., X años], tras el cual serán eliminados definitivamente.

Tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es).

Atentamente,
[Denominación social]
```

#### Plantilla 4: Denegación (total o parcial)
**No la uses si el fundamento jurídico de la denegación no está claro: escala antes el asunto.**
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

#### Plantilla 5: Comunicación de una brecha a los afectados (art. 34 RGPD)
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

#### Plantilla 6: Aviso de conservación de documentación
**Siempre:** revisión por un abogado; acuse de recibo; alcance limitado a lo necesario; respeto a la intimidad de los trabajadores. Cuenta con RR. HH. y con la representación de los trabajadores cuando lo exija la política interna.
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
**Seguimiento:** reclama el acuse a quien no lo haya enviado en tres días hábiles; coordínate con Sistemas; registra el aviso en la herramienta de gestión de asuntos; envía un recordatorio cada 90 a 180 días; levanta el aviso por escrito cuando termine.

#### Plantilla 7: Envío de nuestro modelo de acuerdo de confidencialidad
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

#### Plantilla 8: Respuesta a un requerimiento judicial o administrativo (BORRADOR — requiere revisión por abogado)
**SIEMPRE es un borrador.** En España, el equivalente a una *subpoena* es un requerimiento judicial (exhibición de documentos, arts. 328 a 334 LEC; diligencias preliminares, art. 256 LEC; requerimientos en procesos penales) o un requerimiento administrativo (AEAT, Inspección de Trabajo, AEPD, CNMC, policía). Comprueba el plazo, la competencia del órgano requirente, el alcance, las cuestiones de datos personales y de secreto, y si procede pedir una ampliación del plazo u oponerse.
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

#### Plantilla 9: Respuesta a una consulta ordinaria de un proveedor
**No la uses si:** el proveedor discute las condiciones, amenaza con demandar o con resolver el contrato, o la respuesta puede afectar a una negociación en curso.
```
Asunto: Re: {{consulta}} — {{contrato}}

Estimado/a {{contacto}}:

Gracias por su consulta sobre {{consulta}} en relación con el {{contrato}} suscrito entre [Nuestra empresa] y {{proveedor}}.

{{respuesta}}

Para cualquier otra cuestión, puede dirigirse a {{contacto_legal}}.

Atentamente,
[Firma]
```

### 6.4 Supuestos de escalado

**Generales (todas las plantillas)**
- Posible litigio, o un requerimiento de una autoridad (AEPD, CNMC, AEAT, Inspección de Trabajo, juzgados, Ministerio Fiscal, policía)
- La respuesta podría crear un compromiso vinculante o suponer una renuncia de derechos
- Posible responsabilidad **penal** de la sociedad (art. 31 bis CP) o de personas físicas
- Atención mediática
- Una situación sin precedentes para el equipo
- Varios ordenamientos con exigencias contradictorias
- Implicación de consejeros o de la alta dirección
- Hechos relacionados con una comunicación al canal de denuncias (Ley 2/2023: confidencialidad del informante y prohibición de represalias)

**Si concurre alguno:**
1. PARA: no prepares una respuesta definitiva
2. Indica al usuario qué supuesto concurre y por qué
3. Recomienda el cauce de escalado (abogado sénior, despacho externo, responsable de cumplimiento normativo)
4. Ofrece solo un borrador marcado "BORRADOR — PARA REVISIÓN POR ABOGADO"

**Por categoría**

| Categoría | Supuestos adicionales |
|---|---|
| Ejercicio de derechos | Menor de edad; persona fallecida; datos sujetos a conservación; solicitante con un litigio o un conflicto laboral; categorías especiales; una solicitud que parece exploratoria antes de una demanda |
| Conservación de documentos | Exposición penal; alcance poco claro; conflicto con deberes de supresión (bloqueo, videovigilancia un mes); dispositivos personales de los trabajadores |
| Proveedores | Condiciones discutidas; amenazas de demanda o de resolución; negociación en curso; interpretación de una norma |
| Requerimientos judiciales o administrativos | **Siempre** un abogado; secreto profesional; datos de terceros; secretos empresariales; aportación de documentos desde otros países; plazos breves |

---

## Apartado 7: Preparación de reuniones y seguimiento de acciones

### 7.1 Método

1. **Identifica la reunión:** tipo (revisión de contrato, Consejo o comisión, proveedor, regulador, litigio, interdepartamental), participantes, orden del día, tu papel y el tiempo de preparación.
2. **Qué preparar según el tipo:**

| Tipo | Qué preparar |
|---|---|
| Revisión de contrato | Estado, puntos abiertos, historial con la contraparte, estrategia, aprobaciones internas, poderes del firmante |
| Consejo o comisión | Actualización jurídica, registro de riesgos, novedades normativas, propuestas de acuerdo; para las formalidades societarias: convocatoria, quórum y actas conforme a la LSC (RDLeg 1/2010) |
| Proveedor | Estado del contrato, cumplimiento, historial, objetivos |
| Regulador | Antecedentes, situación de cumplimiento, comunicaciones previas, coordinación con el despacho externo; plazos de la Ley 39/2015 |
| Litigio | Situación procesal, últimas novedades, estrategia, margen de acuerdo, MASC realizado o pendiente |
| Interdepartamental | Impacto jurídico de las decisiones de negocio, riesgos, cumplimiento normativo |

3. **Reúne el contexto:** calendario, correo electrónico, mensajería (Slack o Teams), repositorios de documentos, herramienta de gestión de contratos, gestión de clientes y actas anteriores.
4. **Resume** en la plantilla (apartado 7.2).
5. **Enumera las lagunas:** fuentes no disponibles, información desactualizada y cuestiones abiertas.

### 7.2 Plantilla de nota de preparación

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

### 7.3 Particularidades según el tipo

- **Revisión de contrato:** resumen de la operación, estado de la negociación, aprobaciones internas, dinámica con la contraparte, comparables y **comprobación de los poderes**.
- **Consejo o comisión:** asuntos nuevos, riesgos, novedades normativas y propuestas de acuerdo; en las sociedades cotizadas, las normas de la CNMV y el Código de Buen Gobierno.
- **Regulador:** prioridades del organismo (memoria anual y planes de la AEPD), antecedentes, situación de cumplimiento, qué puede y qué no puede decirse, y el límite del secreto profesional (abogados internos en materia de competencia: apartado 6.3).

### 7.4 Acciones

```
## Acciones de [reunión] — [fecha]
| # | Acción | Responsable | Fecha límite | Prioridad | Estado | Dependencias |
|---|---|---|---|---|---|---|
```
- Concretas ("enviar la propuesta de redacción de la cláusula 4.2 al abogado de la contraparte antes del viernes 12"), con **un solo responsable**, **una fecha cerrada**, dependencias y tipo (jurídica, de negocio o externa).
- Seguimiento: envía las acciones; recordatorios; actualiza la herramienta de gestión de contratos, la de gestión de asuntos y el registro de riesgos; archiva el acta.
- Frecuencia: prioridad alta, a diario; media, semanal; baja, mensual. Las acciones vencidas se escalan al superior del responsable.

### 7.5 Plan de proyecto jurídico

```
# [Proyecto] — Plan de proyecto jurídico
**Objetivo**: [una frase]   **Alcance**: [incluido / excluido]
**Interesados**: [—]   **Calendario**: [inicio — fin]   **Riesgo**: [—]

### Tarea [N]: [entregable]
**Responsable**: [—]  **Fecha**: [—]  **Dependencias**: [—]  **Prioridad**: [N1/N2/N3]
**Pasos**: 1. [—] 2. [—] 3. [verificación]
**Terminada cuando**: [criterio verificable]
```
Principios: un responsable y una fecha por tarea; el criterio de "terminada cuando" se define antes de empezar; puntos de control frecuentes; documenta las decisiones para que no se reabran.

---

## Apartado 8: Verificación y calidad

### 8.1 Regla

```
NINGÚN RESULTADO JURÍDICO SE ENTREGA SIN VERIFICACIÓN
```
Primero las pruebas, después las afirmaciones.

### 8.2 Control

1. **Identifica** qué comprobación demuestra que el resultado está completo y es correcto
2. **Vuelve a leer** el documento de origen
3. **Comprueba:** ¿todas las cláusulas? ¿todos los puntos de la lista? ¿citas correctas y **vigentes (texto consolidado del BOE)**? ¿plazos calculados desde la fecha correcta y con el tipo de día correcto?
4. **Corrige** antes de entregar, y deja constancia de que se hizo la comprobación
5. Solo entonces, **entrega**

### 8.3 Listas de comprobación

**Revisión de contratos**
- [ ] Analizadas todas las cláusulas relevantes
- [ ] Comprobados los poderes del firmante y los datos de la contraparte
- [ ] Determinado si hay condiciones generales o un consumidor
- [ ] Comprobadas las normas imperativas (art. 1102 CC, Ley 3/2004, art. 156 TRLC, arts. 43 a 45 LPI, Ley 12/1992, DORA o LCSP cuando proceda)
- [ ] Clasificación coherente; propuestas de redacción con el texto exacto en español, justificación y posición de repliegue
- [ ] Prioridades asignadas; próximos pasos con responsable y fecha
- [ ] Revisadas la ley aplicable, la jurisdicción y el **MASC**
- [ ] Revisada la protección de datos

**Acuerdos de confidencialidad**
- [ ] Evaluados todos los bloques de la lista del apartado 3.2
- [ ] Comprobadas las cinco exclusiones
- [ ] Valorada la proporcionalidad de la cláusula penal
- [ ] Clasificación respaldada por las conclusiones; cauce concreto

**Protección de datos**
- [ ] Identificadas la norma y la autoridad aplicables (AEPD o autonómica)
- [ ] Plazo de un mes calculado desde la recepción
- [ ] Comprobación de identidad documentada (proporcionada)
- [ ] Búsqueda en todos los sistemas; excepciones revisadas; **bloqueo** aplicado cuando proceda
- [ ] Denegación con cita de un precepto concreto; información sobre la reclamación ante la AEPD

**Riesgos**
- [ ] Gravedad y probabilidad valoradas por separado; puntuación correcta; **regla correctora** aplicada
- [ ] Más de una opción de mitigación; riesgo residual; hechos que obligan a reevaluar; próximos pasos

**Reuniones**
- [ ] Fuentes consultadas; lagunas señaladas; consideraciones jurídicas concretas; líneas rojas; seguimiento de reuniones anteriores

**Plantillas**
- [ ] Sustituidas todas las `{{variables}}`
- [ ] Citas y plazos vigentes
- [ ] Revisados los supuestos de escalado
- [ ] Marca de confidencialidad correcta
- [ ] Idioma y tratamiento adecuados (usted; lengua cooficial si es necesario)

### 8.4 Señales de alarma

- "Debería", "parece", "probablemente" al describir lo que dice una cláusula: vuelve a leerla
- Un plazo calculado de memoria, o con el tipo de día equivocado (naturales, hábiles administrativos, hábiles judiciales, agosto)
- Una cita sin comprobar la versión consolidada vigente
- Aplicar conceptos estadounidenses (*consequential damages*, *work for hire*, *discovery*, *privilege*, renuncia al jurado) a un contrato sujeto a Derecho español
- Una plantilla con variables sin completar

### 8.5 Excusas que hay que evitar

| Excusa | Realidad |
|---|---|
| "Es una cláusula estándar" | Léela: las cláusulas estándar se modifican |
| "Ya he visto este tipo de contrato" | Este no |
| "El plazo es evidente" | Calcúlalo: meses, días hábiles, agosto |
| "Ya comprobaré la norma después" | Compruébala ahora o señala la duda |
| "No hay tiempo" | Las prisas aumentan los errores |
| "Es solo una plantilla" | Las plantillas llegan a personas reales |

---

## Apartado 9: Fuentes de consulta y herramientas conectadas

### 9.1 Fuentes oficiales (por orden de prioridad)

| Necesidad | Fuente |
|---|---|
| Legislación española (consolidada) | **BOE**: boe.es (Legislación consolidada; Códigos electrónicos) |
| Legislación autonómica | Diarios oficiales de las comunidades autónomas (DOGC, BOJA, BOCM, etc.) y BOE |
| Legislación de la UE | **EUR-Lex**: eur-lex.europa.eu |
| Jurisprudencia española | **CENDOJ**: poderjudicial.es (Tribunal Supremo, Audiencias Provinciales, etc.) |
| Jurisprudencia del TJUE | **CURIA**: curia.europa.eu |
| Protección de datos | **AEPD**: aepd.es (resoluciones, guías, informes del Gabinete Jurídico); **CEPD**: edpb.europa.eu |
| Competencia | **CNMC**: cnmc.es |
| Registros y sociedades | Registro Mercantil (registradores.org), BORME |
| Doctrina registral y notarial | Resoluciones de la **DGSJFP** (publicadas en el BOE) |

**Regla:** cita la fuente primaria con su fecha. Las fuentes secundarias (blogs, boletines de despachos) solo sirven para llegar a la fuente primaria.

### 9.2 Uso de herramientas conectadas (cuando estén disponibles)

- **Calendario, correo electrónico, mensajería, documentos, gestión de contratos y gestión de clientes:** reúne contexto para las notas de reunión y el historial de los contratos. Indica siempre lo que no se ha podido comprobar.
- **Búsqueda en internet:** comprueba si una norma ha cambiado (BOE), resoluciones recientes de la AEPD sobre la misma cuestión, nuevas directrices del CEPD y el estado de los puntos marcados **[verificar]**.
- **Varios documentos a la vez:** compara un contrato de encargado del tratamiento con el contrato principal, los acuerdos de confidencialidad de una sala de datos en una operación societaria, o las condiciones de una cartera de contratos con la misma contraparte.
- **Resultados estructurados:** paquetes de propuestas de redacción, entradas del registro de riesgos, cuadros de acciones y plantillas completadas listas para revisión.

Si una fuente no se puede comprobar, dilo expresamente en el resultado, en lugar de continuar como si se hubiera comprobado.

---

## Apartado 10: Plantillas y listas de comprobación

### 10.1 Guía de negociación de referencia (contratos mercantiles y de software como servicio sujetos a Derecho español)

| Cláusula | Posición del cliente | Posición del proveedor |
|---|---|---|
| Límite de responsabilidad | Doce meses de honorarios; **el dolo y la culpa grave siempre quedan fuera del límite**, junto con los daños personales, la confidencialidad, la protección de datos y la indemnidad por propiedad intelectual | Doce meses de honorarios; las mismas exclusiones imperativas (dolo y culpa grave) |
| Daños excluidos | Lucro cesante y daños indirectos, de forma recíproca, con las salvedades anteriores | Igual |
| Cláusulas penales | Penalizaciones por niveles de servicio como sustitutivas de la indemnización, salvo en caso de dolo | Las penalizaciones como único remedio por los niveles de servicio |
| Indemnidad por propiedad intelectual | El proveedor mantiene indemne al cliente frente a reclamaciones de terceros por su software | El cliente mantiene indemne al proveedor por sus modificaciones y sus datos |
| Cesión de propiedad intelectual (entregables a medida) | Cesión por escrito, en exclusiva, para todo el mundo, por el plazo de protección, enumerando las modalidades (art. 43 LPI) | Licencia; el proveedor conserva sus herramientas y su saber hacer |
| Protección de datos | Contrato del art. 28; aviso de brechas en 24 a 48 horas; derecho de oposición a los subencargados; supresión o devolución en 30 días (con bloqueo cuando proceda) | Contrato del art. 28; aviso razonable de nuevos subencargados |
| Duración | Un año; preaviso de no renovación de 30 días | Un año; preaviso de no renovación de 90 días |
| Resolución por incumplimiento | 30 días para subsanar un incumplimiento esencial (art. 1124 CC) | Igual |
| Desistimiento | Cliente: preaviso de 30 días; devolución a prorrata | Proveedor: preaviso de 90 días |
| Insolvencia | Causas basadas en el incumplimiento (no en la declaración de concurso, art. 156 TRLC) | Igual |
| Pago | 30 días (máximo de 60 por acuerdo, Ley 3/2004) | 30 días; intereses de demora de la Ley 3/2004 |
| Ley y jurisdicción | Ley española; MASC de 30 días; juzgados de la ciudad del cliente | Ley española; MASC de 30 días; juzgados de la ciudad del proveedor |
| Cesión del contrato | Requiere consentimiento; excepción para el grupo y para un adquirente, con aviso | El proveedor puede cederlo a sociedades de su grupo |
| Niveles de servicio | Disponibilidad igual o superior al 99,9 %; penalizaciones; resolución por incumplimientos reiterados | Disponibilidad con penalizaciones |
| Seguridad | ISO 27001 (ENS en el sector público); auditoría con preaviso o con causa | ISO 27001 / ENS; acepta informes de terceros |

### 10.2 Lista de comprobación de respuesta a una brecha

#### Horas 0 a 4: valoración inicial
- [ ] Contén la brecha: aísla los sistemas y revoca las credenciales
- [ ] Conserva las pruebas (registros, sistemas); no sobrescribas nada
- [ ] Activa el equipo de respuesta: Jurídico, Seguridad, Sistemas, Comunicación, delegado de protección de datos y dirección
- [ ] Abre el asunto; marca las comunicaciones como confidenciales (apartado 6.3)
- [ ] **Pon en marcha el plazo de 72 horas** desde el conocimiento y documenta la hora exacta

#### Horas 4 a 24: alcance
- [ ] Tipo de datos (¿categorías especiales? ¿financieros? ¿credenciales? ¿menores?)
- [ ] Afectados (trabajadores, clientes, terceros) y países
- [ ] Volumen aproximado
- [ ] ¿Es una brecha de datos personales (art. 4.12 RGPD)? ¿Hay riesgo para los derechos y libertades? Usa la herramienta **"Comunica-Brecha RGPD" de la AEPD** y su guía sobre brechas
- [ ] Avisa a la aseguradora de ciberriesgos (revisa los plazos de la póliza)
- [ ] Valora las notificaciones de NIS y DORA y la presentación de una denuncia

#### Horas 24 a 72: notificación
- [ ] **AEPD:** notifica por la sede electrónica en 72 horas, salvo que sea improbable que constituya un riesgo; **documenta la decisión en ambos casos** (art. 33.5 RGPD: registro de brechas)
- [ ] Si hay afectados en otros países de la UE: ventanilla única a través de la autoridad principal (art. 56 RGPD)
- [ ] **CSIRT** (INCIBE-CERT para el sector privado / CCN-CERT para el sector público) si se aplica NIS
- [ ] **DORA:** Banco de España, CNMV o DGSFP, si es una entidad financiera
- [ ] PCI DSS (marcas de tarjetas y banco adquirente) si hay datos de tarjetas
- [ ] Afectados en otros ordenamientos (Reino Unido, Latinoamérica, EE. UU.): ver el apartado 4.8 y contar con abogados locales

**Contenido de la notificación a la AEPD (art. 33.3 RGPD):** naturaleza de la brecha, categorías y número aproximado de afectados y de registros; contacto del delegado de protección de datos; consecuencias probables; medidas adoptadas o propuestas. Puede facilitarse **por fases** (art. 33.4).

#### Después de las 72 horas: comunicación a los afectados
- [ ] Alto riesgo → comunicación sin dilación indebida (art. 34 RGPD), con la plantilla 5
- [ ] Excepciones (art. 34.3): cifrado o medida equivalente; medidas posteriores; esfuerzo desproporcionado → comunicación pública
- [ ] Lecciones aprendidas y actualización de las medidas

### 10.3 Calendario de cumplimiento normativo

| Obligación | Periodicidad | Norma | Responsable |
|---|---|---|---|
| Revisar las políticas de privacidad y los textos legales (LSSI) | Anual | Arts. 13 y 14 RGPD; art. 11 LOPDGDD; art. 10 LSSI | Privacidad / Jurídico |
| Actualizar el registro de actividades de tratamiento | Anual o cuando haya cambios | Art. 30 RGPD; art. 31 LOPDGDD | Jurídico / delegado de protección de datos |
| Revisar los contratos de encargado y las cláusulas tipo | Anual | Art. 28 RGPD | Jurídico / Compras |
| Auditar las cookies y el consentimiento | Anual | Art. 22.2 LSSI; guía de la AEPD | Producto / Jurídico |
| Revisar las evaluaciones de impacto | Anual | Art. 35 RGPD | Delegado de protección de datos |
| Medidas de seguridad (ENS, si se aplica) | Anual (auditoría del ENS cada dos años) | Art. 32 RGPD; RD 311/2022 | Seguridad de la información |
| Lista de subencargados | Trimestral | Art. 28 RGPD | Jurídico / Sistemas |
| Formación en protección de datos | Anual | RGPD | Jurídico / RR. HH. |
| Canal de denuncias: revisión e informe al órgano de administración | Anual | Ley 2/2023 | Responsable del sistema |
| Modelo de cumplimiento penal: mapa de riesgos y revisión | Anual, y tras cambios relevantes o incumplimientos | Art. 31 bis.5 CP | Órgano de cumplimiento |
| Prevención del blanqueo: manual, formación, examen de experto externo | Anual (examen de experto cada tres años) | Ley 10/2010 | Representante ante el SEPBLAC |
| Plan de igualdad y registro retributivo | Plan de cuatro años como máximo; registro actualizado | RD 901/2020; RD 902/2020 | RR. HH. / Jurídico |
| Cuentas anuales: formulación, aprobación y depósito | Formulación en los tres meses siguientes al cierre; aprobación en seis meses; depósito en el mes siguiente a la aprobación | Arts. 253, 164 y 279 LSC | Secretario del Consejo |
| Revisión de cargos y poderes | Anual | LSC; Registro Mercantil | Secretaría / Jurídico |
| Seguros (ciberriesgos, D&O, responsabilidad civil) | Anual | — | Jurídico / Finanzas |
| Revisión de plantillas | Anual | — | Jurídico |
| Seguimiento normativo (BOE, DOUE, AEPD) | Trimestral | — | Jurídico |
| Revisión del registro de riesgos | Trimestral | — | Jurídico |

**Plazos de conservación habituales (compruébalos según el sector):** libros y correspondencia mercantil, **seis años** (art. 30 CCom); tributarios, **cuatro años** (art. 66 LGT, más si se compensan créditos o bases negativas); laborales y de Seguridad Social, **cuatro años** (LISOS); prevención del blanqueo, **diez años**; historia clínica, al menos **cinco años** desde el alta (Ley 41/2002); videovigilancia, **un mes** (art. 22 LOPDGDD); prescripción contractual, **cinco años** (art. 1964 CC), como plazo habitual de bloqueo.

### 10.4 Plantilla de preguntas frecuentes internas

```
## Pregunta frecuente: [pregunta tal y como la formula el negocio]
**Respuesta corta**: [1–2 frases]
**Explicación**: [3–5 frases: norma, razón, aplicación]
**Escenarios**:
- [Escenario 1]: [aplica / no aplica / depende de X]
**Cuándo acudir a Jurídico**: [—]
**Referencia**: [norma, política, sección]
```

**Ejemplo: ¿necesitamos un acuerdo de confidencialidad antes de enseñar la hoja de ruta del producto a un posible cliente?**
**Respuesta corta:** sí. Sin acuerdo de confidencialidad puede perderse la protección como secreto empresarial, porque faltarían las "medidas razonables" que exige la Ley 1/2019.
**Escenarios:** primera reunión comercial → solo información pública y general hasta firmar el acuerdo; cliente actual → revisa la cláusula de confidencialidad del contrato marco; socio con acuerdo firmado → comprueba que el acuerdo cubre esta finalidad.
**Cuándo acudir a Jurídico:** la contraparte es un competidor (también hay riesgo de Derecho de la competencia); el acuerdo ha vencido; se va a compartir código fuente o la arquitectura; está previsto un desarrollo conjunto.

**Ejemplo: ¿cuándo es un proveedor encargado del tratamiento?**
**Respuesta corta:** cuando trata datos personales por nuestra cuenta y siguiendo nuestras instrucciones para prestarnos un servicio. Hace falta un contrato del art. 28 RGPD.
**Escenarios:** alojamiento en la nube con datos personales → encargado; plataforma de correo comercial → encargado; gestoría laboral externa → encargado; abogado o auditor externo → por lo general, **responsable independiente** en el marco de sus deberes profesionales; proveedor que recibe datos realmente anonimizados → no son datos personales (comprueba que la anonimización es sólida).
**Cuándo acudir a Jurídico:** dudas sobre el papel; categorías especiales; proveedor fuera del EEE; el proveedor quiere usar los datos para sus propios fines (por ejemplo, entrenar modelos de inteligencia artificial).

### 10.5 Guía de tono (en español)

| Destinatario | Tono | Notas |
|---|---|---|
| Abogado de la contraparte | Profesional, cordial y firme | *Estimado compañero / Estimada compañera* entre abogados; propón texto, no solo objeciones |
| Equipos internos de negocio | Claro y directo | Primero la conclusión; el riesgo en €; opciones |
| Autoridades (AEPD, CNMC, juzgados) | Formal y preciso | Cita el precepto; responde a lo que se pregunta; respeta los requisitos formales de la Ley 39/2015 o de la LEC; revisión por un abogado |
| Parte contraria | Mesurado, sin concesiones | Sin reconocimientos; reserva de derechos ("sin perjuicio de cuantas acciones pudieran corresponder"); revisión por un abogado |
| Consejo de Administración | Ejecutivo | Mensaje clave, decisión, cuantificación |
| Trabajadores (conservación, políticas) | Claro y sereno | Instrucciones concretas; contacto para dudas; respeto a la intimidad |

**Ejemplo dirigido al abogado de la contraparte:**
> "Estimado compañero: gracias por el borrador revisado. En relación con la cláusula 12, el límite de responsabilidad referido a las cantidades abonadas en los 90 días anteriores resultaría muy reducido en el primer año de contrato. Proponemos fijarlo en los honorarios de los 12 meses anteriores o, alternativamente, establecer un mínimo de [X] €. Asimismo, entendemos que la exclusión de responsabilidad por culpa grave no sería eficaz a la luz del art. 1102 CC y de la jurisprudencia, por lo que sugerimos suprimirla. Quedamos a tu disposición para comentarlo."

**Contraejemplo:** "La cláusula 12 es totalmente inaceptable."

**Ejemplo dirigido a una autoridad:**
> "En contestación a su requerimiento de fecha [—], en el expediente [—], y de conformidad con el artículo 30 del Reglamento (UE) 2016/679, se acompaña el registro de actividades de tratamiento correspondiente a los tratamientos indicados en su escrito."

### 10.6 Revisión posterior al asunto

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

### 10.7 Informe semanal del equipo jurídico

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

## Apartado 11: Diagramas de decisión

### 11.1 Contrato

```
Contrato recibido
  → ¿Es un acuerdo de confidencialidad? → SÍ: apartado 3
  → ¿Sector público (LCSP)? → SÍ: revisa los pliegos; poco margen de negociación
  → ¿Consumidor? → SÍ: lista del TRLGDCU (apartado 2.2.10)
  → ¿Hay guía de negociación propia? → NO: apartado 10.1
  → Comprueba la contraparte y los poderes del firmante
  → Lee el contrato ENTERO
  → Lista de cláusulas (apartado 2.2) + normas imperativas españolas
  → Clasifica cada cláusula: VERDE / AMARILLO / ROJO
  → ¿Algún ROJO? → informa a un abogado sénior antes de entregar
  → Informe (apartado 2.6) → verificación (apartado 8.3) → entrega
```

### 11.2 Solicitud de cumplimiento normativo

```
Solicitud
  → Ejercicio de derechos → apartado 4.5 (un mes; bloqueo; AEPD)
  → Contrato de encargado → apartado 4.3
  → Brecha → apartado 10.2 (plazo de 72 horas)
  → Requerimiento de una autoridad → escalar + plantilla 8 (borrador)
  → Comunicación al canal de denuncias → responsable del sistema (Ley 2/2023); proteger la confidencialidad
  → Duda sobre una política → preguntas frecuentes (apartado 10.4)
En el ejercicio de derechos:
  → identidad (proporcionada) → excepciones → plazo desde la recepción
  → ¿supuestos de escalado (apartado 6.4)? → SÍ: PARA y prepara solo un borrador
  → plantilla → variables, plazo y citas comprobados → envío
```

### 11.3 Riesgo

```
Riesgo detectado
  → Gravedad 1–5 → Probabilidad 1–5 → Puntuación = G × P
  → ¿Gravedad 5 o exposición penal? → mínimo NARANJA
  → 1–4 VERDE | 5–9 AMARILLO | 10–15 NARANJA | 16–25 ROJO
  → Registro de riesgos (apartado 5.6) → NARANJA/ROJO: informe (apartado 5.5)
  → Fecha de la próxima revisión y hechos que obligan a reevaluar
```

---

## Apartado 12: Tecnología jurídica

### 12.1 Gestión del ciclo de vida de los contratos

| Proceso | Integración con la herramienta de gestión de contratos |
|---|---|
| Revisión de contratos | Obtener el borrador; subir las propuestas de redacción; actualizar el estado; adjuntar la comprobación de poderes |
| Acuerdos de confidencialidad | Registrar la clasificación y el cauce |
| Riesgos | Vincular el informe al contrato; marca de riesgo |
| Reuniones | Estado y puntos abiertos de las revisiones de contratos |
| Acciones | Crear tareas |
| Revisión posterior al asunto | Guardar precedentes y lecciones |

### 12.2 Gestión de asuntos

| Proceso | Integración |
|---|---|
| Riesgos | Crear o actualizar el asunto; adjuntar el informe |
| Conservación de documentos | Vincular el aviso; seguir los acuses de recibo |
| Requerimiento de una autoridad | Asunto propio; correspondencia; plazos |
| Brecha | Asunto de incidente; valoración y notificaciones (registro del art. 33.5 RGPD) |
| Cierre | Resultado y lecciones |

### 12.3 Nombres de archivo

| Documento | Convención | Ubicación |
|---|---|---|
| Revisión de contrato | `[AAAA-MM-DD] [Contraparte] [Tipo] Revision.pdf` | `/Legal/Contratos/Revisiones/` |
| Acuerdo de confidencialidad | `[AAAA-MM-DD] [Contraparte] Confidencialidad [V/A/R].pdf` | `/Legal/Confidencialidad/Clasificacion/` |
| Riesgo | `[AAAA-MM-DD] [Asunto] Evaluacion Riesgo.pdf` | `/Legal/Riesgos/` |
| Nota de reunión | `[AAAA-MM-DD] [Reunion] Nota.pdf` | `/Legal/Reuniones/Notas/` |
| Acciones | `[AAAA-MM-DD] [Reunion] Acciones.pdf` | `/Legal/Reuniones/Acciones/` |
| Conservación | `[AAAA-MM-DD] [Asunto] Aviso Conservacion [Destinatario].pdf` | `/Legal/Litigios/Conservacion/` |
| Registro de derechos | `[AAAA] Registro Derechos.xlsx` | `/Legal/Privacidad/Derechos/` |
| Brechas | `[AAAA-MM-DD] [Incidente] Notificacion [AEPD/Interesados].pdf` | `/Legal/Privacidad/Brechas/` |

---

## Referencia rápida

### Contratos
```
¿Cláusula dentro del estándar? → VERDE | negociable → AMARILLO (propuesta de redacción + repliegue) | fuera → ROJO
ROJO automático: sin límite de responsabilidad en un contrato relevante; exclusión del dolo o la culpa grave
  que la contraparte mantiene; sin contrato del art. 28 con datos personales; cesión de propiedad intelectual
  preexistente o de obras futuras; pago a más de 60 días entre empresas; pacto de no captación entre
  competidores; faltan las cláusulas de DORA o de la LCSP
Conceptos de EE. UU. que hay que trasladar o suprimir: consequential damages, work for hire, punitive damages,
  jury waiver, class action waiver, attorneys' fees, discovery, privilege
```

### Acuerdos de confidencialidad
```
Falta la exclusión de desarrollo independiente o de exigencia legal → ROJO
No captación / no competencia / exclusividad → ROJO
Duración perpetua sin justificación por secreto empresarial → ROJO
Cesión o licencia de propiedad intelectual encubierta → ROJO
Cláusula penal desproporcionada o acumulativa → ROJO; penalización moderada → AMARILLO
Falta una exclusión → como mínimo AMARILLO
Todo estándar → VERDE
```

### Plazos de protección de datos
```
Ejercicio de derechos: un mes desde la recepción (+2 meses, avisando dentro del primer mes)
Acceso repetido en menos de 6 meses: puede considerarse repetitivo (art. 13.3 LOPDGDD)
Brecha a la AEPD: 72 horas naturales desde el conocimiento
Brecha a los afectados: sin dilación indebida si hay alto riesgo
Nombramiento del delegado de protección de datos ante la AEPD: 10 días
Videovigilancia: supresión en un mes
Canal de denuncias: acuse en 7 días; respuesta en 3 meses (+3)
```

### Riesgos
```
1–4 VERDE | 5–9 AMARILLO | 10–15 NARANJA | 16–25 ROJO
Gravedad 5 o exposición penal → como mínimo NARANJA
```

### Despacho externo
```
OBLIGATORIO: litigios, investigación penal, inspección de la CNMC, procedimientos sancionadores, asuntos del Consejo
RECOMENDADO: cuestiones nuevas, varios ordenamientos, materias especializadas, operaciones societarias
A VALORAR: conflictos complejos, laboral, incidentes de datos, propiedad intelectual, seguros
```

---

## Errores frecuentes

| Error | Solución |
|---|---|
| Aplicar conceptos de EE. UU. a contratos españoles | Trasladarlos al concepto español (lucro cesante, cesión conforme a la LPI, secreto profesional) o suprimirlos |
| Tratar "30 días" y "un mes" como lo mismo | RGPD: un mes, de fecha a fecha |
| Suprimir los datos de inmediato tras una solicitud de supresión | Aplicar el bloqueo (art. 32 LOPDGDD) durante el plazo de prescripción |
| Aceptar una exclusión de responsabilidad por culpa grave o dolo | Nula conforme al art. 1102 CC y la jurisprudencia; suprimirla |
| Confiar en una "cesión de propiedad intelectual" sin modalidades, plazo ni ámbito territorial | Art. 43 LPI: por defecto, cinco años y el país en que se realice; enumerar las modalidades |
| Dar por hecho que el trabajo de los colaboradores externos pertenece a la empresa | Sin cesión por escrito, no hay transmisión de derechos |
| Confiar en la resolución automática por concurso | Art. 156 TRLC: se tiene por no puesta |
| Presentar una demanda sin intentar el MASC | LO 1/2025: requisito de procedibilidad |
| Dar por hecho que los correos de los abogados internos están protegidos en investigaciones de competencia | *Akzo Nobel*: no lo están; contar con un despacho externo |
| Aceptar plazos de pago entre empresas de más de 60 días | Ley 3/2004: nulos |
| No comprobar los poderes del firmante | Pedir la escritura de poder o consultar el Registro Mercantil |
| Tratar toda cláusula penal como ROJO | Es lícita en España; valorar su proporcionalidad y su función |
| Citar una norma sin comprobar la versión consolidada | "Última actualización" del BOE |

---

## Anexo A: Glosario (español ↔ inglés)

| Español | Inglés | Nota |
|---|---|---|
| Responsable / Encargado del tratamiento | Controller / Processor | Arts. 4.7 y 4.8 RGPD |
| Delegado de Protección de Datos (DPD) | Data Protection Officer | Art. 37 RGPD; art. 34 LOPDGDD |
| Bloqueo de datos | Data blocking (restricted retention) | Art. 32 LOPDGDD; sin equivalente directo en el resto de la UE |
| EIPD | DPIA | Art. 35 RGPD |
| Brecha de seguridad | Personal data breach | Art. 4.12 RGPD |
| Secreto empresarial | Trade secret | Ley 1/2019 |
| Cláusula penal | Penalty / liquidated damages clause | Arts. 1152 a 1155 CC |
| Daño emergente / Lucro cesante | Actual loss / Lost profit | Art. 1106 CC |
| Dolo / Culpa grave | Wilful misconduct / Gross negligence | Art. 1102 CC |
| Cesión de derechos de explotación | Assignment of copyright exploitation rights | Arts. 43 a 57 LPI |
| Derechos morales | Moral rights | Art. 14 LPI; irrenunciables |
| Condiciones generales de la contratación | Standard terms | Ley 7/1998 |
| Resolución por incumplimiento | Termination for breach | Art. 1124 CC |
| Desistimiento | Termination for convenience / withdrawal | — |
| Indemnización por clientela | Goodwill indemnity (agency) | Art. 28 Ley 12/1992 |
| Concurso de acreedores | Insolvency proceedings | TRLC |
| Sumisión expresa | Choice of court | Art. 55 LEC; art. 25 Reglamento Bruselas I bis |
| MASC | Appropriate means of dispute resolution | LO 1/2025 |
| Costas | Legal costs | Art. 394 LEC |
| Medidas cautelares | Interim measures / injunctions | Arts. 721 y ss. LEC |
| Requerimiento judicial / administrativo | Court / administrative order or request | No es una *subpoena* |
| Secreto profesional | Professional secrecy | Parecido al *privilege*, con diferencias (apartado 6.3) |
| Escritura pública / Poder notarial | Public deed / Notarised power of attorney | — |
| Burofax | Registered communication with certified content | Forma habitual de comunicar con prueba |
| Sistema interno de información | Whistleblowing channel | Ley 2/2023 |
| Modelo de organización y gestión | Criminal compliance programme | Art. 31 bis CP |
| Prescripción / Caducidad | Limitation period / Time bar | La prescripción se interrumpe (art. 1973 CC); la caducidad, no |

## Anexo B: Autoridades

| Materia | Autoridad | Web |
|---|---|---|
| Protección de datos (España) | Agencia Española de Protección de Datos (AEPD) | [aepd.es](https://aepd.es) |
| Protección de datos (Cataluña) | Autoritat Catalana de Protecció de Dades (APDCAT) | [apdcat.gencat.cat](https://apdcat.gencat.cat) |
| Protección de datos (País Vasco) | Autoridad Vasca de Protección de Datos (AVPD) | [avpd.eus](https://avpd.eus) |
| Protección de datos (Andalucía) | Consejo de Transparencia y Protección de Datos de Andalucía | [ctpdandalucia.es](https://ctpdandalucia.es) |
| Protección de datos (UE) | Comité Europeo de Protección de Datos (CEPD) | [edpb.europa.eu](https://edpb.europa.eu) |
| Competencia y servicios digitales | Comisión Nacional de los Mercados y la Competencia (CNMC) | [cnmc.es](https://cnmc.es) |
| Inteligencia artificial | Agencia Española de Supervisión de la Inteligencia Artificial (AESIA) | [aesia.digital.gob.es](https://aesia.digital.gob.es) |
| Protección del informante | Autoridad Independiente de Protección del Informante (A.A.I.) | [verificar web] |
| Mercado de valores | Comisión Nacional del Mercado de Valores (CNMV) | [cnmv.es](https://cnmv.es) |
| Banca | Banco de España | [bde.es](https://bde.es) |
| Seguros | Dirección General de Seguros y Fondos de Pensiones (DGSFP) | [dgsfp.mineco.gob.es](https://dgsfp.mineco.gob.es) |
| Prevención del blanqueo | SEPBLAC | [sepblac.es](https://sepblac.es) |
| Ciberseguridad (sector privado) | INCIBE-CERT | [incibe.es](https://incibe.es) |
| Ciberseguridad (sector público) | CCN-CERT | [ccn-cert.cni.es](https://ccn-cert.cni.es) |
| Consumo | Ministerio competente en materia de consumo y autoridades autonómicas de consumo | [consumo.gob.es](https://consumo.gob.es) |
| Diario oficial | Boletín Oficial del Estado | [boe.es](https://boe.es) |
| Jurisprudencia | CENDOJ (Consejo General del Poder Judicial) | [poderjudicial.es](https://poderjudicial.es) |

---

## Metadatos

**Versión:** 2.0-es
**Basada en:** legal-super-skill v1.0 de get-zeked (MIT), reescrita para el Derecho español y de la UE.
**Principales cambios respecto a la v1.0:** Derecho español como marco por defecto; sustitución de conceptos estadounidenses (*consequential damages*, *work for hire*, *privilege*, *litigation hold*, *subpoena*, renuncias al jurado y a las acciones colectivas, *attorneys' fees*); incorporación de la LOPDGDD y la práctica de la AEPD (bloqueo, lista de delegados de protección de datos obligatorios, menores a partir de 14 años, acceso repetido, videovigilancia, LSSI, Lista Robinson, derechos digitales en el trabajo); secretos empresariales de la Ley 1/2019; cláusula penal; reglas de cesión de la LPI; Ley 3/2004; art. 156 TRLC; Ley 12/1992; MASC (LO 1/2025); Ley 2/2023; art. 31 bis CP; DORA, Reglamento de Datos, Reglamento de Inteligencia Artificial, NIS; plantillas en español; regla correctora de riesgos; plazo del RGPD corregido a "un mes" (+2), no "30 días (+60)"; referencias a herramientas de proveedores concretos sustituidas por fuentes oficiales españolas y de la UE.
**Licencia:** MIT
**Traducción:** documento de consulta. En caso de diferencia, prevalece [`SKILL.md`](../SKILL.md).
