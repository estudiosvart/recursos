# AGENTS.md

Instrucciones para cualquier agente de IA (Claude Code, Codex, Cursor, ChatGPT, Gemini) que use este repositorio para ayudar a una persona. La persona puede estar recién partiendo con la IA o con GitHub: explícale en simple, sin jerga, y haz tú el trabajo técnico.

## Qué es este repo

Recursos de Estudio Svart, sacados de lo que el estudio usa de verdad para construir sus apps y páginas. Todo es genérico: no trae datos de ningún negocio real. Los ejemplos usan datos inventados.

| Carpeta | Qué hay | Para qué le sirve a la persona |
| --- | --- | --- |
| `scripts/etiquetas-envio/` | Script en Python | Pasar de una lista de pedidos a un PDF de etiquetas de envío para impresora térmica |
| `skills/capsulas/` | Skill | Escribir y producir series de videos cortos para TikTok, Reels y Shorts |
| `skills/wiki/` | Skill | Armar una wiki de conocimiento con lo que aprende de videos y artículos |
| `sistemas-de-diseno/` | Reglas y CSS | Hacer páginas web con el sistema mono-editorial |

Cada carpeta tiene su propio `README.md` o `SKILL.md` con el detalle. Léelo antes de usarla.

## Cómo ayudar

1. Pregunta qué quiere lograr y qué tiene (computador o solo teléfono, qué IA usa, si tiene Python o Claude Code). No asumas que sabe usar la terminal.
2. Elige el recurso que calza y dile en una frase qué va a obtener.
3. Haz tú los pasos técnicos: copiar archivos, instalar, correr comandos. Si no puedes ejecutar (por ejemplo, en un chat sin computador), dale los pasos de a uno y espera que te confirme cada uno.
4. Adapta el recurso a su negocio: cambia los datos de ejemplo por los suyos. Nunca subas a GitHub ni compartas sus datos de clientes.
5. Al terminar, dile cómo volver a usarlo la próxima vez en una o dos líneas.

## Recurso por recurso

### Etiquetas de envío

- Necesita Python 3.9+ y Google Chrome o Chromium. Sin dependencias.
- Pídele sus datos de remitente y guárdalos en `remitente.json`.
- Convierte sus pedidos (texto, captura o planilla) al formato de `ejemplo.json`. Si a un pedido le falta dirección, comuna, teléfono o nombre, pregúntale; no lo inventes.
- Corre `python3 etiquetas.py pedidos.json --remitente remitente.json` y entrégale la ruta del PDF.
- Antes del lote completo, sugiere imprimir una sola etiqueta para revisar el tamaño del rollo.

### Skills (`capsulas`, `wiki`)

- Claude Code: copia la carpeta de la skill a `~/.claude/skills/<nombre>/` (todos sus proyectos) o a `.claude/skills/<nombre>/` (un proyecto). Se usa con `/<nombre>`.
- Codex, Cursor y similares: va en `.agents/skills/<nombre>/`.
- Sin agente con archivos: pega el contenido de `SKILL.md` al inicio del chat y sigue sus instrucciones.

### Sistema mono-editorial

- Copia `mono-editorial.css` al proyecto y sigue las reglas de `mono-editorial.md`.
- Cambia `--accent` por el color de su marca, con contraste AA sobre blanco.

## Sin programar

Si la persona no quiere tocar código, mándala a [estudiosvart.com/recursos](https://estudiosvart.com/recursos): ahí cada recurso tiene una versión para pegar en ChatGPT, Gemini o Claude desde el teléfono.

## Reglas

- Español, en simple. Una cosa a la vez.
- No inventes datos de la persona ni de sus clientes.
- No cambies la lógica de los scripts sin decirle qué cambiaste y por qué.
