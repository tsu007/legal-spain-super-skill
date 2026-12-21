# Example: ransomware incident — what to notify, to whom, and by when

> **Fictional example.** The company, incident and dates below are invented to show the skill's output format. It is not legal advice.

## Prompt

> Esta mañana a las 7:40 el equipo de sistemas ha detectado un ransomware en nuestros servidores de RR. HH. Somos una empresa de logística de 300 empleados, sin actividad financiera. ¿Qué tenemos que notificar, a quién y en qué plazo?

## Output

**Bottom line:** treat this as a personal data breach until shown otherwise. The 72-hour clock to the AEPD runs from the moment you became **aware** that personal data were affected, which on these facts is today at 07:40. Deadline: **Thursday 17/12/2026 at 07:40**. Weekends and holidays count.

### 1. Incident report (§6.2)

```
## Informe de incidente — Ransomware servidores RR. HH.
**Fecha/hora del incidente**: por determinar (cifrado detectado el 14/12/2026)
**Fecha/hora de conocimiento**: 14/12/2026, 07:40
**Notificante**: Responsable de Sistemas
**Tipo**: Brecha de datos personales (disponibilidad; confidencialidad por determinar)
**Gravedad**: Alta
```

### 2. Notification map

| Recipient | Required? | Deadline | Status |
|---|---|---|---|
| **AEPD** (art. 33 RGPD), via its sede electrónica | **Yes, unless the risk is unlikely.** HR data (payroll, bank details, sick leave = health data) make risk likely | 72 h: 17/12/2026, 07:40. A first notice can be partial and completed later (art. 33.4) | Pending |
| **Employees** (art. 34 RGPD) | Likely yes if data were exfiltrated (bank details, health data) | Without undue delay, once exfiltration is confirmed | Pending forensic analysis |
| **INCIBE-CERT** | Only if the company is in scope of the NIS rules in force **[verificar]**. A logistics company may be in scope as a transport operator depending on size and activity | Per the rules in force | To assess today |
| **Cyber insurer** | Check the policy: notice periods are often 24–72 h and a condition of cover | Per policy | Today |
| **Police / Guardia Civil** (denuncia) | Recommended: needed by insurers and useful as evidence | No legal deadline | Recommended |
| **Employee representatives** | Consider informing the works council, depending on internal agreements | — | To decide |
| Banco de España / CNMV (DORA) | No: not a financial entity | — | N/A |

### 3. First 72 hours (§10.2)

**Hours 0–4**
- [x] Isolate affected servers; revoke compromised credentials
- [ ] Preserve evidence: do not wipe or rebuild before a forensic image is taken
- [ ] Response team: Legal, IT, DPO, HR, Communications, management
- [ ] Open the matter; start the record of breaches (art. 33.5 RGPD)
- [ ] **Do not contact or pay the attackers** without Legal and management, outside counsel and the insurer

**Hours 4–24**
- [ ] Confirm what data were on the servers: payroll, bank details, IDs, sick leave records (health data, art. 9 RGPD), union membership for payroll deductions (special category)
- [ ] Look for signs of exfiltration (outbound traffic, leak site monitoring)
- [ ] Number of people affected (employees, former employees, family members on file)
- [ ] Use the AEPD's *Comunica-Brecha RGPD* tool to support the decision on notifying employees

**Hours 24–72**
- [ ] File the AEPD notification with what is known: nature, categories and approximate number, DPO contact, likely consequences, measures taken (art. 33.3)
- [ ] Document the reasoning for every "notify / not notify" decision

**After 72 h**
- [ ] If high risk, notify employees (Template 5, §6.3): what happened, data affected, consequences, measures, recommendations (watch bank movements, beware of phishing)
- [ ] Complete the AEPD notification as facts emerge
- [ ] Lessons learned: backups, network segmentation, MFA, retention of old HR data

### 4. Escalation triggers detected (§6.4)

- Possible criminal offence by third parties (police complaint)
- Likely media attention if data are leaked
- Special categories of data (health, union membership)

**Recommendation:** brief management now and engage outside counsel with incident response experience. Risk score: Severity 4 × Likelihood 4 = **16 (RED)**.
