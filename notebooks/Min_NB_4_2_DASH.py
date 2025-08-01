# Maestría en Ciencia de Datos e Inteligencia Artificial
## Módulo: 09: Minería de Datos
### 2025
#Para correr el Dashboard
#streamlit run Min_NB_4_3.py

### *Msc Renzo Claure*

import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Dashboard Interactivo: Exploración del Dataset Iris")

#Cargar datos
iris = sns.load_dataset('iris')

#Selección de variable para visualizar el histograma
variable = st.selectbox("Selecciona la var. para el histograma:", options=iris.columns[:-1])

#Crear el histogramas
fig, ax = plt.subplots()
sns.histplot(iris[variable], bins=20, kde=True, ax=ax)
ax.set_title(f"Histograma de {variable}")
st.pyplot(fig)

#Para ejecutarlo
#python -m streamlit run .\Min_NB_4_2_DASH.py