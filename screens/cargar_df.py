import streamlit as st
import pandas as pd

def es_fecha(col):
    if pd.api.types.is_datetime64_any_dtype(col):
        return True
    try:
        sample = col.dropna().head(5)
        if not sample.empty:
            if pd.api.types.is_numeric_dtype(col):
                return False
            pd.to_datetime(sample, errors='raise', format='mixed', dayfirst=True)
            return True
        return False
    except:
        return False

def detectar_variables(df):
    variables = {
        "fecha": [],
        "categoricas": [],
        "numericas": [],
        "binarias": []
    }
    if df is not None: 
        local_df = df.copy()
        
    if local_df is not None:
        col_fecha = False
        for col in local_df.columns:
            #Tipo fecha
            if not col_fecha:
                fecha = es_fecha(local_df[col])
                if fecha:
                    variables['fecha'].append(col)
                    col_fecha = True
                    continue
            #Tipo binaria
            n_unique = local_df[col].nunique()
            if n_unique == 2:
                variables['binarias'].append(col)
                continue
            #tipo numérica
            if pd.api.types.is_numeric_dtype(local_df[col]):
                variables['numericas'].append(col)
                continue
            if n_unique > 2:
                variables['categoricas'].append(col)
                continue
        return variables

def main():
    st.set_page_config(initial_sidebar_state="collapsed")
    
    st.subheader("Carga de data frame")
    col1, col2 = st.columns(2,  vertical_alignment="top", gap="medium", border=True)
    with col1:
        file = st.file_uploader(label="Set de datos", type=["csv", "xlsx"], help="Carga un archivo CSV o Excel para comenzar el análisis",)
    
    if file is not None:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith('.xlsx'):
            df = pd.read_excel(file)
        
        st.session_state["data"] = df
        
        with col2:
            max_filas = 50 if len(df) > 50 else len(df)
            with st.container(gap="small", horizontal=True, horizontal_alignment="right"):
                st.write(f"Cantidad de filas: **{len(df)}**")
                st.write(f"Cantidad de columnas: **{len(df.columns)}**")
                st.write("Selecciona el número de filas a mostrar en la vista previa del dataset")
            vista_previa = st.slider(
            "Vista previa", min_value=1, max_value=max_filas, value=5, step=1, 
            help="Selecciona el número de filas a mostrar en la vista previa del dataset")
        
        st.divider()
        st.dataframe(df.head(n=vista_previa))
        st.write(df.describe())
        st.session_state["variables"] = detectar_variables(df)
        st.divider()
    
        with st.container():
            col1, col2, col3, col4 = st.columns(4, border=True, gap="small")
            with col1:
                st.subheader("Fecha")
                for i, d in enumerate(st.session_state['variables']['fecha'], start=1):
                    st.markdown(f"{i}. **{d}**")
            with col2:
                st.subheader("Categoricas")
                for i, d in enumerate(st.session_state['variables']['categoricas'], start=1):
                    st.markdown(f"{i}. **{d}**")
            with col3:
                st.subheader("Numericas")
                for i, d in enumerate(st.session_state['variables']['numericas'], start=1):
                    st.markdown(f"{i}. **{d}**")
            with col4:
                st.subheader("Binarias")
                for i, d in enumerate(st.session_state['variables']['binarias'], start=1):
                    st.markdown(f"{i}. **{d}**")
                        
        with st.container(horizontal=True, horizontal_alignment="right"):
            if st.button("Explorar"):
                st.session_state["screen"] = 2
                st.rerun()
    else:
        with col2:
            st.write("**Esperando dataSet...**")
main()