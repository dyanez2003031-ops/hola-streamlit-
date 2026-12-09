import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Hola mundo de Diego Yanez", page_icon="👋")
st.title("Hola mundo de Diego Yanez")

# 1. Saludo personalizado
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre.strip():
    st.success(f"¡Hola, {nombre.strip()}! Bienvenido a mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("2. Gráfica de barras")
factor = st.slider("Multiplicador", min_value=1, max_value=10, value=3)
datos = pd.DataFrame(
    {"Valor": [n * factor for n in [1, 2, 3, 4, 5]]},
    index=["A", "B", "C", "D", "E"],
)
st.bar_chart(datos)

# 3. Mapa con un punto en Mérida, Yucatán
st.header("3. Mapa")
merida = pd.DataFrame({"lat": [20.9674], "lon": [-89.5926]})
st.map(merida, zoom=11)
st.caption("Mérida, Yucatán, México")

# 4. Botón de globos
st.header("4. Celebración")
if st.button("¡Lanzar globos! 🎈"):
    st.balloons()

# 5. Pregunta de opción múltiple
st.header("5. Pon a prueba lo que sabes")
respuesta = st.radio(
    "¿Cuál es la capital del estado de Yucatán?",
    ["Campeche", "Mérida", "Cancún", "Valladolid"],
    index=None,
)
if st.button("Revisar respuesta"):
    if respuesta is None:
        st.warning("Primero elige una opción.")
    elif respuesta == "Mérida":
        st.success("¡Correcto! Mérida es la capital de Yucatán.")
    else:
        st.error(f"Incorrecto: {respuesta} no es la capital. La respuesta es Mérida.")

