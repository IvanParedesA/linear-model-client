import streamlit as st
import requests
import numpy as np

url = 'https://linear-model-serving.onrender.com/v1/models/linear-model:predict'

def predict(values):
    x = np.array([[v] for v in values], dtype=np.float32)
    data = {'instances': x.tolist()}
    response = requests.post(url, json=data)
    return response


st.title('Linear Model Client - Iván Paredes')
st.markdown("**Fórmula del modelo (datos de entrenamiento):**")
st.latex(r"y = 3.14\,x + 2.71")

user_text = st.text_input('Valores (separados por coma):', '0, 1, 2, 3')
btnPredict = st.button('Predict')

if btnPredict:
    try:
        values = [float(s.strip()) for s in user_text.split(',') if s.strip() != '']
        if not values:
            st.warning("Ingresa al menos un número.")
        else:
            response = predict(values)
            if response.status_code == 200:
                st.subheader("Respuesta del servidor")
                st.json(response.json())
            else:
                st.error(f"Error {response.status_code}: {response.text}")
    except ValueError:
        st.error("Formato inválido. Ejemplo: 0, 1, 2, 3")
    except Exception as e:
        st.error(f"Ocurrió un error: {e}")


# --- Información sobre el modelo y despliegue ---
st.markdown("---")
st.markdown("###  Sobre el modelo")
st.write("""
La imagen se encuentra publicada en Docker Hub bajo el nombre:

ivanparedesa/linear-model-serving

Actualmente, el modelo está desplegado y sirviendo predicciones en **Render** en la siguiente URL:

[https://linear-model-serving.onrender.com/v1/models/linear-model:predict](https://linear-model-serving.onrender.com/v1/models/linear-model:predict)
""")