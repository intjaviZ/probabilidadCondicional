import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from generador_insights import obtener_insights_probabilidad

def discretizar_por_cuartiles(df, variables_numericas):
    df_disc = df.copy()
    for col in variables_numericas:
        try:
            df_disc[col] = pd.qcut(df[col], q=4, labels=['Q1: Bajo', 'Q2: Medio-Bajo', 'Q3: Medio-Alta', 'Q4: Alto'], duplicates='drop')
        except ValueError:
            df_disc[col] = pd.qcut(df[col], q=2, labels=['Bajo', 'Alto'], duplicates='drop')
    return df_disc

def calcular_naive_bayes_prediccion(df, clase_col, clase_val, evidencias_dict):
    total_n = len(df)
    prior = len(df[df[clase_col] == clase_val]) / total_n
    if prior == 0: return 0
    
    likelihood_acumulada = 1.0
    df_clase = df[df[clase_col] == clase_val]
    
    for var, val_observado in evidencias_dict.items():
        coincidencias = len(df_clase[df_clase[var] == val_observado])
        p_evidencia_dado_clase = (coincidencias + 1) / (len(df_clase) + df[var].nunique())
        likelihood_acumulada *= p_evidencia_dado_clase
        
    return prior * likelihood_acumulada

def main():
    st.subheader("Clasificador Naive Bayes")
    df_original = st.session_state["data"]
    vars_dict = st.session_state["variables"]
    
    df = discretizar_por_cuartiles(df_original, vars_dict["numericas"])
    
    if st.sidebar.button("←"):
        st.session_state["screen"] = 3
        st.rerun()
    st.sidebar.header("Configuración del Modelo")
    
    clase_col = st.sidebar.selectbox("Variable Objetivo (Clase)", options=vars_dict["binarias"])
    clase_opciones = df[clase_col].unique()
    objetivo_positivo = st.sidebar.selectbox("Valor Positivo (Fallo/Éxito)", options=clase_opciones)
    objetivo_negativo = [opt for opt in clase_opciones if opt != objetivo_positivo][0]

    todas_posibles = vars_dict["categoricas"] + vars_dict["numericas"] + vars_dict["binarias"]
    todas_posibles = [v for v in todas_posibles if v != clase_col]
    
    evidencias_seleccionadas = st.sidebar.multiselect("Seleccionar Evidencias (Pistas)", options=todas_posibles)

    st.sidebar.subheader("Valores Observados")
    input_evidencias = {}
    for var in evidencias_seleccionadas:
        input_evidencias[var] = st.sidebar.selectbox(f"Valor de {var}", options=df[var].unique())

    if clase_col and evidencias_seleccionadas:
        prob_pos = calcular_naive_bayes_prediccion(df, clase_col, objetivo_positivo, input_evidencias)
        prob_neg = calcular_naive_bayes_prediccion(df, clase_col, objetivo_negativo, input_evidencias)
        
        suma = prob_pos + prob_neg
        p_final_pos = (prob_pos / suma) if suma > 0 else 0
        p_final_neg = (prob_neg / suma) if suma > 0 else 0


        with st.container(border=True):
            st.subheader("Diagnóstico de Probabilidad")
            col1, col2 = st.columns([2, 1])
            
            with col1:
                fig_prob = go.Figure(go.Bar(
                    x=[p_final_pos, p_final_neg],
                    y=[f"Prob. {objetivo_positivo}", f"Prob. {objetivo_negativo}"],
                    orientation='h',
                    marker_color=['#e74c3c', '#2ecc71']
                ))
                fig_prob.update_layout(xaxis_range=[0, 1], title="Resultado de Inferencia")
                st.plotly_chart(fig_prob, use_container_width=True)
            
            with col2:
                st.metric(f"Probabilidad de {objetivo_positivo}", f"{p_final_pos:.2%}")
                st.write(f"Basado en {len(evidencias_seleccionadas)} evidencias.")

        # B. EVALUACIÓN DEL MODELO (Matriz y Métricas)
        with st.container(border=True):
            st.subheader("Evaluación del Clasificador (Rendimiento)")
            
            y_real = df[clase_col]
            y_pred = []
            
            for idx, row in df.iterrows():
                evidencias_fila = {v: row[v] for v in evidencias_seleccionadas}
                p_pos = calcular_naive_bayes_prediccion(df, clase_col, objetivo_positivo, evidencias_fila)
                p_neg = calcular_naive_bayes_prediccion(df, clase_col, objetivo_negativo, evidencias_fila)
                y_pred.append(objetivo_positivo if p_pos >= p_neg else objetivo_negativo)
            
            # Cálculo de Matriz de Confusión
            tp = sum((y_real == objetivo_positivo) & (np.array(y_pred) == objetivo_positivo))
            tn = sum((y_real == objetivo_negativo) & (np.array(y_pred) == objetivo_negativo))
            fp = sum((y_real == objetivo_negativo) & (np.array(y_pred) == objetivo_positivo))
            fn = sum((y_real == objetivo_positivo) & (np.array(y_pred) == objetivo_negativo))

            # Métricas
            accuracy = (tp + tn) / len(df)
            sensibilidad = tp / (tp + fn) if (tp + fn) > 0 else 0
            especificidad = tn / (tn + fp) if (tn + fp) > 0 else 0

            m1, m2, m3 = st.columns(3)
            m1.metric("Accuracy", f"{accuracy:.2%}")
            m2.metric("Sensibilidad", f"{sensibilidad:.2%}")
            m3.metric("Especificidad", f"{especificidad:.2%}")

            z = [[tn, fp], [fn, tp]]
            x_labels = [f"Pred: {objetivo_negativo}", f"Pred: {objetivo_positivo}"]
            y_labels = [f"Real: {objetivo_negativo}", f"Real: {objetivo_positivo}"]
            
            fig_conf = px.imshow(z, x=x_labels, y=y_labels, text_auto=True, color_continuous_scale='RdPu', title="Matriz de Confusión")
            st.plotly_chart(fig_conf, use_container_width=True)
        
        with st.container():
            if st.button("Ver insights"):
                meta = {
                    "Variable Objetivo": clase_col,
                    "Clase Positiva": objetivo_positivo,
                    "Clase Negativa": objetivo_negativo,
                    "Evidencias y Valores Observados": input_evidencias,
                    "Métricas del Modelo": {
                        "Accuracy": f"{accuracy:.2%}",
                        "Sensibilidad": f"{sensibilidad:.2%}"
                    }
                }
                res = {
                    f"Probabilidad de {objetivo_positivo}": p_final_pos,
                    f"Probabilidad de {objetivo_negativo}": p_final_neg
                }
                
                with st.spinner("Interpretando modelo multivariable..."):
                    insight = obtener_insights_probabilidad("Clasificador Naive Bayes", meta, res)
                    if insight is None:
                        st.error("Los insights no están disponibles por el momento :(")
                    else:
                        st.markdown(insight)
        

    else:
        st.info("Selecciona la variable objetivo y al menos una evidencia en el panel lateral.")

main()