---
name: f-opti-notebooklm
description: "Cura y enriquece cuadernos de Google NotebookLM con fuentes y transcripciones. Usar para auditar salud de cuadernos. NO usar para busqueda web abierta (f-investiga) ni sincronizacion local (f-master-update)."
version: 1.1.0
---

# Skill: Optimizador y Curador Soberano de NotebookLM (f-opti-notebooklm v1.1.0)

> **Propósito**: Mantener la base de verdad de Google NotebookLM en máxima integridad y profundidad técnica. Proporciona un flujo guiado menu-first para enriquecer cuadernos con nuevas fuentes externas, hallazgos de sesiones y transcripciones pasadas, generar resúmenes ejecutivos para el Memory Bank y auditar la cobertura de los cuadernos activos (SSOT: `python3 SCRIPTS/notebooklm_curator.py --list`; nunca fijar el número en el texto).

---

## 🎯 1. Menú Interactivo Menu-First

Al invocar `/f-opti-notebooklm`, `/opti-notebooklm` o solicitar curar/optimizar NotebookLM, el agente **DEBE responder presentando este menú interactivo en 2 pasos**:

```markdown
╔═══════════════════════════════════════════════════════════════════╗
║       🧠 F-OPTI-NOTEBOOKLM — CURADOR DE BASE DE VERDAD GOOGLE     ║
╚═══════════════════════════════════════════════════════════════════╝

### 📚 Paso 1: Selecciona el o los Cuadernos a Optimizar:
- `[0]` **Todos los Cuadernos** (Consulta dinámica de todos los cuadernos activos vía SSOT: `python3 SCRIPTS/notebooklm_curator.py --list`)
- `[ID/Nombre]` **Cuaderno Específico** (Consulta dinámica vía `python3 SCRIPTS/notebooklm_curator.py --list` o `00_MAPA_OFICIAL_NOTEBOOKLM_31_SSOT.md`)

---

### ⚙️ Paso 2: Selecciona la Variante de Optimización:
1️⃣ 🔍 **Búsqueda y Adición de Fuentes Nuevas**
   ↳ Rastrea documentación oficial reciente y especificaciones técnicas para generar bloques listos para añadir.

2️⃣ 💬 **Enriquecimiento desde Conversaciones Anteriores (Transcripts & Journals)**
   ↳ Analiza `brain/` y `memory-bank/journal/` extrayendo soluciones validadas para actualizar el cuaderno.

3️⃣ 📑 **Generación de Informes y Resúmenes SSOT para Memory Bank**
   ↳ Sintetiza el conocimiento del cuaderno en notas estructuradas con `[[wikilinks]]`.

4️⃣ 🛡️ **Auditoría de Integridad, Salud & Cobertura**
   ↳ Ejecuta `python3 SCRIPTS/notebooklm_curator.py --health` auditando IDs, URLs y densidad de keywords.

5️⃣ 🚀 **Pipeline Completo (Full Suite Auto-Opti)**
   ↳ Ejecuta las variantes 1, 2, 3 y 4 de forma secuencial.

---
💡 *¿Cómo responder?*
- Responde con el número de cuaderno y la variante deseada (ej. `6 2`, `0 4`, `11 1`).
```

---

## 🔬 2. Mapa SSOT y Enrutamiento con `notebooklm_curator.py`

```bash
# Listar todos los cuadernos indexados
python3 SCRIPTS/notebooklm_curator.py --list

# Reporte de salud SRE y conteo de fuentes
python3 SCRIPTS/notebooklm_curator.py --health

# Enrutamiento semántico automático para una consulta o tarea
python3 SCRIPTS/notebooklm_curator.py "optimizar scrolltrigger gsap con lenis"

# Análisis multidominio cruzado (Cross-Query)
python3 SCRIPTS/notebooklm_curator.py --cross-query "despliegue elementor con tailwind y playwright"
```

---

## 🛠️ 3. Protocolos de Enriquecimiento

