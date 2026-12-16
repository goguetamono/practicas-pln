# Guía de etiquetado: llamada a la acción (CTA)

## Definición operativa

Una publicación contiene una **llamada a la acción (CTA)** si el emisor pide, invita o anima explícitamente al lector a realizar una acción concreta (participar, compartir, donar, firmar, colaborar, asistir, inscribirse, informarse, actuar, etc.), mediante:
- un verbo en imperativo dirigido al lector,
- una perífrasis de invitación,
- un sustantivo de acción dirigido al lector,
- o un enlace presentado como recurso a consultar/escuchar/ver.

**No cuentan como CTA**: información o noticias sin petición al lector; enlaces meramente informativos; hashtags o lemas sin acción dirigida al lector; acciones de terceros; CTAs que solo aparecen en la imagen.

## Etiquetas

- **0** = No CTA.
- **1** = CTA.

## Casos límite

1. **Invitaciones implícitas**: si invita al lector a participar en un evento o actividad sin imperativo explícito ("te esperamos", "os invitamos", "nos vemos el sábado"), **CTA (1)**. Si la invitación es a terceros, **no CTA (0)**.
2. **Preguntas retóricas**: sin apelación al lector, **no CTA (0)**. Con apelación al lector (2ª persona, imperativo), **CTA (1)**.
3. **Acciones en pasado**: acción ya realizada (pasado, 3ª persona), **no CTA (0)**.
4. **Peticiones a instituciones**: petición a una institución (gobierno, ministerio), **no CTA (0)** para el lector. Solo CTA si también pide al lector.
5. **Acciones en imagen**: CTA solo en la imagen, **no CTA (0)** por texto, pero se registra como limitación.
6. **Otros**: hashtags de campaña, emojis de acción, enlaces sin verbo de invitación, agradecimientos, felicitaciones → **no CTA (0)**.

## Columna de referencia

- **Columna**: `llamada_accion` en `data/interim/anotacion_cta.csv`.
- **Procedimiento**: anotación manual de 250 publicaciones en el Ejercicio 4.11, a ciegas (sin mirar `pred_v0`). Un solo anotador.
- **Balance**: 92 CTA (1) / 158 no CTA (0). Prevalencia de CTA: 36,8%.

## Separación etiqueta vs features

- **Etiqueta (y_true)**: `llamada_accion` (0/1). **Nunca** como feature.
- **Features (X)**: `texto_clasico` o `texto_lemas` vectorizado con TF-IDF. **Nunca** `cta_pred`, `cta_evidencia`, `lemas_verbales`, etc. (son predicciones o derivados de la regla).
