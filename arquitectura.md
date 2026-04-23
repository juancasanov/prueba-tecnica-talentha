### Arquitectura de la solución

En una plataforma real, la lógica de generación del plan de intervención viviría en el backend (Django/Python) como parte de la capa de negocio. Expondría un endpoint REST del tipo `POST /api/ipra/plan-intervencion/`, ya que se trata de una operación de procesamiento y no de una simple consulta.

El endpoint recibiría en el body el nombre del supervisor y la lista de scores por dimensión, y generaría el plan de intervención ejecutando la función `generar_plan_intervencion`. La respuesta sería un JSON con el IPRA global, el resumen ordenado de dimensiones y los planes priorizados.

Este endpoint se llamaría cuando el usuario consulte el detalle de una evaluación o al generar el informe IPRA. El frontend en React consumiría la respuesta vía HTTP y la usaría directamente para renderizar el componente `PlanIntervencion`, sin recalcular lógica de negocio.

En base de datos se deben persistir los datos base (supervisor, evaluaciones, respuestas y scores). El plan de intervención no es necesario persistirlo, ya que es información derivada y determinística que puede regenerarse bajo demanda, evitando inconsistencias y manteniendo una única fuente de verdad.