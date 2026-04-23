# Ejecución del Proyecto

Este repositorio contiene una implementación backend en Python y un frontend en React para la generación y visualización del plan de intervención IPRA.

---

## Backend (Python)

El backend implementa la lógica de negocio para generar el plan de intervención y cuenta con pruebas unitarias.

### Requisitos
- Python 3.8 o superior

### ▶ Ejecutar pruebas unitarias

Desde la raíz del proyecto:

```bash
python -m unittest backend/test_plan_intervencion.py
```

## Frontend (React)

Este frontend está construido con **React y Vite** y tiene como objetivo visualizar el resultado del plan de intervención IPRA generado por el backend.

La aplicación utiliza un **JSON mock** que replica el output real del backend para facilitar la ejecución y revisión sin necesidad de un backend en funcionamiento.

### Requisitos

- Node.js **16 o superior**
- npm

### ▶ Ejecutar

Desde la raíz del proyecto:

```bash
cd frontend

npm install

npm run dev
```
Ve al navegador

```bash
http://localhost:5173
```