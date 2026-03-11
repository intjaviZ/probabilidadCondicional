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
    st.subheader("Carga de data frame")
    file = st.file_uploader("Set de datos", type=["csv", "xlsx"])
    
    if file is not None:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
            st.write("csv")
        elif file.name.endswith('.xlsx'):
            df = pd.read_excel(file)
            st.write("xlsx")
        
        st.session_state["data"] = df
        st.dataframe(df.head())
        st.session_state["variables"] = detectar_variables(df)
        
        # variable_detectada = True
        # for variable in st.session_state["variables"]:
        #     if not st.session_state["variables"][variable]:
        #         variable_detectada = False
        #         break
        
        # if variable_detectada:
            # st.write(f"Variables detectadas: {st.session_state['variables']}")
        col1, col2, col3, col4 = st.columns(4)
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
main()