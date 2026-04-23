"""
planes_contenido.py

Contiene los textos reales de los planes de intervención
únicamente para las combinaciones exigidas en la prueba.

Dimensiones con contenido real:
- D4 en nivel 'critico'
- D1 en nivel 'critico'
"""

PLANES_CONTENIDO = {
    "D4_critico": {
        "supervisor": [
            "Detener inmediatamente trabajos cuando se identifiquen condiciones o actos inseguros.",
            "Realizar charlas de refuerzo semanales sobre el uso efectivo del Stop Work.",
            "Registrar y reportar todas las detenciones de trabajo realizadas."
        ],
        "jefe": [
            "Acompañar al supervisor en terreno para reforzar la autoridad del Stop Work.",
            "Revisar semanalmente los registros de detenciones y retroalimentar al supervisor."
        ],
        "sistema": [
            "Actualizar el procedimiento de Stop Work y socializarlo con todo el personal.",
            "Incluir indicadores de uso del Stop Work en los reportes de gestión."
        ],
        "kpi": "Número de detenciones de trabajo reportadas · % de trabajos detenidos ante condiciones críticas"
    },

    "D1_critico": {
        "supervisor": [
            "Verificar diariamente en terreno la correcta implementación de controles críticos.",
            "Corregir de inmediato desviaciones detectadas en condiciones del área.",
            "Asegurar que el equipo conozca y aplique los controles críticos definidos."
        ],
        "jefe": [
            "Programar inspecciones conjuntas focalizadas en controles críticos.",
            "Asignar recursos para corregir brechas en infraestructura o equipos."
        ],
        "sistema": [
            "Actualizar la matriz de controles críticos según riesgos operacionales.",
            "Implementar auditorías periódicas sobre la efectividad de los controles."
        ],
        "kpi": "Cumplimiento de controles críticos (%) · Número de desviaciones críticas detectadas"
    }
}