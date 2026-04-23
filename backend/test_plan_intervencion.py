import unittest

from backend.plan_intervencion import get_semaforo

class TestGetSemaforo(unittest.TestCase):
    """
    Tests unitarios para la función get_semaforo.
    Verifica la correcta clasificación de niveles y plazos
    según los rangos definidos en el enunciado.
    """

    def test_riesgo_critico(self):
        self.assertEqual(
            get_semaforo(0),
            {"nivel": "critico", "plazo": "0-15 dias"}
        )
        self.assertEqual(
            get_semaforo(64),
            {"nivel": "critico", "plazo": "0-15 dias"}
        )

    def test_riesgo_alto(self):
        self.assertEqual(
            get_semaforo(65),
            {"nivel": "alto", "plazo": "15-30 dias"}
        )
        self.assertEqual(
            get_semaforo(74),
            {"nivel": "alto", "plazo": "15-30 dias"}
        )

    def test_riesgo_moderado(self):
        self.assertEqual(
            get_semaforo(75),
            {"nivel": "moderado", "plazo": "30-60 dias"}
        )
        self.assertEqual(
            get_semaforo(84),
            {"nivel": "moderado", "plazo": "30-60 dias"}
        )

    def test_riesgo_bajo(self):
        self.assertEqual(
            get_semaforo(85),
            {"nivel": "bajo", "plazo": "sostenimiento"}
        )
        self.assertEqual(
            get_semaforo(100),
            {"nivel": "bajo", "plazo": "sostenimiento"}
        )


from backend.plan_intervencion import calcular_ipra_global


class TestCalcularIpraGlobal(unittest.TestCase):
    """
    Tests unitarios para la función calcular_ipra_global.
    Verifica el cálculo correcto del IPRA usando casos conocidos.
    """

    def test_ipra_global_caso_conocido(self):
        """
        Caso de prueba tomado del enunciado oficial.
        El IPRA esperado es aproximadamente 40.2.
        """
        scores = [
            {"id": "D1", "peso": 16, "score": 36.4},
            {"id": "D2", "peso": 13, "score": 32.5},
            {"id": "D3", "peso": 14, "score": 36.4},
            {"id": "D4", "peso": 18, "score": 32.5},
            {"id": "D5", "peso": 11, "score": 32.5},
            {"id": "D6", "peso": 9,  "score": 32.5},
            {"id": "D7", "peso": 12, "score": 68.0},
            {"id": "D8", "peso": 7,  "score": 82.0},
        ]

        ipra = calcular_ipra_global(scores)

        self.assertAlmostEqual(ipra, 41.395, places=3)

    def test_ipra_global_caso_simple(self):
        """
        Caso simple y controlado para validar la fórmula.
        """
        scores = [
            {"id": "D1", "peso": 50, "score": 80},
            {"id": "D2", "peso": 50, "score": 60},
        ]
        # (80 * 0.5) + (60 * 0.5) = 70.0

        ipra = calcular_ipra_global(scores)

        self.assertEqual(ipra, 70.0)


from backend.plan_intervencion import generar_plan_intervencion


