


# Linear Model Client

Aplicación en **Streamlit** que consume un modelo alojado en Render usando **TensorFlow Serving**.

## 🚀 Cómo usar

1. Instala dependencias:
   ```
   pip install -r requirements.txt
   ```

2. Ejecuta la app:
   ```
   streamlit run linear_client.py
   ```

3. Ingresa valores separados por comas (por ejemplo: 0, 1, 2, 3)  
   y presiona **Predict**.

## 🌐 Endpoint

La app envía las peticiones a:  
https://linear-model-serving.onrender.com/v1/models/linear-model:predict

## 📦 Archivos principales

- linear_client.py → código de la app  
- requirements.txt → dependencias  
- .gitignore → archivos a excluir  