---
name: web-quality-audit
description: "Audita calidad web con evidencia de navegador y codigo: rendimiento, accesibilidad, SEO, buenas practicas y navegacion agentica, sin fiarse de una nota agregada. USAR al revisar una pagina o un sitio. NO USAR para SEO de mercado ni para WordPress on-page."
version: 2.0.0
license: MIT
metadata:
  author: web-quality-skills
  version: "2.0"
---

# Web quality audit

Review combining live browser evidence with source inspection. Covers Performance, Accessibility, SEO,
Best Practices, and Agentic Browsing without treating an aggregate score as proof of quality.

> **Lighthouse 13+**: Performance uses shared **Performance Insights**. Follow current insight names
> and evidence; do not require removed audit IDs.

## How it works

1. Establish the target: representative URLs, key states/journeys, public vs auth, mobile/desktop.
2. Collect a minimal live baseline (`references/MEASUREMENT.md`) before broad source inspection.
3. Use runtime failures to localize source inspection; separate measured findings from hypotheses.
4. Prioritize by user impact and confidence, then apply or recommend specific fixes.
5. Re-run equivalent automated checks and affected manual flows; report verified vs unverified.

## Tool routing

| Need | Preferred route | Fallback |
|------|-----------------|----------|
| Performance / CWV | Browser trace (`performance_start_trace` + `performance_analyze_insight`) | Lighthouse CLI / PSI lab |
| Real-user performance | CrUX values in DevTools trace summaries | PSI / CrUX Vis |
| A11y, SEO, Best Practices, Agentic | `lighthouse_audit` (snapshot mode if preserving auth state) | Lighthouse CLI |
| Rendered semantics & UI | `take_snapshot` and focused `evaluate_script` | Manual inspection |
| <CT_QA> QA visual (solo JSON) | Playwright <CT_QA> + `#vetado` (`references/qa_visual_json.md`) | Captura real en `agy` |
| Source smoke test | `scripts/analyze.sh <path>` | Direct source inspection |

## Audit categories

### Performance

- **CWV**: **LCP < 2.5s**, **INP < 200ms**, **CLS < 0.1** (explicit media dimensions).
- **Resources**: WebP/AVIF + `srcset`; trim unused JS/CSS; avoid `@import`; `font-display: swap`.
- **Loading**: `preconnect` key origins; preload LCP asset (no `loading="lazy"` above fold); cache TTL.

### Accessibility

- **Perceivable**: meaningful `alt` (or `alt=""`), contrast 4.5:1 normal / 3:1 large, no color-only cues.
- **Operable**: full keyboard access, visible focus, skip links, no traps, controllable motion.
- **Understandable**: `<html lang>`, consistent navigation, clear form labels and error messages.
- **Robust**: valid HTML (no duplicate IDs), native semantics first, accurate ARIA name/role/value.

### SEO

- **Crawlability**: valid `robots.txt`, XML sitemap, canonical URLs, no accidental `noindex`.
- **On-Page**: unique titles and meta descriptions, logical heading hierarchy, descriptive link text.
- **Technical**: mobile-friendly (tap targets >= 48px), HTTPS, field CWV evidence, valid JSON-LD.

### Best practices

- **Security**: HTTPS everywhere, no mixed content, HSTS, CSP, updated libs, no public source maps.
- **Standards**: `<!DOCTYPE html>`, `<meta charset="UTF-8">`, no deprecated APIs, clean console/CORS.
- **UX**: no intrusive mobile interstitials, clear permission prompts, honest buttons.

### Agentic browsing

- Expose semantic controls in the accessibility tree (labels, names, roles, states).
- Validate WebMCP schemas if present (do not add solely to inflate score).
- `llms.txt` is optional and separate from SEO ranking claims.

## Severity levels

| Level | Description | Action |
|-------|-------------|--------|
| **Critical** | Security vulnerabilities, complete failures | Fix immediately |
| **High** | Core Web Vitals failures, major a11y barriers | Fix before launch |
| **Medium** | Performance opportunities, SEO improvements | Fix within sprint |
| **Low** | Minor optimizations, code quality | Fix when convenient |

## References (Progressive Disclosure)

- [<CT_QA> QA Visual JSON & Checklist #vetado](references/qa_visual_json.md)
- [Measurement Workflow](references/MEASUREMENT.md)
- [Audit Output Format](references/output-format.md)
- [Quick Checklists](references/quick-checklist.md)