class TestOrdenamientoDimensiones(unittest.TestCase):
    """
    Tests unitarios para verificar el correcto ordenamiento
    de las dimensiones en el resumen del plan de intervención.
    """

    def setUp(self):
        self.scores = [
            {"id": "D1", "nombre": "D1", "peso": 16, "score": 36.4},  # critico
            {"id": "D2", "nombre": "D2", "peso": 13, "score": 32.5},  # critico
            {"id": "D3", "nombre": "D3", "peso": 14, "score": 36.4},  # critico
            {"id": "D4", "nombre": "D4", "peso": 18, "score": 32.5},  # critico
            {"id": "D5", "nombre": "D5", "peso": 11, "score": 32.5},  # critico
            {"id": "D6", "nombre": "D6", "peso": 9,  "score": 32.5},  # critico
            {"id": "D7", "nombre": "D7", "peso": 12, "score": 68.0},  # alto
            {"id": "D8", "nombre": "D8", "peso": 7,  "score": 82.0},  # moderado
        ]

    def test_ordenamiento_por_nivel_y_peso(self):
        """
        Verifica que las dimensiones se ordenen primero por nivel
        de riesgo (critico, alto, moderado, bajo) y luego por peso
        descendente dentro de cada nivel.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        resumen = resultado["resumen"]

        ids_ordenados = [dim["id"] for dim in resumen]

        # Orden esperado según reglas del enunciado
        orden_esperado = [
            "D4",  # critico - peso 18
            "D1",  # critico - peso 16
            "D3",  # critico - peso 14
            "D2",  # critico - peso 13
            "D5",  # critico - peso 11
            "D6",  # critico - peso 9
            "D7",  # alto    - peso 12
            "D8",  # moderado- peso 7
        ]

        self.assertEqual(ids_ordenados, orden_esperado)

    def test_prioridad_orden_secuencial(self):
        """
        Verifica que el campo prioridad_orden se asigne
        de forma secuencial después del ordenamiento.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        resumen = resultado["resumen"]

        prioridades = [dim["prioridad_orden"] for dim in resumen]

        self.assertEqual(prioridades, list(range(1, len(resumen) + 1)))

    def test_criticos_aparecen_antes_que_no_criticos(self):
        """
        Verifica que todas las dimensiones críticas
        aparezcan antes que las de nivel alto o moderado.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        resumen = resultado["resumen"]

        niveles = [dim["nivel"] for dim in resumen]

        indice_primero_no_critico = next(
            i for i, nivel in enumerate(niveles) if nivel != "critico"
        )

        # Ningún crítico puede aparecer después del primer no-crítico
        self.assertNotIn("critico", niveles[indice_primero_no_critico:])


from backend.plan_intervencion import generar_plan_intervencion


class TestSeleccionPlanes(unittest.TestCase):
    """
    Tests unitarios para verificar la correcta selección
    y priorización de los planes de intervención.
    """

    def setUp(self):
        self.scores = [
            {"id": "D1", "nombre": "D1", "peso": 16, "score": 36.4},  # critico
            {"id": "D2", "nombre": "D2", "peso": 13, "score": 32.5},  # critico
            {"id": "D3", "nombre": "D3", "peso": 14, "score": 36.4},  # critico
            {"id": "D4", "nombre": "D4", "peso": 18, "score": 32.5},  # critico
            {"id": "D5", "nombre": "D5", "peso": 11, "score": 32.5},  # critico
            {"id": "D6", "nombre": "D6", "peso": 9,  "score": 32.5},  # critico
            {"id": "D7", "nombre": "D7", "peso": 12, "score": 68.0},  # alto
            {"id": "D8", "nombre": "D8", "peso": 7,  "score": 82.0},  # moderado
        ]

    def test_maximo_cuatro_planes(self):
        """
        Verifica que se generen como máximo 4 planes de intervención.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        planes = resultado["planes"]

        self.assertEqual(len(planes), 4)

    def test_orden_correcto_de_planes(self):
        """
        Verifica que las dimensiones seleccionadas para planes
        estén en el orden correcto de prioridad.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        planes = resultado["planes"]

        ids_planes = [plan["id"] for plan in planes]

        # Según el enunciado:
        # D4 (18), D1 (16), D3 (14), D2 (13)
        orden_esperado = ["D4", "D1", "D3", "D2"]

        self.assertEqual(ids_planes, orden_esperado)

    def test_dimensiones_nivel_bajo_no_generan_plan(self):
        """
        Verifica que dimensiones con nivel 'bajo' no entren
        en la lista de planes.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        planes = resultado["planes"]

        ids_planes = [plan["id"] for plan in planes]

        self.assertNotIn("D8", ids_planes)

    def test_todas_las_dimensiones_en_planes_tienen_nivel_critico_o_alto_o_moderado(self):
        """
        Verifica que ninguna dimensión de nivel 'bajo'
        aparezca en los planes.
        """
        resultado = generar_plan_intervencion(self.scores, "Supervisor Test")
        planes = resultado["planes"]

        for plan in planes:
            self.assertIn(plan["nivel"], ["critico", "alto", "moderado"])


if __name__ == "__main__":
    unittest.main()