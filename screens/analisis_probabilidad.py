import streamlit as st
import plotly.graph_objects as go

def probabilidad_posterior(p_a, p_a_b, var_a, var_b):
    import numpy as np
    import plotly.graph_objects as go

    st.subheader("Probabilidad Posterior")

    # Generamos un rango de valores de probabilidad
    x = np.linspace(0, 1, 500)

    # Simulamos distribuciones tipo campana alrededor de prior y posterior
    prior_sigma = 0.08
    post_sigma = 0.05

    prior = np.exp(-(x - p_a)**2 / (2 * prior_sigma**2))
    posterior = np.exp(-(x - p_a_b)**2 / (2 * post_sigma**2))

    # Normalizar
    prior = prior / prior.max()
    posterior = posterior / posterior.max()

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x,
        y=prior,
        mode="lines",
        name=f"Prior P({var_a})",
        line=dict(color="#1f77b4", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=x,
        y=posterior,
        mode="lines",
        name=f"Posterior P({var_a}|{var_b})",
        line=dict(color="#ff7f0e", width=3),
        fill='tozeroy',
        opacity=0.4
    ))

    fig.add_vline(
        x=p_a,
        line_dash="dash",
        line_color="#1f77b4",
        annotation_text="Prior"
    )

    fig.add_vline(
        x=p_a_b,
        line_dash="dash",
        line_color="#ff7f0e",
        annotation_text="Posterior"
    )

    fig.update_layout(
        title="Actualización Bayesiana de la Probabilidad",
        xaxis_title="Valor del parámetro (probabilidad del evento)",
        yaxis_title="Densidad",
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        f"""
        **Interpretación**

        - Prior: P({var_a}) = {p_a:.2%}
        - Posterior: P({var_a}|{var_b}) = {p_a_b:.2%}

        La evidencia **{var_b}** actualiza la probabilidad del evento **{var_a}**.
        """
    )

def probabilidades_marginales(p_a, var_a):
    st.subheader("Probabilidades Marginales")

    fig_g1 = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = p_a * 100,
            title = {'text': f"P(A): {var_a}"},
            gauge = {'axis': {'range': [0, 100]}, 'bar': {'color': "#1f77b4"}}
    ))
    st.plotly_chart(fig_g1, use_container_width=True)
    
def probablidad_condicional(p_a_b, p_b_a, var_a, var_b):
    st.subheader("Probabilidades Condicionales")
    tipo_condicional = st.radio("Selecciona perspectiva:", [f"P(A|B)", f"P(B|A)"], horizontal=True)
    
    if tipo_condicional == f"P(A|B)":
        val, label_main, label_sub = p_a_b, var_b, var_a
    else:
        val, label_main, label_sub = p_b_a, var_a, var_b

    fig_stack = go.Figure(data=[
        go.Bar(name=f'Ocurre {label_sub}', x=[label_main], y=[val], marker_color='#2ca02c'),
        go.Bar(name=f'No ocurre {label_sub}', x=[label_main], y=[1-val], marker_color='#d62728')
    ])
    fig_stack.update_layout(barmode='stack', yaxis_title="Probabilidad", yaxis_range=[0, 1])
    st.plotly_chart(fig_stack, use_container_width=True)
    
def analisis_bayes(p_a, p_b, p_a_b):
    st.subheader("Análisis de Bayes")
    tab1, tab2 = st.tabs(["Diagrama de Venn", "Actualización (Waterfall)"])

    with tab1:
        fig_venn = go.Figure()

        # Colores sugeridos: Azul acero y Coral suave
        color_a = "royalblue"
        color_b = "tomato"

        # Círculo A
        fig_venn.add_shape(type="circle",
            x0=0, y0=0, x1=2, y1=2,
            fillcolor=color_a, opacity=0.4, line_width=0)

        # Círculo B
        fig_venn.add_shape(type="circle",
            x0=1, y0=0, x1=3, y1=2,
            fillcolor=color_b, opacity=0.4, line_width=0)

        # Etiquetas con texto más grande
        fig_venn.add_annotation(x=0.4, y=1, text="A", showarrow=False, 
                                font=dict(size=26, color="white", family="Arial"))
        fig_venn.add_annotation(x=1.5, y=1, text="A ∩ B", showarrow=False, 
                                font=dict(size=26, color="white", family="Arial"))
        fig_venn.add_annotation(x=2.6, y=1, text="B", showarrow=False, 
                                font=dict(size=26, color="white", family="Arial"))

        # Ajustes críticos para la forma y visualización
        fig_venn.update_layout(
            xaxis=dict(visible=False, range=[-0.5, 3.5]),
            yaxis=dict(visible=False, range=[-0.5, 2.5], scaleanchor="x", scaleratio=1), # Esto hace que sean círculos perfectos
            height=400,
            margin=dict(l=20, r=20, t=20, b=20),
            plot_bgcolor="rgba(0,0,0,0)", # Fondo transparente
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig_venn, use_container_width=True)
        

    with tab2:
        # Waterfall: P(A) -> Efecto de la evidencia -> P(A|B)
        fig_water = go.Figure(go.Waterfall(
            orientation = "v",
            measure = ["relative", "relative", "total"],
            x = ["P(A) Inicial", "Efecto Evidencia (B)", "P(A|B) Final"],
            y = [p_a, p_a_b - p_a, p_a_b],
            text = [f"{p_a:.2%}", f"{p_a_b - p_a:+.2%}", f"{p_a_b:.2%}"],
            connector = {"line":{"color":"rgb(63, 63, 63)"}},
            increasing = {"marker":{"color":"#2ca02c"}},
            decreasing = {"marker":{"color":"#d62728"}},
            totals = {"marker":{"color":"#1f77b4"}}
        ))
        fig_water.update_layout(title="Ajuste Bayesiano de la Probabilidad", showlegend=False)
        st.plotly_chart(fig_water, use_container_width=True)
    