1. **Variante 1 (Nuevas Fuentes)**: Consultar lagunas y formatear fuentes markdown con URL, resumen y snippets listos para importar.
2. **Variante 2 (Journals y Transcripts)**: Extraer soluciones de `memory-bank/journal/` y generar nota `Hallazgo_[DOMINIO]_[FECHA].md`.
3. **Variante 3 (Síntesis)**: Crear notas en `memory-bank/proyectos/` o `technical/` con YAML frontmatter y `[[wikilinks]]`.
4. **Variante 4 (Auditoría)**: Validar coherencia de enlaces e IDs con `notebooklm_curator.py --health --json`.

---

## 🧵 3.5 Cosecha Multi-Agente de Conversaciones (v2, obligatoria para "enriquecer con todo")

El script histórico `SCRIPTS/enrich_conversations_to_notebooklm.py` sólo lee UN store
(`~/.gemini/antigravity/brain`) y sólo el primer prompt del usuario: deja fuera los otros
tres cerebros, OpenCode, Hermes y los hallazgos del asistente. Para "enriquecer con todas
las iteraciones" usar la cadena nueva:

```bash
python3 SCRIPTS/nlm_conversation_harvest.py --scan    # inventario real por agente/dominio
python3 SCRIPTS/nlm_conversation_harvest.py --build   # dossiers en memory-bank/archive/conversaciones_sintesis/v2/
python3 SCRIPTS/nlm_push_conversations.py --dom all   # sube cada dossier a su cuaderno (idempotente)
python3 SCRIPTS/nlm_seed_notebooks.py --seed all      # packs internos + URLs verificadas
python3 SCRIPTS/nlm_index_regen.py --write            # regenera notebook_index.json desde el SSOT
```

- Stores cubiertos: `antigravity`, `antigravity-cli`, `antigravity-ide` (transcript.jsonl),
  OpenCode (`opencode.db`: session/message/part), Hermes (`state.db`: sessions/messages), journals.
- Clasificación por **puntaje** de keywords (no primer match) en 9 dominios; `GENERAL_Y_OTROS` es el cajón.
- Dossiers capados a ~240 KB para no reventar el límite por fuente.
- **Idempotencia del push**: el hash del dossier debe excluir las líneas de generación y de
  cobertura global; si no cambian, el lote se vuelve a subir entero en cada corrida (medido: 13
  dossiers re-subidos por una sola sesión nueva). `nlm_push_conversations.py --changed-only` usa
  `.session/nlm_push_state.json` para saltarse lo que no cambió.

### Migrar un cuaderno grande o bloqueado (cadena propia)

Cuando un cuaderno no admite `--file` ni borrados, se migra sin pérdida: exportar el texto
ingerido de cada fuente (es un backup verificable), reconstruir el cuaderno subiendo ese texto
con `--text`, y cerrar los huecos comparando origen/destino por URL y título.

```bash
python3 SCRIPTS/nlm_rehab_notebook.py --notebook <NOMBRE_SSOT> --dry-run   # medir antes
python3 SCRIPTS/nlm_rehab_notebook.py --notebook <NOMBRE_SSOT>              # exportar + renombrar + crear
python3 SCRIPTS/nlm_rebuild_from_dumps.py --dir <backup> --old <id_viejo> --title "<título>"
python3 SCRIPTS/nlm_fill_gaps.py --old <id_viejo> --new <id_nuevo> --dir <backup>
```

Orden obligatorio: exportar → reconstruir → rellenar huecos → **depurar duplicados por título** →
actualizar el SSOT (nuevo `id`, redirects de los ids viejos en `DEPRECATED_NOTEBOOK_REDIRECTS`) →
borrar los cuadernos antiguos. Antes de borrar, verificar que el nuevo responde con citas.

### Consultar sin saber el id del cuaderno

`SCRIPTS/nlm_consultar.py "pregunta"` enruta la pregunta al cuaderno con mejor puntuación del
curator, la lanza contra Google y devuelve la respuesta con el número de fuentes citadas
(`--top N` para varios cuadernos, `--notebook <NOMBRE>` para forzar uno).

