# Mono-editorial minimalista

Sistema de diseño por defecto de Estudio Svart para webs, landings y documentos.

## Idea central

Parece un cuaderno técnico bien impreso: blanco, negro, un solo color, tipografía monoespaciada y líneas finas. El contenido es el diseño. Si algo no ayuda a leer, sobra.

## Color

```css
:root {
  --paper: #ffffff;   /* fondo */
  --ink: #0e0e0e;     /* texto y botones */
  --accent: #1b3fa0;  /* uno por proyecto */
  --rule: #e5e5e5;    /* líneas divisorias */
  --mute: #6e6e6e;    /* metadatos */
  --soft: #f6f6f3;    /* fondo de secciones alternas */
}
```

- Un solo acento por proyecto. Se usa en una palabra del título, enlaces, etiquetas de categoría y estados `hover`.
- El acento debe tener contraste AA sobre blanco. No se usan acentos claros para texto.
- Sin gradientes. Sin sombras.

## Tipografía

```css
--mono-display: 'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, monospace;
--mono-text: 'DM Mono', ui-monospace, 'SF Mono', Menlo, monospace;
```

```html
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
```

| Uso | Fuente | Tamaño | Tratamiento |
| --- | --- | --- | --- |
| Título de portada | JetBrains Mono 700 | `clamp(44px, 11.5vw, 168px)` | Mayúsculas, `line-height` 0.9, `letter-spacing` -0.05em |
| Título de página | JetBrains Mono 700 | `clamp(36px, 7vw, 88px)` | Mayúsculas, `line-height` 0.95, `letter-spacing` -0.04em |
| Título de ítem | JetBrains Mono 600 | `clamp(18px, 2vw, 26px)` | Mayúsculas, `line-height` 1.15 |
| Encabezado de sección | JetBrains Mono 600 | 14px | Mayúsculas, con `↘` delante |
| Texto | DM Mono 400 | 15px | `line-height` 1.6 |
| Artículo | DM Mono 400 | 16px | `line-height` 1.8, ancho máximo 680px |
| Etiqueta | DM Mono 400 | 11px | Mayúsculas, `letter-spacing` 0.06em |

## Espaciado y estructura

```css
--gutter: clamp(16px, 3vw, 40px);
--section-pad: clamp(56px, 8vw, 120px);
--measure: 680px;
```

- Contenedor de 1200px de ancho máximo.
- Las secciones se separan con espacio y una línea de 1px, no con cajas.
- Encabezado de sección: texto a la izquierda, dato o enlace a la derecha, línea negra de 1px debajo.
- Radio de borde: 0 en todo.

## Componentes

### Navegación

Barra fija arriba, fondo blanco, línea inferior de 1px. Logotipo de dos letras a la izquierda, con la segunda en el color de acento. Enlaces en mayúsculas de 13px.

### Lista numerada

Reemplaza a las tarjetas. Cada fila: número (`№ 003` o `/01`) en gris, contenido, y acción a la derecha (`Leer ↗`). Línea de 1px entre filas. Al pasar el cursor, la fila se desplaza 12px y el título toma el acento.

### Botón

- Primario: fondo `--ink`, texto blanco, borde de 1px, sin radio, 48px de alto mínimo, JetBrains Mono 600 de 13px en mayúsculas. `hover`: fondo en el color de acento.
- Secundario: transparente con borde negro.
- Deshabilitado: transparente, texto gris, borde `--rule`.
- Una sola acción primaria por pantalla.

### Bloque destacado

Borde negro de 1px, sin fondo ni sombra. Etiqueta en acento, título en mayúsculas, un párrafo y un botón.

### Preguntas frecuentes

`<details>` con línea inferior de 1px. Sin iconos añadidos.

### Tablas

Solo líneas horizontales de 1px. Cabeceras como etiquetas en gris.

## Accesibilidad

- Contraste mínimo WCAG AA.
- Foco siempre visible: `outline: 2px solid var(--accent); outline-offset: 3px`.
- Hit area mínima de 44×44px.
- No comunicar estado solo con color.

## Lo que no se hace

- Sombras, gradientes, esquinas redondeadas, tarjetas con relieve.
- Más de un color de acento en un mismo proyecto.
- Emojis, iconos decorativos, imágenes de relleno.
- Tipografías no monoespaciadas.
- `!important`, salvo emergencia documentada.

## Fuera de la web

- PDF y documentos: mismas fuentes y colores; líneas finas en vez de cajas.
- Planillas: Excel y Google Sheets no garantizan estas fuentes; se usa una fuente del sistema y se respetan los colores (negro, blanco, acento y un amarillo suave para las celdas editables).
