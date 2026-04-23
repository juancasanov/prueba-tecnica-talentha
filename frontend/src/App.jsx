import React from "react";
import PlanIntervencion from "./PlanIntervencion";

function App() {
  // Mock exacto del output del backend (resultado de generar_plan_intervencion)
  const planIntervencionMock = {
    supervisor: "Sofia Moreno",
    ipra_global: 41.4,
    resumen: [
      {
        id: "D4",
        nombre: "Detención de Trabajos Inseguros (Stop Work)",
        score: 32.5,
        peso: 18,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 1,
      },
      {
        id: "D1",
        nombre: "Controles Críticos y Condiciones del Área",
        score: 36.4,
        peso: 16,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 2,
      },
      {
        id: "D3",
        nombre: "Cumplimiento y Exigencia de Reglas",
        score: 36.4,
        peso: 14,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 3,
      },
      {
        id: "D2",
        nombre: "Planeación y Arranque Seguro del Trabajo",
        score: 32.5,
        peso: 13,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 4,
      },
      {
        id: "D5",
        nombre: "Aprendizaje de Incidentes",
        score: 32.5,
        peso: 11,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 5,
      },
      {
        id: "D6",
        nombre: "Participación y Clima de Seguridad",
        score: 32.5,
        peso: 9,
        nivel: "critico",
        plazo: "0-15 dias",
        prioridad_orden: 6,
      },
      {
        id: "D7",
        nombre: "Liderazgo Visible y Coherente",
        score: 68.0,
        peso: 12,
        nivel: "alto",
        plazo: "15-30 dias",
        prioridad_orden: 7,
      },
      {
        id: "D8",
        nombre: "Gestión de Fatiga y Factores Humanos",
        score: 82.0,
        peso: 7,
        nivel: "moderado",
        plazo: "30-60 dias",
        prioridad_orden: 8,
      },
    ],
    planes: [
      {
        id: "D4",
        nivel: "critico",
        supervisor: [
          "Detener inmediatamente trabajos cuando se identifiquen condiciones o actos inseguros.",
          "Realizar charlas de refuerzo semanales sobre el uso efectivo del Stop Work.",
        ],
        jefe: [
          "Acompañar al supervisor en terreno para reforzar la autoridad del Stop Work.",
        ],
        sistema: [
          "Actualizar el procedimiento de Stop Work y socializarlo con todo el personal.",
        ],
        kpi:
          "Número de detenciones de trabajo reportadas · % de trabajos detenidos ante condiciones críticas",
      },
      {
        id: "D1",
        nivel: "critico",
        supervisor: [
          "Verificar diariamente la correcta implementación de controles críticos.",
        ],
        jefe: [
          "Programar inspecciones conjuntas focalizadas en controles críticos.",
        ],
        sistema: [
          "Actualizar la matriz de controles críticos según riesgos operacionales.",
        ],
        kpi:
          "Cumplimiento de controles críticos (%) · Número de desviaciones críticas detectadas",
      },
      {
        id: "D3",
        nivel: "critico",
        supervisor: [
          "Acción de intervención para D3 en nivel critico — supervisor",
        ],
        jefe: ["Acción de intervención para D3 en nivel critico — jefe"],
        sistema: [
          "Acción de intervención para D3 en nivel critico — sistema",
        ],
        kpi: "Indicadores de seguimiento definidos por la organización",
      },
      {
        id: "D2",
        nivel: "critico",
        supervisor: [
          "Acción de intervención para D2 en nivel critico — supervisor",
        ],
        jefe: ["Acción de intervención para D2 en nivel critico — jefe"],
        sistema: [
          "Acción de intervención para D2 en nivel critico — sistema",
        ],
        kpi: "Indicadores de seguimiento definidos por la organización",
      },
    ],
  };

  return (
    <div>
      <PlanIntervencion data={planIntervencionMock} />
    </div>
  );
}

export default App;