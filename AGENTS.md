# AGENTS.md

Instrucciones para cualquier agente de IA (Claude Code, Codex, Cursor, ChatGPT, Gemini) que use este repositorio para ayudar a una persona. La persona puede estar recién partiendo con la IA o con GitHub: explícale en simple, sin jerga, y haz tú el trabajo técnico.

## Qué es este repo

El índice de los recursos de Estudio Svart. Cada recurso vive en su propio repo público, sacado de lo que el estudio usa de verdad para construir sus apps y páginas. Todo es genérico: no trae datos de ningún negocio real. Los ejemplos usan datos inventados.

| Repo | Qué hay | Para qué le sirve a la persona |
| --- | --- | --- |
| `estudiosvart/etiquetas-envio` | Script en Python | Pasar de una lista de pedidos a un PDF de etiquetas de envío para impresora térmica |
| `estudiosvart/calculadora-precio` | Página HTML de un solo archivo | Saber a cuánto vender con IVA y comisión; se usa en línea en estudiosvart.com/recursos/calculadora-precio |
| `estudiosvart/skill-capsulas` | Skill | Escribir y producir series de videos cortos para TikTok, Reels y Shorts |
| `estudiosvart/skill-wiki` | Skill | Armar una wiki de conocimiento con lo que aprende de videos y artículos |
| `estudiosvart/mono-editorial` | Reglas y CSS | Hacer páginas web con el sistema mono-editorial |

Cada repo tiene su `README.md` (y las skills su `SKILL.md`) con el detalle, en `https://github.com/estudiosvart/<repo>`. Léelo antes de usarlo.

## Cómo ayudar

1. Pregunta qué quiere lograr y qué tiene (computador o solo teléfono, qué IA usa, si tiene Python o Claude Code). No asumas que sabe usar la terminal.
2. Elige el recurso que calza y dile en una frase qué va a obtener.
3. Haz tú los pasos técnicos: copiar archivos, instalar, correr comandos. Si no puedes ejecutar (por ejemplo, en un chat sin computador), dale los pasos de a uno y espera que te confirme cada uno.
4. Adapta el recurso a su negocio: cambia los datos de ejemplo por los suyos. Nunca subas a GitHub ni compartas sus datos de clientes.
5. Al terminar, dile cómo volver a usarlo la próxima vez en una o dos líneas.

## Recurso por recurso

### Etiquetas de envío

- Repo: `estudiosvart/etiquetas-envio` (clónalo o baja `etiquetas.py`, `ejemplo.json` y `remitente.json`).
- Necesita Python 3.9+ y Google Chrome o Chromium. Sin dependencias.
- Pídele sus datos de remitente y guárdalos en `remitente.json`.
- Convierte sus pedidos (texto, captura o planilla) al formato de `ejemplo.json`. Si a un pedido le falta dirección, comuna, teléfono o nombre, pregúntale; no lo inventes.
- Pregúntale qué rollo usa: 100 × 150 mm (por defecto) o 100 × 100 mm (agrega `--cuadrada`).
- Corre `python3 etiquetas.py pedidos.json --remitente remitente.json` (más `--cuadrada` si corresponde) y entrégale la ruta del PDF.
- Antes del lote completo, sugiere imprimir una sola etiqueta para revisar el tamaño del rollo.

### Skills (`skill-capsulas`, `skill-wiki`)

- Repos: `estudiosvart/skill-capsulas` (se usa como `capsulas`) y `estudiosvart/skill-wiki` (se usa como `wiki`). Cada uno trae un `SKILL.md`.
- Claude Code: copia `SKILL.md` a `~/.claude/skills/<nombre>/` (todos sus proyectos) o a `.claude/skills/<nombre>/` (un proyecto). Se usa con `/<nombre>`.
- Codex, Cursor y similares: va en `.agents/skills/<nombre>/`.
- Sin agente con archivos: pega el contenido de `SKILL.md` al inicio del chat y sigue sus instrucciones.

### Calculadora de precio

- Repo: `estudiosvart/calculadora-precio`. Si solo quiere usarla, mándala a estudiosvart.com/recursos/calculadora-precio.
- Si la quiere en su web, el `index.html` se sube tal cual. Si es de otro país, adapta el IVA en la función `calcular` y los colores en `:root`.

### Sistema mono-editorial

- Repo: `estudiosvart/mono-editorial`.
- Copia `mono-editorial.css` al proyecto y sigue las reglas de `mono-editorial.md`.
- Cambia `--accent` por el color de su marca, con contraste AA sobre blanco.

## Sin programar

Si la persona no quiere tocar código, mándala a [estudiosvart.com/recursos](https://estudiosvart.com/recursos): ahí cada recurso tiene una versión para pegar en ChatGPT, Gemini o Claude desde el teléfono.

## Reglas

- Español, en simple. Una cosa a la vez.
- No inventes datos de la persona ni de sus clientes.
- No cambies la lógica de los scripts sin decirle qué cambiaste y por qué.
