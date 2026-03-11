import streamlit as st
import pandas as pd
import plotly.express as px

def grafica_numerica(df, col_seleccionada, bins_numerica):
    with st.container(border=True):
        fig = px.histogram(
            df,
            x=col_seleccionada, 
            nbins= bins_numerica,
            title=f"Histograma de {col_seleccionada}",
            template="plotly_white"
        )
        fig.update_layout(
            xaxis_title=col_seleccionada,
            yaxis_title="Frecuencia",
            bargap=0.1
        )
        st.plotly_chart(fig, use_container_width=True)

        st.write("Estadísticas")
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        with col1:
            st.metric("Mínimo", f"{df[col_seleccionada].min():.2f}")
        with col2:
            st.metric("Máximo", f"{df[col_seleccionada].max():.2f}")
        with col3:
            st.metric("Media", f"{df[col_seleccionada].mean():.2f}")
        with col4:
            st.metric("Moda", f"{df[col_seleccionada].mode()[0]:.2f}")
        with col5:
            st.metric("Desviación Estándar", f"{df[col_seleccionada].std():.2f}")
        with col6:
            st.metric("Percentil 75", f"{df[col_seleccionada].quantile(0.75):.2f}")
            
def grafica_temporal(df, lista_fechas):
    with st.container(border=True):
        
        col_fecha = lista_fechas[0]
        
        df_temp = df.copy()
        df_temp[col_fecha] = pd.to_datetime(df_temp[col_fecha])
        
        df_counts = df_temp.groupby(df_temp[col_fecha].dt.date).size().reset_index(name='Frecuencia')
        df_counts.columns = ['Fecha', 'Cantidad de Registros']

        fig = px.line(
            df_counts, 
            x='Fecha', 
            y='Cantidad de Registros',
            title=f"Registros a lo largo del tiempo ({col_fecha})",
            markers=True,
            template="plotly_white"
        )
        st.plotly_chart(fig, use_container_width=True)
        col1, col2 = st.columns(2)
        col1.metric("Fecha Inicial", str(df_counts['Fecha'].min()))
        col2.metric("Fecha Final", str(df_counts['Fecha'].max()))

def grafica_categorica(df, col_seleccionada):
    with st.container(border=True):
        # col1, col2 = st.columns([1,2], vertical_alignment='center')
        col1, col2 = st.columns([1,2])
        with col1:
            counts = df[col_seleccionada].value_counts()            
            
            st.metric(label="Moda", value=counts.idxmax(), help="Categoría más frecuente")
            st.metric(
                label="Frecuencia", 
                value=counts.max(), 
                help="Número de veces que aparece la moda"
            )     
            st.metric(
                label="Representatividad", 
                value=f"{counts.max() / len(df) * 100:.1f}%",
                delta=f"{len(counts)} categorías totales",
                delta_color="normal",
                help="Porcentaje que representa la moda respecto al total de registros"
            )
            
        with col2:        
            color_palette = px.colors.qualitative.Prism
            fig = px.pie(
                df, 
                names=col_seleccionada, 
                hole=0.5,
                color_discrete_sequence=color_palette,
                template="plotly_white"
            )
            fig.update_traces(
                textposition='inside', 
                textinfo='percent+label',
                pull=[0.05] * len(df[col_seleccionada].unique())
            )
            fig.update_layout(
                title=dict(
                    text=f"Análisis de <b>{col_seleccionada}</b>",
                    x=0.5,
                    xanchor='center',
                    font=dict(size=20)
                ),
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
                margin=dict(t=60, b=20, l=20, r=20)
            )
            st.plotly_chart(fig, use_container_width=True)
        
        
        
def main():
    st.subheader("Exploración de data frame")
    
    df = st.session_state["data"]
    variables = st.session_state["variables"]
    variables_numericas = variables["numericas"]
    variables_categoricas = variables["categoricas"]
    lista_fechas = variables["fecha"]
    
    with st.sidebar:
        if st.button("←"):
            st.session_state["screen"] = 1
            st.rerun()
            
        st.header("Configuración de Gráficos")
        
        st.subheader("Gráficos numéricos")
        col_numerica = st.selectbox(
            "Selecciona la variable para el histograma:",
            options=variables_numericas,
            index=0
        )
        bins_numerica = st.slider("Número de contenedores (bins):", min_value=5, max_value=50, value=20)
        
        st.subheader("Graficos categóricos")
        col_categorica = st.selectbox(
            "Selecciona la variable para el histograma:",
            options=variables_categoricas,
            index=0
        )
        
    if not lista_fechas:
        st.container("No se detectaron variables de fecha en este dataset.", border=True)
    else:
        grafica_temporal(df, lista_fechas)
    if not variables_numericas:
        st.container("No se detectaron variables numéricas en este dataset.", border=True)
    else:
        grafica_numerica(df, col_numerica, bins_numerica)
    if not variables_categoricas:
        st.container("No se detectaron variables categóricas en este dataset.", border=True)
    else:
        grafica_categorica(df, col_categorica)
    
    with st.container(horizontal=True, horizontal_alignment="right"):
        if st.button("Análisis de probablidades"):
            st.session_state["screen"] = 3
            st.rerun()
main()