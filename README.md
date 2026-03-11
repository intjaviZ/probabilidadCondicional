# Aplicación de Análisis probabilistico variable y multivariable con Streamlit

Esta aplicación web está desarrollada con **Streamlit** y permite ejecutar análisis interactivos directamente desde el navegador.

El proyecto está diseñado para ejecutarse localmente utilizando un **entorno virtual de Python** para aislar las dependencias.

---

## Requisitos

Antes de comenzar asegúrate de tener instalado:

* **Python 3.9 o superior**
* **pip** (gestor de paquetes de Python)
* **Git** (opcional pero recomendado)

Puedes verificar tu versión de Python con:

```bash
python --version
```

---

# Instalación del proyecto

### 1. Clonar el repositorio

```bash
git clone https://github.com/intjaviZ/probabilidadCondicional.git
cd probabilidadCondicional
```

---

# 🐍 Crear un entorno virtual

Se recomienda usar un **entorno virtual (`venv`)** para evitar conflictos con otras librerías de Python.

## Windows

```bash
python -m venv venv
```

Activar entorno virtual:

```bash
venv\Scripts\activate
```

---

## Linux

```bash
python3 -m venv venv
```

Activar entorno virtual:

```bash
source venv/bin/activate
```

---

## macOS

```bash
python3 -m venv venv
```

Activar entorno virtual:

```bash
source venv/bin/activate
```

---

# 📥 Instalar dependencias

Una vez activado el entorno virtual, instala las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

---

# ▶️ Ejecutar la aplicación

Para iniciar la aplicación de Streamlit ejecuta:

```bash
streamlit run app.py
```

Después de esto, la aplicación se abrirá automáticamente en tu navegador en:

```
http://localhost:8501
```

# 📂 Estructura del proyecto

```
probabilidad/
│
├── app.py
├── README.md
├── .gitignore
│
├── screens/
│
├── datasets/
└── venv/ (no se sube a GitHub)
```

---

# 🛠 Tecnologías utilizadas

* **Python**
* **Streamlit**
* **Plotly / Pandas**
* **python-dotenv**

---

# 📄 Licencia

Este proyecto se distribuye bajo la licencia MIT.