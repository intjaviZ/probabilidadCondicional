import streamlit as st

st.set_page_config(layout="wide")


if "screen" not in st.session_state:
    st.session_state["screen"] = 1
if "data" not in st.session_state:
    st.session_state["data"] = None
if "variables" not in st.session_state:
        st.session_state["variables"] = {
            "fecha": [],
            "categoricas": [],
            "numericas": [],
            "binarias": []
        }

st.title("Visor de probabilidades")

cargar_df = st.Page("./screens/cargar_df.py", title="Carga de data frame")
exploracion_df = st.Page("./screens/exploracion_df.py", title="Exploración de data frame")
analisis_prob = st.Page("./screens/analisis_probabilidad.py", title="Análisis probabilístico")
clasificador_bayes = st.Page("./screens/clasificador_bayes.py", title="Clasificador Naive Bayes")

if st.session_state["screen"] == 1:
    page = st.navigation([cargar_df], position="hidden")
elif st.session_state["screen"] == 2:
    page = st.navigation([exploracion_df], position="hidden")
elif st.session_state["screen"] == 3:
    page = st.navigation([analisis_prob], position="hidden")
elif st.session_state["screen"] == 4:
    page = st.navigation([clasificador_bayes], position="hidden")
page.run()