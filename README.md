# 💬 Servicio Web de Análisis de Sentimientos (NLP)

**Estudiante:** Josthyn Mauricio Maldonado Cruz  
**Asignatura:** Computación en la Nube  
**Docente:** Ing. Asalia Zavala  

---

## 📋 Descripción del Servicio
Aplicación web de Procesamiento de Lenguaje Natural (NLP) desarrollada en Python con **Streamlit** y **Scikit-Learn**, capaz de analizar reseñas o comentarios de clientes y clasificarlos automáticamente en tres categorías de sentimiento: **Positivo**, **Neutral** o **Negativo**, mostrando además el porcentaje de confianza de la predicción.

El flujo de trabajo abarca desde el preprocesamiento de texto y entrenamiento de un pipeline (`TfidfVectorizer` + `LogisticRegression`) en **Google Colab**, hasta el control de versiones en **GitHub** y el despliegue continuo en **Streamlit Community Cloud**.

---

## 🔗 Enlaces del Proyecto
* **Dataset de Kaggle (Amazon Fine Food Reviews):** [Ver dataset en Kaggle](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)
* **Notebook de Google Colab (Entrenamiento y Evaluación):** [Abrir notebook en Colab](PEGA_AQUI_EL_ENLACE_DE_TU_COLAB_CON_PERMISO_DE_LECTURA)
* **Aplicación Web en Producción (Streamlit):** [Abrir aplicación en Streamlit](PEGA_AQUI_TU_URL_DE_STREAMLIT)

---

## 🛠️ Estructura del Repositorio
```text
analizador-sentimientos/
├── app.py                        # Interfaz web y lógica de inferencia en Streamlit
├── requirements.txt              # Dependencias del proyecto
├── modelo_sentimientos.joblib    # Pipeline entrenado y exportado desde Colab
├── entrenamiento.ipynb           # Notebook con limpieza, entrenamiento y métricas
├── assets/                       # Capturas de pantalla de evidencia
│   ├── colab_metricas.png
│   └── streamlit_app.png
└── README.md                     # Documentación técnica del proyecto
