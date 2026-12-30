---
name: f-evidence-engine
description: "Certifica mecanicamente hitos bajo contrato E5 con hashes SHA256 y suites. USAR para validar afirmaciones de cierre. NO USAR para investigacion abierta (f-investiga) ni reportes generales (f-harness-360)."
version: 1.0.0
---

# Skill: Evidence & Certification Engine (`f-evidence-engine` v1.0)
## Verification Plane & Deterministic Evidence Gate

> **Propósito**: Mecanizar el principio rector **"Evidencia antes de Afirmar"**. Ningún agente declara un hito resuelto sin comprobante criptográfico o técnico verificable.

---

## 1. Tipos de Certificación Mecánica

```bash
# 1. Certificar existencia y hash SHA256 de un archivo
python3 SCRIPTS/evidence_engine.py --claim file --target "dist.tar.gz"

# 2. Certificar salida exitosa (exit code 0) de un comando o suite
python3 SCRIPTS/evidence_engine.py --claim command --target "npm test"

# 3. Certificar aserciones remotas de Playwright <CT_QA>
python3 SCRIPTS/evidence_engine.py --claim assertions --target "qa_summary.json"

# 4. Certificación por Enjambre Multiconsulta (SSOT: ENJAMBRE_5_MOTORES_SSOT.md)
python3 SCRIPTS/evidence_engine.py --claim consensus --target "hipotesis_o_resultado.txt"
```

---

## 2. El Contrato de Evidencia E5

Todo cierre `DONE` debe adjuntar el bloque de recibo emitido en `.session/evidence/`:

```json
{
  "timestamp": "2026-09-14T08:15:00",
  "claim_type": "command_exit_code",
  "target": "python3 SCRIPTS/skill_lint.py",
  "verified": true,
  "evidence": { "exit_code": 0, "stdout_snippet": "suite skills PASS" },
  "evidence_receipt": ".session/evidence/evidence_a1b2c3d4.json"
}
```

---

## 3. Red-Team de Skills & Cierre de Calidad

Para auditar skills/prompts antes de promoverlos:
1. Seguir el protocolo verbatim + SHA-256 + matriz `CUMPLE / AMBIGUO / VIOLA` en `references/redteam_skills_protocol.md`.
2. Ejecutar los linters y el chequeo de paridad (con guarda anti-autosymlink):
   ```bash
   python3 SCRIPTS/skill_lint.py
   python3 SCRIPTS/lint_skills.py --root $WORKSPACE_ROOT
   bash SCRIPTS/sync_skills_multiagent.sh --check
   ```
3. Ante fallos recurrentes, registrar causa raíz con `python3 SCRIPTS/error_reflexion.py log`.

---

## 4. Compatibilidad Multi-Agente

| Agente | Soporte | Notas |
|---|:---:|---|
| **Antigravity IDE** | ✅ Completo | Rol Revisor del arnés |
| **OpenCode CLI** | ✅ Completo | Certificación determinista vía CLI |
| **DeepSeek Harness** | ✅ Completo | Salida estricta con código de salida |
| **Hermes CLI** | ✅ Completo | Auditoría previa al journal |
