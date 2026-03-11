import streamlit as st
from openai import OpenAI

def obtener_insights_probabilidad(tipo_analisis, metadata, resultados):
    """
    tipo_analisis: 'Bayes Simple' o 'Naive Bayes'
    metadata: Diccionario con nombres de columnas y opciones elegidas.
    resultados: Diccionario con los valores numéricos calculados.
    """
    try:
        client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
        
        # Construcción dinámica del contexto
        contexto_variables = "\n".join([f"- {k}: {v}" for k, v in metadata.items()])
        contexto_numerico = "\n".join([f"- {k} = {v:.4f}" for k, v in resultados.items()])
        
        prompt_final = f"""
        Estás analizando un dataset mediante {tipo_analisis}.
        
        CONTEXTO DE LAS VARIABLES:
        {contexto_variables}
        
        RESULTADOS DEL CÁLCULO:
        {contexto_numerico}
        
        DESCRIPCIÓN ESTADÍSTICA DEL DATASET (Referencia):
        {st.session_state['data'].describe().to_string()}
        
        TAREA:
        Explica de forma natural y formal qué significan estos resultados para este caso específico. 
        No te enfoques en la fórmula matemática, sino en la relación entre las variables. 
        Identifica si hay alguna probabilidad inusualmente alta o baja (anomalía) y qué nos dice 
        sobre la variable de análisis '{metadata.get('Variable Objetivo', 'la clase')}' 
        basado en la evidencia observada.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            max_tokens=600,
            messages=[
                {
                    "role": "system", 
                    "content": (
                        "Eres un experto en estadística. Responde de forma clara para no expertos. "
                        "Puedes usar LaTeX para denotar probabilidades (ej. $P(A|B)$) si es necesario "
                        "para mejorar la claridad, pero no para explicar el despeje de la fórmula."
                    )
                },
                {"role": "user", "content": prompt_final}
            ],
            temperature=0.7 # Un poco de creatividad para que el lenguaje sea "natural"
        )
        return response.choices[0].message.content
    except Exception as e:
        return None