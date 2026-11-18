# Prácticas de Procesamiento del Lenguaje Natural (PLN) con Python

Este repositorio contiene el desarrollo de las prácticas 1 a 7 de la asignatura de Procesamiento del Lenguaje Natural, centradas en el análisis de un corpus de publicaciones de asociaciones españolas de enfermedades raras en redes sociales.

## 🎯 Objetivo del proyecto

El objetivo es recorrer el flujo completo de un proyecto de PLN: desde la exploración y limpieza de datos textuales hasta la clasificación automática con aprendizaje automático clásico. Se trabajará con técnicas de tokenización, lematización, análisis de frecuencias, vectorización (Bag of Words, TF-IDF) y modelos supervisados.

## 🐍 Versión de Python

- **Python 3.11** (64 bits).

## ⚙️ Pasos de instalación

Sigue estos pasos para reproducir el entorno en tu máquina local.

1. Clonar el repositorio (con SSH):
   ```bash
   git clone git@github.com:goguetamono/practicas-pln.git
   cd practicas-pln
   ```

2. Crear y activar el entorno virtual:
   - **Windows (PowerShell):**
     ```powershell
     py -3.11 -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux/macOS:**
     ```bash
     python3.11 -m venv .venv
     source .venv/bin/activate
     ```

3. Instalar las dependencias:
   ```bash
   python -m pip install --upgrade pip setuptools wheel
   python -m pip install -r requirements-base.txt
   ```

4. Descargar el modelo de español de spaCy:
   ```bash
   python -m spacy download es_core_news_sm
   ```

5. Registrar el kernel de Jupyter:
   ```bash
   python -m ipykernel install --user --name practicas-pln --display-name "Python (practicas-pln)"
   ```

## 🚀 Cómo iniciar JupyterLab

Desde la raíz del proyecto (con el entorno virtual activado):
```bash
jupyter lab
```

Abre el cuaderno que quieras ejecutar desde la carpeta `notebooks/` y asegúrate de seleccionar el kernel **"Python (practicas-pln)"**.

## 📂 Estructura del proyecto

```
practicas-pln/
├── .venv/                  # Entorno virtual (no versionado)
├── data/
│   ├── raw/                # Datos originales (no versionados)
│   ├── interim/            # Datos intermedios
│   └── processed/          # Datos procesados
├── models/                 # Modelos guardados (joblib, etc.)
├── notebooks/              # Cuadernos de Jupyter
├── reports/
│   ├── figures/            # Gráficos generados
│   └── tables/             # Tablas generadas
├── src/                    # Código reutilizable (funciones, reglas)
├── tests/                  # Pruebas automáticas (pytest)
├── .gitignore
├── README.md
└── requirements-base.txt
```

## 📝 Notas

- El corpus original **no se incluye** en el repositorio por motivos de privacidad y tamaño. Se debe solicitar al profesorado y colocar en `data/raw/publicaciones_asociaciones.csv`.
- Los cuadernos deben ejecutarse de principio a fin (Kernel > Restart & Run All) antes de entregar.
- Para cualquier duda, consultar la guía de prácticas proporcionada por el profesorado.

## 👤 Autor

- **Nombre:** Kleiler Josué Delgado Moreno
- **Curso:** 2026-2027