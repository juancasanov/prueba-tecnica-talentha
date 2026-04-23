import React from "react";
import PropTypes from "prop-types";

const SEMAFORO_COLORS = {
  critico: { bg: "#FFF1F2", text: "#7F1D1D" },
  alto: { bg: "#FFFBEB", text: "#B45309" },
  moderado: { bg: "#FEF9E7", text: "#D97706" },
  bajo: { bg: "#ECFDF5", text: "#059669" },
};

function TablaResumenIPRA({ resumen }) {
  return (
    <div
      style={{
        marginTop: "12px",
        borderRadius: "12px",
        backgroundColor: "#F9FAFB",
        fontSize: "14px",
      }}
    >
      <table
        width="100%"
        cellPadding="8"
        style={{
          borderCollapse: "collapse",
          backgroundColor: "white",
          borderRadius: "20px",
        }}
      >
        <thead style={{ backgroundColor: "#F3F4F6" }}>
          <tr>
            <th align="left">Dimensión</th>
            <th align="left">Score</th>
            <th align="left">Nivel</th>
            <th align="left">Peso</th>
            <th align="left">Plazo</th>
          </tr>
        </thead>

        <tbody>
          {resumen.map((dim) => {
            const colores = SEMAFORO_COLORS[dim.nivel];

            return (
              <tr key={dim.id} style={{ borderBottom: "1px solid #E5E7EB" }}>
                <td>{dim.nombre}</td>
                <td>{dim.score}</td>

                {/* NIVEL CON SEMÁFORO */}
                <td>
                  <span
                    style={{
                      backgroundColor: colores.bg,
                      color: colores.text,
                      padding: "4px 8px",
                      borderRadius: "8px",
                      fontSize: "12px",
                      fontWeight: "bold",
                    }}
                  >
                    {dim.nivel}
                  </span>
                </td>

                <td>{dim.peso}%</td>
                <td>{dim.plazo}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

TablaResumenIPRA.propTypes = {
  resumen: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.string.isRequired,
      nombre: PropTypes.string.isRequired,
      score: PropTypes.number.isRequired,
      peso: PropTypes.number.isRequired,
      nivel: PropTypes.oneOf(["critico", "alto", "moderado", "bajo"])
        .isRequired,
      plazo: PropTypes.string.isRequired,
      prioridad_orden: PropTypes.number.isRequired,
    }),
  ).isRequired,
};

export default TablaResumenIPRA;
