import React, { useMemo } from "react";
import TablaResumenIPRA from "./TablaResumenIPRA";

const SEMAFORO_COLORS = {
  critico: { bg: "#FFF1F2", text: "#7F1D1D" },
  alto: { bg: "#FFFBEB", text: "#B45309" },
  moderado: { bg: "#FEF9E7", text: "#D97706" },
  bajo: { bg: "#ECFDF5", text: "#059669" },
};

function PlanIntervencion({ data }) {
  const { supervisor, ipra_global, resumen, planes } = data;

  const nivelGlobal = useMemo(() => {
    if (ipra_global < 65) return "critico";
    if (ipra_global < 75) return "alto";
    if (ipra_global < 85) return "moderado";
    return "bajo";
  }, [ipra_global]);

  const coloresGlobal = SEMAFORO_COLORS[nivelGlobal];

  return (
    <div
      style={{
        padding: "24px",
        fontFamily: "Arial, sans-serif",
        maxWidth: "1000px",
        margin: "0 auto",
      }}
    >
      {/* TÍTULOS */}
      <h1 style={{ marginBottom: "15px" }}>Plan de Intervención IPRA</h1>
      <h3 style={{ marginTop: 0 }}>Supervisor: {supervisor}</h3>

      {/* IPRA GLOBAL */}
      <div
        style={{
          backgroundColor: coloresGlobal.bg,
          color: coloresGlobal.text,
          padding: "16px",
          borderRadius: "12px",
          margin: "24px 0",
        }}
      >
        <strong style={{ fontSize: "18px", marginBottom: "10px" }}>
          IPRA Global
        </strong>
        <div style={{ fontSize: "24px", fontWeight: "bold" }}>
          {ipra_global.toFixed(1)}{" "}
          <span style={{ fontSize: "14px", fontWeight: "normal" }}>
            ({nivelGlobal})
          </span>
        </div>
      </div>

      {/* RESUMEN */}
      <h2 style={{ marginBottom: "8px" }}>Resumen de Dimensiones</h2>
      <TablaResumenIPRA resumen={resumen} />

      {/* PLANES */}
      <h2 style={{ marginTop: "32px" }}>Planes de Intervención</h2>

      {planes.map((plan) => {
        const coloresNivel = SEMAFORO_COLORS[plan.nivel];

        return (
          <div
            key={plan.id}
            style={{
              backgroundColor: "#F9FAFB",
              borderRadius: "12px",
              padding: "20px",
              marginTop: "20px",
            }}
          >
            {/* ENCABEZADO DEL PLAN */}
            <h5 style={{ marginTop: 0 }}>
              {plan.id}
              <span
                style={{
                  marginLeft: "8px",
                  padding: "4px 8px",
                  backgroundColor: coloresNivel.bg,
                  color: coloresNivel.text,
                  borderRadius: "8px",
                  fontSize: "12px",
                }}
              >
                {plan.nivel}
              </span>
            </h5>

            {/* ACCIONES */}
            <div style={{ marginLeft: "12px" }}>
              <p>
                <strong>Para el supervisor</strong>
              </p>
              <ul>
                {plan.supervisor.map((accion, i) => (
                  <li key={i}>{accion}</li>
                ))}
              </ul>

              <p>
                <strong>Para el jefe directo</strong>
              </p>
              <ul>
                {plan.jefe.map((accion, i) => (
                  <li key={i}>{accion}</li>
                ))}
              </ul>

              <p>
                <strong>Para el sistema / organización</strong>
              </p>
              <ul>
                {plan.sistema.map((accion, i) => (
                  <li key={i}>{accion}</li>
                ))}
              </ul>

              {/* KPI */}
              <p style={{ marginTop: "12px", fontStyle: "italic" }}>
                KPI: {plan.kpi}
              </p>
            </div>
          </div>
        );
      })}
    </div>
  );
}

export default PlanIntervencion;
