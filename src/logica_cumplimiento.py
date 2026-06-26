# logica_cumplimiento.py
# Decide si hay infraccion basandose en las detecciones del modelo

def analizar_detecciones(predictions):
    # Clases que indican infraccion
    INFRACCIONES = ["NO-Hardhat", "NO-Safety Vest", "NO-Mask"]
    
    personas = 0
    infracciones_encontradas = []

    for pred in predictions:
        clase = pred["class"]
        confianza = pred["confidence"]

        # Contar personas
        if clase == "Person":
            personas += 1

        # Detectar infracciones con confianza mayor al 70%
        if clase in INFRACCIONES and confianza > 0.70:
            infracciones_encontradas.append(clase)

    return {
        "personas": personas,
        "infracciones": infracciones_encontradas,
        "hay_infraccion": len(infracciones_encontradas) > 0
    }