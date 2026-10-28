# cb-skills

Paquete de [Agent Skills](https://opencode.ai/v2/docs/skills/) para OpenCode V2 (y compatible con otros clientes que soportan `SKILL.md`, como VS Code/Copilot).

Licencia: [MIT](LICENSE).

## Estructura

```
cb-skills/
├── LICENSE
├── README.md
└── skills/                ← raíz del paquete (fuente local + base del catálogo HTTP)
    ├── index.json         ← catálogo HTTP
    ├── goal-loop/
    │   └── SKILL.md
    ├── improve-seo/
    │   ├── SKILL.md
    │   └── references/    ← guías de Google Search Central, Core Web Vitals,
    │                         structured data y herramientas de auditoría
    ├── improve-a11y/
    │   ├── SKILL.md
    │   └── references/    ← WCAG 2.2, fixes comunes y herramientas (Lighthouse,
    │                         axe-core) con checklist manual
    └── teach-me/
        ├── SKILL.md
        └── references/    ← jerarquía de fuentes fiables, estructura didáctica
                              de lecciones y reglas de guardado en Markdown
```

Cada skill es una carpeta con un `SKILL.md`. Las rutas dentro del skill son relativas a su carpeta. El ID de un skill lo determina la ruta (p. ej. `skills/goal-loop/SKILL.md` → ID `goal-loop`), no el frontmatter.

## Uso local (OpenCode)

Añade la raíz `skills/` como fuente en cualquier `opencode.json` / `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/path/to/cb-skills/skills"]
}
```

Los cambios de config se recargan en caliente; no hace falta reiniciar.

## Publicar como catálogo HTTP

Un catálogo es una URL base con `index.json` (en `skills/index.json`). Para cada entrada, OpenCode descarga los archivos de `<base-url>/<nombre>/<archivo>`. Al modificar archivos de un skill, incrementa su `version` para que se refresque la caché.

Para servirlo, por ejemplo:

```sh
cd skills && python3 -m http.server 8080
```

y consumir con `"skills": ["http://<host>:8080/"]`.

## Agregar un skill nuevo

1. Crea `skills/<nombre>/SKILL.md` con ID kebab-case (1–64 caracteres, igual que la carpeta).
2. Escribe frontmatter con `description` (sin ella, el skill no se anuncia al modelo).
3. Añade la entrada en `skills/index.json` con `version: "1"`.
4. A partir de la segunda modificación de un skill, incrementa su `version`.
