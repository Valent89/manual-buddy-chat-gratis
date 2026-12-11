# Manual Buddy: instalación y chat gratis

**Guía profesional para usar Buddy en Android: instalación, configuración, chat gratis con modelos locales y en la nube, conexión con la computadora y solución de problemas.**

> **Buddy 2.7.1** (F-Droid, 10 de diciembre de 2026) · Manual v1.0 · 11 de diciembre de 2026

[English version below](#buddy-manual-installation-and-free-chat)

---

## Qué hay en este repositorio

| Archivo | Descripción |
|---|---|
| `manual-buddy-chat-gratis-es.pdf` | Manual completo en español (29 páginas, con 4 diagramas) |
| `manual-buddy-chat-gratis-en.pdf` | Manual completo en inglés (28 páginas, con 4 diagramas) |
| `manual-buddy-es.md` | Fuente editable del manual en español |
| `manual-buddy-en.md` | Fuente editable del manual en inglés |
| `diagrams/es/` | Los 4 diagramas del manual en español |
| `diagrams/en/` | Los 4 diagramas del manual en inglés |
| `build_pdfs.py` | Script para regenerar los PDF desde los archivos Markdown |

## Contenido del manual

1. Qué es Buddy
2. Requisitos
3. Instalación (F-Droid y APK directo; Google Play no lo tiene para producción)
4. Primera configuración
5. Chat gratis: todas las rutas (OpenCode gratis, Antigravity, Ollama, LM Studio, OpenRouter, modelo en el teléfono)
6. Cómo usar los agentes y la burbuja flotante
7. Conectar Buddy con una computadora (Tailscale)
8. Solución de problemas
9. Seguridad y privacidad
10. Preguntas frecuentes
11. Fuentes e historial de versiones

## Regenerar los PDF

```bash
python3 -m venv .venv
.venv/bin/pip install weasyprint markdown
.venv/bin/python build_pdfs.py
```

## Licencia

Este manual es libre para compartir y adaptar, mencionando la fuente. Licencia: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Ver el archivo `LICENSE`.

Buddy es un proyecto independiente de [ghorbelhamdi/buddy-android](https://github.com/ghorbelhamdi/buddy-android), bajo Apache License 2.0. Este manual no está afiliado a Buddy ni a Anthropic, OpenAI, Google, xAI o GitHub.

---

# Buddy Manual: Installation and Free Chat

**A professional guide to using Buddy on Android: installation, setup, free chat with local and cloud models, connecting to your computer, and troubleshooting.**

> **Buddy 2.7.1** (F-Droid, December 10, 2026) · Manual v1.0 · December 11, 2026

## What's in this repository

| File | Description |
|---|---|
| `manual-buddy-chat-gratis-es.pdf` | Complete manual in Spanish (29 pages, with 4 diagrams) |
| `manual-buddy-chat-gratis-en.pdf` | Complete manual in English (28 pages, with 4 diagrams) |
| `manual-buddy-es.md` | Editable Spanish source of the manual |
| `manual-buddy-en.md` | Editable English source of the manual |
| `diagrams/es/` | The 4 diagrams of the Spanish manual |
| `diagrams/en/` | The 4 diagrams of the English manual |
| `build_pdfs.py` | Script to rebuild the PDFs from the Markdown files |

## Manual contents

1. What Buddy is
2. Requirements
3. Installation (F-Droid and direct APK; Google Play does not carry it for production)
4. First setup
5. Free chat: every route (OpenCode free, Antigravity, Ollama, LM Studio, OpenRouter, on-phone model)
6. Using the agents and the floating bubble
7. Connecting Buddy to a computer (Tailscale)
8. Troubleshooting
9. Security and privacy
10. FAQ
11. Sources and version history

## Rebuild the PDFs

```bash
python3 -m venv .venv
.venv/bin/pip install weasyprint markdown
.venv/bin/python build_pdfs.py
```

## License

This manual is free to share and adapt, with attribution. License: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See the `LICENSE` file.

Buddy is an independent project by [ghorbelhamdi/buddy-android](https://github.com/ghorbelhamdi/buddy-android), under Apache License 2.0. This manual is not affiliated with Buddy, Anthropic, OpenAI, Google, xAI, or GitHub.

---

*Preparado por Valente Isidro con ayuda de Muse, para la comunidad. / Prepared by Valente Isidro with the help of Muse, for the community.*
