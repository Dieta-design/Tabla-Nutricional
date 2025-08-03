
import streamlit as st
import pandas as pd

# Cargar los datos desde el archivo CSV
@st.cache_data
def load_data():
    return pd.read_csv("datos_nutricionales.csv")

df = load_data()

st.title("Calculadora Nutricional Interactiva")
st.write("Selecciona alimentos y cantidades para calcular los valores nutricionales totales.")

# Inicializar lista de alimentos seleccionados en la sesión
if "seleccionados" not in st.session_state:
    st.session_state.seleccionados = []

# Selección de alimento y cantidad
tipo = st.selectbox("Selecciona un alimento:", df["Alimento"].unique())
cantidad = st.number_input("Cantidad en gramos:", min_value=1, max_value=1000, value=100, step=10)

# Botón para agregar alimento a la lista
if st.button("Agregar alimento"):
    fila = df[df["Alimento"] == tipo].iloc[0]
    factor = cantidad / 100
    alimento = {
        "Alimento": tipo,
        "Cantidad (g)": cantidad,
        "Proteínas (g)": round(fila["Prote"] * factor, 2),
        "Grasas (g)": round(fila["Grasa"] * factor, 2),
        "Carbohidratos (g)": round(fila["Carbo"] * factor, 2),
        "Calorías (kcal)": round(fila["Calorí"] * factor, 2)
    }
    st.session_state.seleccionados.append(alimento)

# Mostrar la lista acumulada de alimentos y los totales
if st.session_state.seleccionados:
    st.subheader("Lista de alimentos seleccionados")
    df_seleccionados = pd.DataFrame(st.session_state.seleccionados)
    st.dataframe(df_seleccionados, use_container_width=True)

    st.subheader("Totales nutricionales")
    totales = df_seleccionados.drop(columns=["Alimento", "Cantidad (g)"]).sum()
    st.write(totales)

    if st.button("Reiniciar lista"):
        st.session_state.seleccionados = []
        st.experimental_rerun()
else:
    st.info("Agrega alimentos a la lista para ver el resumen nutricional.")
