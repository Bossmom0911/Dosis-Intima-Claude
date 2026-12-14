# Código del panel «Oficina Dosis Íntima»

Copia de respaldo de la página del panel: artifact b1a3615b-5b0f-4acc-a285-648277bfd5aa, documentos `files/index.html` y `files/panel.js`.

## Dónde escribe el equipo (documentos del panel)

- `data/panel/dia/<AAAA-MM-DD>`: las prioridades del día. Campos: `fecha`, `p1`, `p2`, `p3`, y el tiempo de cada una en `t1`, `t2`, `t3`.
- `data/panel/piezas/<id>`: una pieza por red. Campos:
  - publicación: `fecha`, `hora`, `red`, `formato`, `titulo`, `pilar`, `proposito`, `palabra_clave`;
  - textos: `caption`, `hashtags`, `primer_comentario`, `texto_en_pantalla`;
  - material: `visual`, y `imagen` / `video` con una URL `/_blob/` de `upload_asset`;
  - revisión: `estado` (`ajustar` | `lista` | `aprobada` | `publicada`), `veredicto`, `pendiente`, `notas`.
- `data/panel/aprobaciones/<id>`: decisiones para la dueña. Campos: `orden`, `pregunta`, `contexto`, `recomendacion`, `boton_si`, `boton_no`, `estado` (`pendiente` | `aprobada` | `rechazada`), `respuesta`, `respondido`.
- `data/panel/olga/<id>`: novedades y oportunidades. Campos: `tipo` (`novedad` | `venta cruzada` | `recompra` | `contenido` | `expansion` | `suplidora`), `fecha`, `titulo`, `detalle`, `enlace`, `impacto`.
- `data/oficina/numeros/<lunes>`: los números de la semana que anota la dueña.

La dueña cambia `estado` en las piezas y responde las aprobaciones desde el panel. El equipo las lee en cada ronda (`db_list`) y anota las decisiones en `entregas/registro-decisiones.md`.
