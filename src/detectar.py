# detectar.py
import os
from inference_sdk import InferenceHTTPClient
from dotenv import load_dotenv
from logica_cumplimiento import analizar_detecciones
from alerta_telegram import enviar_alerta

load_dotenv()

CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=os.getenv("ROBOFLOW_API_KEY")
)

# Correr deteccion
result = CLIENT.infer("bus.jpg", model_id="ppe-construction-site/3")

# Analizar resultados
reporte = analizar_detecciones(result["predictions"])

# Mostrar reporte en consola
print(f"Personas detectadas: {reporte['personas']}")
print(f"Infracciones: {reporte['infracciones']}")

# Enviar alerta si hay infraccion
if reporte["hay_infraccion"]:
    print("⚠️  ALERTA: Personal sin EPP completo")
    enviar_alerta("bus.jpg", reporte["infracciones"])
else:
    print("✅  Todo el personal tiene EPP completo")