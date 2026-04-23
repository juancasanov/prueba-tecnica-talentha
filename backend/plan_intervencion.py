"""
plan_intervencion.py

Contiene la lógica principal para generar el plan de intervención IPRA:
- Clasificación de semáforo por score
- Cálculo del IPRA global
- Ordenamiento de dimensiones por prioridad
- Selección y construcción de planes de intervención

"""

from typing import List, Dict, Any

# -------------------------------------------------------------------
# 1. Clasificación de semáforo
# -------------------------------------------------------------------

def get_semaforo(score: float) -> Dict[str, str]:
    """
    Retorna el nivel de riesgo y el plazo de intervención según el score.

    Rangos:
    - 0 - 64   -> critico
    - 65 - 74  -> alto
    - 75 - 84  -> moderado
    - >= 85    -> bajo
    """
    if score < 65:
        return {"nivel": "critico", "plazo": "0-15 dias"}
    elif score < 75:
        return {"nivel": "alto", "plazo": "15-30 dias"}
    elif score < 85:
        return {"nivel": "moderado", "plazo": "30-60 dias"}
    else:
        return {"nivel": "bajo", "plazo": "sostenimiento"}


# -------------------------------------------------------------------
# 2. Cálculo del IPRA global
# -------------------------------------------------------------------

def calcular_ipra_global(scores: List[Dict[str, Any]]) -> float:
    """
    Calcula el IPRA global como la suma de (score * peso / 100)
    para todas las dimensiones.
    """
    ipra_total = 0.0
    for dim in scores:
        ipra_total += dim["score"] * (dim["peso"] / 100)
    return ipra_total

# -------------------------------------------------------------------
# 3. Función principal
# -------------------------------------------------------------------

def generar_plan_intervencion(
    scores: List[Dict[str, Any]],
    nombre_supervisor: str
) -> Dict[str, Any]:
    """
    Genera el plan de intervención completo del IPRA para un supervisor.

    Retorna un diccionario con:
    - supervisor
    - ipra_global
    - resumen (todas las dimensiones ordenadas por prioridad)
    - planes (máx. 4 dimensiones con acciones)
    """

    # ---------------------------------------------------------------
    # Enriquecer dimensiones con nivel y plazo
    # ---------------------------------------------------------------

    dimensiones = []

    for dim in scores:
        semaforo = get_semaforo(dim["score"])
        dimensiones.append({
            "id": dim["id"],
            "nombre": dim["nombre"],
            "score": dim["score"],
            "peso": dim["peso"],
            "nivel": semaforo["nivel"],
            "plazo": semaforo["plazo"],
        })

    # ---------------------------------------------------------------
    # Definir prioridad de niveles
    # ---------------------------------------------------------------

    prioridad_nivel = {
        "critico": 1,
        "alto": 2,
        "moderado": 3,
        "bajo": 4,
    }

    # ---------------------------------------------------------------
    # Ordenar dimensiones por prioridad
    # ---------------------------------------------------------------

    dimensiones_ordenadas = sorted(
        dimensiones,
        key=lambda d: (prioridad_nivel[d["nivel"]], -d["peso"])
    )

    # Asignar prioridad_orden
    for index, dim in enumerate(dimensiones_ordenadas, start=1):
        dim["prioridad_orden"] = index

    # ---------------------------------------------------------------
    # Selección de dimensiones que generan planes
    # ---------------------------------------------------------------

    dimensiones_plan = [
        d for d in dimensiones_ordenadas
        if d["nivel"] != "bajo"
    ]

    dimensiones_plan = dimensiones_plan[:4]

    # ---------------------------------------------------------------
    # Construcción de planes de intervención
    # ---------------------------------------------------------------

    from backend.planes_contenido import PLANES_CONTENIDO

    planes = []

    for dim in dimensiones_plan:
        clave = f"{dim['id']}_{dim['nivel']}"

        contenido = PLANES_CONTENIDO.get(clave)

        if contenido:
            plan = {
                "id": dim["id"],
                "nivel": dim["nivel"],
                "supervisor": contenido["supervisor"],
                "jefe": contenido["jefe"],
                "sistema": contenido["sistema"],
                "kpi": contenido["kpi"],
            }
        else:
            plan = {
                "id": dim["id"],
                "nivel": dim["nivel"],
                "supervisor": [
                    f"Acción de intervención para {dim['id']} en nivel {dim['nivel']} — supervisor"
                ],
                "jefe": [
                    f"Acción de intervención para {dim['id']} en nivel {dim['nivel']} — jefe"
                ],
                "sistema": [
                    f"Acción de intervención para {dim['id']} en nivel {dim['nivel']} — sistema"
                ],
                "kpi": "Indicadores de seguimiento definidos por la organización",
            }

        planes.append(plan)

    # ---------------------------------------------------------------
    # Construcción del resultado final
    # ---------------------------------------------------------------
    
    resultado = {
        "supervisor": nombre_supervisor,
        "ipra_global": calcular_ipra_global(scores),
        "resumen": dimensiones_ordenadas,
        "planes": planes,
    }

    return resultado