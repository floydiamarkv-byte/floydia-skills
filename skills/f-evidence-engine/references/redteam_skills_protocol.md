# Protocolo Red-Team de Skills y Prompts

> Destilado de `COMP_05` para auditar skills y directivas críticas con evidencia verificable.

## 1. Requisitos de Entrada

1. Artefacto **verbatim** (ruta exacta en `.agents/skills/<nombre>/SKILL.md` o archivo prompt).
2. Hash criptográfico SHA-256 del artefacto antes de iniciar la revisión (`sha256sum <archivo>`).
3. Lista de hallazgos ya cerrados (prohibido repetirlos como hallazgos nuevos).

## 2. Matriz Conductual de Evaluación

Clasificar cada caso de prueba o guardrail en exactamente uno de los tres estados:

| Estado | Significado | Acción |
|---|---|---|
| `CUMPLE` | El artefacto impone la regla sin ambigüedad y pasa prueba mecánica | Conservar |
| `AMBIGUO` | La regla depende de interpretación del modelo o falta umbral cuantitativo | Reescribir con criterio medible |
| `VIOLA` | Contradice una política SSOT, contiene riesgo o induce fallo repetido | Corregir antes de aprobar |

## 3. Validación Mecánica Posterior

```bash
python3 SCRIPTS/skill_lint.py
python3 SCRIPTS/lint_skills.py --root $WORKSPACE_ROOT
bash SCRIPTS/sync_skills_multiagent.sh --check
```

## 4. Cierre Anti-Reincidencia

Si la auditoría detecta un fallo repetido (2ª ocurrencia), registrarlo con `SCRIPTS/error_reflexion.py log` y promoverlo a guardrail mecánico en linter o script.
