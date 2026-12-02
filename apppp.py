import re
import joblib
import streamlit as st

st.set_page_config(
    page_title="Analizador de Sentimientos (NLP)",
    page_icon="💬",
    layout="centered",
)


def limpiar_texto(texto: str) -> str:
  texto = str(texto).lower()
  texto = re.sub(r"<.*?>", " ", texto)
  texto = re.sub(r"http\S+|www\S+", " ", texto)
  texto = re.sub(r"[^a-záéíóúñ0-9\s]", " ", texto)
  texto = re.sub(r"\s+", " ", texto).strip()
  return texto


@st.cache_resource
def cargar_modelo():
  return joblib.load("modelo_sentimientos.joblib")


st.title("💬 Analizador de Sentimientos (NLP)")
st.markdown(
    "Servicio web de Procesamiento de Lenguaje Natural para clasificar reseñas "
    "en **Positivo**, **Neutral** o **Negativo**."
)

modelo = cargar_modelo()

resena = st.text_area(
    "Escribe o pega una reseña o comentario:",
    height=150,
    placeholder=(
        "Ejemplo: This product is amazing, arrived on time and works perfectly!"
    ),
)

if st.button("Analizar Sentimiento", type="primary"):
  texto_limpio = limpiar_texto(resena)
  if not texto_limpio:
    st.warning("Por favor, ingresa una reseña válida antes de analizar.")
  else:
    prediccion = modelo.predict([texto_limpio])[0]
    probabilidades = modelo.predict_proba([texto_limpio])[0]
    confianza = max(probabilidades) * 100

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
      st.subheader("Sentimiento Predicho")
      if prediccion == "Positivo":
        st.success(f"😊 {prediccion}")
      elif prediccion == "Negativo":
        st.error(f"😞 {prediccion}")
      else:
        st.info(f"😐 {prediccion}")

    with col2:
      st.subheader("Confianza del Modelo")
      st.metric(label="Probabilidad", value=f"{confianza:.2f}%")

    with st.expander("Ver desglose de probabilidades"):
      for clase, prob in zip(modelo.classes_, probabilidades):
        st.write(f"- **{clase}:** {prob * 100:.2f}%")