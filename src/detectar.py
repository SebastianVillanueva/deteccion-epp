# detectar.py
import os
from inference_sdk import InferenceHTTPClient
from dotenv import load_dotenv
from logica_cumplimiento import analizar_detecciones

load_dotenv()

CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=os.getenv("ROBOFLOW_API_KEY")
)

# Correr deteccion
result = CLIENT.infer("bus.jpg", model_id="ppe-construction-site/3")

# Analizar resultados
reporte = analizar_detecciones(result["predictions"])

# Mostrar reporte
print(f"Personas detectadas: {reporte['personas']}")
print(f"Infracciones: {reporte['infracciones']}")

if reporte["hay_infraccion"]:
    print("⚠️  ALERTA: Personal sin EPP completo")
else:
    print("✅  Todo el personal tiene EPP completo")