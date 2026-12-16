# Ficha de modelo: clasificador de llamada a la acción (CTA)

## 1. Tarea

Clasificación binaria de publicaciones para detectar **llamadas a la acción (CTA)**: publicaciones que piden, invitan o animan explícitamente al lector a realizar una acción concreta (participar, compartir, donar, firmar, colaborar, asistir, inscribirse, informarse, actuar, etc.).

## 2. Datos

- **Corpus**: publicaciones de asociaciones de enfermedades raras (35.111 publicaciones deduplicadas).
- **Muestra anotada**: 250 publicaciones anotadas manualmente en el Ejercicio 4.11 (92 CTA, 158 no CTA).
- **Conjunto de entrenamiento**: `trainval` (208 publicaciones, 76 asociaciones).
- **Conjunto de test**: 42 publicaciones (20 asociaciones), **evaluación final, una sola pasada**.
- **Partición**: por `id_asociacion` (`StratifiedGroupKFold` en CV, `GroupShuffleSplit` en dev/test). **0 solape de asociaciones** entre train y test.

## 3. Clases

- **0**: no CTA (publicación informativa, descriptiva o expresiva, sin petición al lector).
- **1**: CTA (publicación que pide, invita o anima explícitamente al lector a realizar una acción concreta).

## 4. Preprocesamiento

- **Texto de entrada**: `texto_clasico` (con marcadores enmascarados `<url>`, `<usuario>`, `<emoji>`, `<email>`).
- **Vectorizador**: `TfidfVectorizer(min_df=2, max_df=0.98, ngram_range=(1,2), sublinear_tf=True, stop_words=stopwords_adaptadas, lowercase=True, token_pattern=r"\b\w+\b")`.
- **Clasificador**: `LogisticRegression(class_weight="balanced", max_iter=2000, random_state=42)`.
- **Pipeline**: `TfidfVectorizer` + `LogisticRegression`. **El vectorizador va dentro del Pipeline** (anti-fuga).

## 5. Partición

| Conjunto | Publicaciones | Asociaciones | CTA | No CTA |
|---|---|---|---|---|
| **trainval** | 208 | 76 | 74 | 134 |
| **test** | 42 | 20 | 18 | 24 |

- **Split por `id_asociacion`**: ninguna asociación aparece en train y test a la vez.
- **CV en trainval**: `StratifiedGroupKFold` con 5 pliegues.
- **Test**: evaluación final, una sola pasada.

## 6. Métricas (test, 42 publicaciones: 18 CTA, 24 no CTA)

| Modelo | Accuracy | Macro-F1 | Recall CTA | Precisión CTA | F1 CTA |
|---|---|---|---|---|---|
| Baseline clase mayoritaria | 0,5714 | 0,3636 | 0,0000 | 0,0000 | 0,0000 |
| Regla lingüística v2 | 0,7381 | 0,6998 | 0,4444 | 0,8889 | 0,5926 |
| Naive Bayes | 0,7143 | 0,6786 | 0,4444 | 0,8000 | 0,5714 |
| **Regresión Logística** | **0,7619** | **0,7569** | **0,7222** | **0,7222** | **0,7222** |
| SVM lineal | 0,7619 | 0,7569 | 0,7222 | 0,7222 | 0,7222 |

- **Clase positiva**: CTA (1).
- **Modelo final**: **Regresión Logística** (mejor macro-F1 y recall CTA; probabilidades calibradas).
- **Matriz de confusión** (Regresión Logística, test): TN=19, FP=5, FN=5, TP=13.

## 7. Limitaciones

- **Muestra pequeña**: 208 publicaciones de trainval, 42 de test. **La varianza de las métricas es alta**.
- **Anotador único**: no hay doble anotación ni kappa. **Los juicios son subjetivos**.
- **Atajos**: `usuario` y `url` tienen coeficientes negativos fuertes. **El modelo aprende "muchas menciones = no CTA" y "URLs = no CTA"**.
- **CTAs en imagen**: el corpus tiene CTAs que solo aparecen en la imagen. **Ningún sistema textual las detecta**.
- **Sinónimos**: TF-IDF es léxico, no semántico. **No reconoce sinónimos** que no comparten términos.
- **Cambios de dominio**: el modelo está ajustado sobre enfermedades raras. **No generaliza a otros dominios**.
- **`accion_implicita` (4 FN) y `verbo_ambiguo` (4 errores)**: las categorías de error más frecuentes. **El modelo no detecta CTA con perífrasis** y **se confunde con verbos de acción en agradecimientos/noticias**.
- **Sobreajuste a `trainval`**: el macro-F1 en val (0,9672) es mucho más alto que en test (0,7569). **El test es la evaluación honesta**.

## 8. Riesgos y uso previsto

**Uso previsto**:
- **Análisis descriptivo** de llamadas a la acción en el corpus de asociaciones de enfermedades raras.
- **Exploración** de patrones de comunicación.
- **Investigación** en PLN.

**Riesgos y advertencias**:
- **El sistema clasifica lenguaje y no evalúa la calidad, veracidad o conveniencia sanitaria de una publicación**. **No usar para decisiones clínicas**.
- **No usar para moderación automática** sin revisión humana. **El modelo puede cometer errores** (falsos positivos y falsos negativos).
- **No usar para decisiones sobre personas o asociaciones**. **El modelo no es una verdad absoluta**.
- **No usar en dominios distintos** al de enfermedades raras. **El vocabulario no cubrirá los términos relevantes**.
- **No redistribuir el corpus ni los datos anotados**. **Uso exclusivamente docente**.

## 9. Versiones

- **Python**: 3.11.9
- **scikit-learn**: 1.9.1
- **spaCy**: 3.8.18
- **Fecha de entrenamiento**: 2026-12-15T02:19:15.147785
- **Modelo**: `models/clasificador_llamada_accion.joblib`
- **Metadatos**: `models/clasificador_llamada_accion_metadata.joblib`

## 10. Cómo usar el modelo

```python
from src.inferencia import predecir

textos = ["Participa en nuestra campaña", "La asociación organizó una jornada"]
resultado = predecir(textos)
print(resultado["etiquetas"])       # [1, 0]
print(resultado["probabilidades"])  # [0.85, 0.12]