### Pitfalls medidos (no repetirlos)

1. **`help.mikrotik.com` es una SPA de Confluence**: NotebookLM sólo captura el título
   (`RouterOS Manual`) y crea cáscaras vacías. Usar `manual.mikrotik.com`: cada página tiene
   `<ruta>.md`, más `/llms.txt` (índice) y `/llms-full.txt`. Descargar el `.md` y subirlo con
   `--file`, no con `--url`.
2. **Cuadernos grandes mutan a medias (regla medida, 2026-12)**: por encima de ~50-60 fuentes,
   `source add --file` y `source delete` fallan (`API error code 3 INVALID_ARGUMENT` / "Failed to delete"),
   mientras **`--text` y `--url` siguen funcionando**. Verificado: 66, 81, 96 y 125 fuentes rechazan
   `--file`; 13, 17 y 28 lo aceptan; el mismo fichero de 60 bytes entra en el cuaderno pequeño y no
   en el grande. No es tamaño ni capacidad (un cuaderno nuevo aceptó 8 × 300 KB de ficheros).
   Consecuencias prácticas: (a) para rellenar huecos usa `--text` con el contenido ya exportado
   (`nlm_fill_gaps.py`); (b) no cuentes con borrar fuentes en cuadernos grandes, así que no los
   satures de basura; (c) si necesitas mutaciones completas, migra con
   `nlm_rehab_notebook.py` (exporta contenido → renombra el viejo a `(archivo)` → crea uno nuevo →
   re-añade URLs vivas) y cierra con `nlm_fill_gaps.py`.
3. **`nlm source delete` es global**: `nlm source delete <id> --confirm` (no acepta notebook_id);
   pasar dos posicionales borra el que sea válido y devuelve error igualmente.
4. **Títulos SSOT ≠ títulos en Google**: verificar con `nlm notebook list --json` antes de mapear;
   `nlm_index_regen.py --write` corrige conteos, no renombra.
5. **`--url` bulk puede fallar en silencio**: comprobar con `nlm source list <id> --json` cuántas
   entraron de verdad (de 9 URLs de MikroTik entraron 2).
6. **Una fuente puede contar como "añadida" y estar vacía**: `source list` la muestra y el estado
   dice indexada, pero `nlm source content <id>` devuelve 0 caracteres (típico de un vídeo de
   YouTube no accesible). **El recuento no prueba contenido**: antes de reportar una migración como
   completa, medir longitud de contenido de las fuentes dudosas y borrar las cáscaras (o
   declararlas). En un cuaderno grande el borrado puede fallar → priorizar no subirlas.
7. **`--wait` puede duplicar fuentes bajo carga**: tras un lote grande, el número de fuentes puede
   superar al de dossiers subidos. Depurar por título (conservar el primer `id` de cada título) y
   verificar que no quedan duplicados antes de cerrar.

---

## 🔌 4. Consulta vía MCP `notebooklm-mcp` (Alternativa al Browser)

Si el browser no está disponible, usar el MCP `notebooklm-mcp` configurado en `techContext.md`:
```bash
# Consulta directa al cuaderno via MCP (sin browser)
# El MCP notebooklm-mcp está registrado en ~/.gemini/config/mcp_config.json
# Permite queries semánticas sin necesidad de autenticación visual
```

> [!TIP]
> En agentes sin browser (OpenCode, Hermes), priorizar `notebooklm_curator.py` para enrutamiento local y el MCP para consultas directas.

---

## 🔄 5. Compatibilidad Multi-Agente

| Agente | Soporte | Notas |
|---|:---:|---|
| **Antigravity IDE** | ✅ Completo | Menú interactivo, browser para NotebookLM, MCP |
| **OpenCode CLI** | ✅ Parcial | Menú en texto, `notebooklm_curator.py` local, sin browser |
| **Hermes CLI** | ✅ Parcial | Menú en texto, `notebooklm_curator.py` local, sin browser |
| **Modo Degradado** | — | Usar `notebooklm_curator.py --health` para diagnóstico offline |
