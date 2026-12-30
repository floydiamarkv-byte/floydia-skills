---
name: f-opti-notebooklm
description: "Cura y enriquece cuadernos de Google NotebookLM con fuentes y transcripciones. USAR para auditar salud de cuadernos. NO USAR para busqueda web abierta (f-investiga) ni sincronizacion local (f-master-update)."
version: 1.1.0
---

# Skill: Curador Soberano de NotebookLM (`f-opti-notebooklm` v1.1.0)

> **Propósito**: Mantener la base de verdad de Google NotebookLM íntegra y actualizada mediante un flujo menu-first (SSOT dinámico: `python3 SCRIPTS/notebooklm_curator.py --list`).

---

## 1. Menú Interactivo Menu-First

Al invocar `/f-opti-notebooklm`, `/opti-notebooklm` o pedir curar NotebookLM, emitir:

```markdown
╔══════════════════════════════════════════════════════════════╗
║     F-OPTI-NOTEBOOKLM — CURADOR DE BASE DE VERDAD GOOGLE     ║
╚══════════════════════════════════════════════════════════════╝

Paso 1 — Cuaderno(s):
- [0] Todos (listado dinámico vía notebooklm_curator.py --list)
- [ID/Nombre] Cuaderno específico del mapa SSOT

Paso 2 — Variante:
1. Búsqueda y adición de nuevas fuentes
2. Enriquecimiento desde conversaciones (transcripts y journals)
3. Informes y síntesis SSOT para Memory Bank (wikilinks)
4. Auditoría de integridad y salud (notebooklm_curator.py --health)
5. Pipeline completo (1 → 2 → 3 → 4)
```

---

## 2. Regla de Idempotencia MCP (Obligatoria)

- Ejecutar máximo **1 operación de escritura por turno/lote** (`batch_create_sources` / `refresh_source_content`).
- Ante *timeouts*, invocar `list_sources` antes de reintentar para evitar duplicados.

---

## 3. Enrutamiento y Salud con `notebooklm_curator.py`

```bash
python3 SCRIPTS/notebooklm_curator.py --list
python3 SCRIPTS/notebooklm_curator.py --health
python3 SCRIPTS/notebooklm_curator.py "consulta semántica"
python3 SCRIPTS/notebooklm_curator.py --cross-query "consulta multidominio"
```

---

## 4. Cosecha Multi-Agente de Conversaciones (v2)

```bash
python3 SCRIPTS/nlm_conversation_harvest.py --scan
python3 SCRIPTS/nlm_conversation_harvest.py --build
python3 SCRIPTS/nlm_push_conversations.py --dom all --changed-only
python3 SCRIPTS/nlm_seed_notebooks.py --seed all
python3 SCRIPTS/nlm_index_regen.py --write
```

- Cubre `antigravity`, `antigravity-cli`, `antigravity-ide`, OpenCode (`opencode.db`), Hermes (`state.db`) y journals.
- Usar `--changed-only` para evitar re-subidas innecesarias.

---

## 5. Compatibilidad Multi-Agente y Referencias

| Agente | Soporte | Notas |
|---|:---:|---|
| **Antigravity IDE** | ✅ Completo | Menú interactivo, MCP y browser |
| **OpenCode / Hermes CLI** | ✅ Parcial | Menú texto + `notebooklm_curator.py` + MCP |

- Detalle de migración segura y pitfalls medidos: `references/migracion-y-pitfalls-nlm.md`.
