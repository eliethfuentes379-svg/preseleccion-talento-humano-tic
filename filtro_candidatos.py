# Preselección de Talento Humano mediado por TIC
# Filtro de candidatos - Elieth Fuentes - SENA

candidatos = [
    {"nombre": "Ana Torres", "experiencia": 3, "estudios": "Tecnologo", "puntaje": 85},
    {"nombre": "Carlos Ruiz", "experiencia": 1, "estudios": "Bachiller", "puntaje": 60},
    {"nombre": "Maria Lopez", "experiencia": 5, "estudios": "Profesional", "puntaje": 92},
    {"nombre": "Juan Perez", "experiencia": 2, "estudios": "Tecnico", "puntaje": 70},
]

print("=== CANDIDATOS PRESELECCIONADOS ===")
for c in candidatos:
    if c["experiencia"] >= 2 and c["puntaje"] >= 70:
        print(f"APTO: {c['nombre']} - Exp: {c['experiencia']} años - Puntaje: {c['puntaje']}")
    else:
        print(f"NO APTO: {c['nombre']} - Puntaje: {c['puntaje']}")