def mostrar_graficas(p_a, p_b, p_a_b, p_b_a, var_a, var_b):
    st.divider()

    probabilidades_marginales(p_a, var_a)


    # 2. STACKED BARS (Condicionales)
    probablidad_condicional(p_a_b, p_b_a, var_a, var_b)

    # 3. BAYES (Venn y Waterfall)
    analisis_bayes(p_a, p_b, p_a_b)
    
    #4 PROBABILIDAD POSTERIOR
    probabilidad_posterior(p_a, p_a_b, var_a, var_b)
    

def calcular_Px(caso, total):
    if total > 0:
        return caso / total
    else:
        return 0
def calcular_P1_P2(interseccion, p2):
    if p2 > 0:
        return interseccion / p2
    else:
        return 0
    
def bayes(p_b_a, p_a, p_b):
    if p_b > 0:
        return (p_b_a * p_a) / p_b
    

def main():
    st.subheader("Análisis probabilístico")
    if st.sidebar.button("←"):
        st.session_state["screen"] = 2
        st.rerun()
    st.sidebar.header("Configuración de análisis de fallo")
    st.sidebar.subheader("P(A)")
    variable_analisis = st.sidebar.selectbox("Variable de análisis", options=st.session_state["variables"]["binarias"])
    if variable_analisis:
        opcion_analisis = st.sidebar.selectbox(f"Valor de análisis {variable_analisis}", options=st.session_state["data"][variable_analisis].unique())
        
        st.sidebar.subheader("P(B)")
        todas_las_variables = (
        st.session_state["variables"]["categoricas"] + 
        st.session_state["variables"]["numericas"] + 
        st.session_state["variables"]["binarias"]
        )
        opciones_evidencia = [v for v in todas_las_variables if v != variable_analisis]
        variable_evidencia = st.sidebar.selectbox("Variable de evidencia (B)", options=opciones_evidencia)
        
        
    if variable_analisis and variable_evidencia:
        df = st.session_state["data"]
        n_filas = len(df)
        
        if variable_evidencia in st.session_state["variables"]["numericas"]:
            min_val = df[variable_evidencia].min()
            max_val = df[variable_evidencia].max()
            umbral = st.sidebar.slider(f"Umbral para {variable_evidencia}", min_val, max_val, min_val)
            
            mask_b = df[variable_evidencia] >= umbral
        else:
            opcion_evidencia = st.sidebar.selectbox(f"Valor de evidencia {variable_evidencia}", options=st.session_state["data"][variable_evidencia].unique())
            mask_b = df[variable_evidencia] == opcion_evidencia
        
        mask_a = df[variable_analisis] == opcion_analisis
        mask_interseccion = mask_a & mask_b
        
        p_a = calcular_Px(mask_a.sum(), n_filas)
        p_b = calcular_Px(mask_b.sum(), n_filas)
        p_interseccion = calcular_Px(mask_interseccion.sum(), n_filas)
        
        #P de A dado B y P de B dado A
        p_a_b = calcular_P1_P2(p_interseccion, p_b)
        p_b_a = calcular_P1_P2 (p_interseccion, p_a)
        
        comprobacion = bayes(p_b_a, p_a, p_b)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("P(A)", f"{p_a:.2%}")
        col2.metric("P(B)", f"{p_b:.2%}")
        col3.metric("P(B|A)", f"{p_b_a:.2%}")
        col4.metric("P(A|B)", f"{p_a_b:.2%}")
        col5.metric("P(A|B) calculada por Bayes", f"{comprobacion:.2%}")
        
        mostrar_graficas(p_a, p_b, p_a_b, p_b_a, variable_analisis, variable_evidencia)
        
        with st.container(horizontal_alignment='right'):
            if st.button("Clasificador Naive Bayes"):
                st.session_state["screen"] = 4
                st.rerun()
            
                
    else :
        st.warning("Selecciona una variable de análisis y una variable de evidencia para calcular las probabilidades.")
main()