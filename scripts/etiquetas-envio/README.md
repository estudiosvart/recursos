# Etiquetas de envío

Script en Python que convierte una lista de pedidos en un PDF de etiquetas de envío para impresora térmica (rollo 100 × 150 mm, 4 × 6"). Una etiqueta por página, con remitente, destinatario, recuadro de envío y los productos del pedido.

![Etiquetas de ejemplo](muestra.png)

## Uso

```bash
python3 etiquetas.py ejemplo.json --remitente remitente.json
```

El PDF queda en `./etiquetas/`. Opciones:

| Opción | Para qué |
| --- | --- |
| `--remitente remitente.json` | Tus datos: nombre, RUT y contacto |
| `--sin-remitente` | Solo los datos del destinatario |
| `--desde 73` | Número de la primera etiqueta (si los pedidos no traen número) |
| `--ancho 100 --alto 150` | Otro tamaño de rollo, en mm; todo escala solo |
| `--html` | Deja también el `.html` para revisarlo |
| `--salida carpeta` | Dónde guardar el PDF |

## Formato de los pedidos

```json
[{"pedido": "1001", "nombre": "...", "rut": "...", "fono": "...", "comuna": "...",
  "direccion": "...", "correo": "...", "envio": "Starken", "modelos": ["Talla 38 · Polera"]}]
```

`pedido` y `envio` son opcionales. Sin `envio`, el recuadro queda en blanco para escribirlo a mano. Con 3 productos o más, o una dirección larga, la letra se achica sola para que nada se corte.

## Con IA

Pásale a tu IA una foto o captura de los pedidos y pídele: "Arma el pedidos.json para etiquetas.py con estos pedidos". Después corre el script.

## Requisitos

Python 3.9+ y Google Chrome o Chromium (se usa para imprimir el PDF). Sin dependencias.

Sin programar: en [estudiosvart.com/recursos](https://estudiosvart.com/recursos) está la versión para pegar en ChatGPT, Gemini o Claude.
