[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/3K813BSg)
[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=23928590)
# IEI095 Big Data — Superstore Sales Pipeline
## Instituto Santo Tomás, Sede Arica · 2026-1

Pipeline end-to-end con Modern Data Stack.

| Capa | Herramienta |
|---|---|
| Ingesta | Polars |
| Transformación | dbt Core + DuckDB |
| Orquestación | Prefect |
| Visualización | Plotly + Dash |

## Comandos

```bash
make build      # Construir el entorno (primera vez)
make verify     # Verificar que todo está instalado
make ingest     # Ejecutar ingesta
make pipeline   # Pipeline completo
make dashboard  # Levantar dashboard en localhost:8050
```

## Ejecución reproducible

El proyecto está pensado para levantarse con un solo comando:

```bash
docker compose up --build
```

Esto construye la imagen, ejecuta el flujo Prefect del servicio `pipeline` y expone el dashboard en `http://localhost:8050`.

## Modelo Multidimensional

- Fact table: `analytics.fct_sales_summary`
- Dimensiones:
  - `month` (fecha / dim_date)
  - `region` (geografía / dim_geography)
  - `category` (producto / dim_product)
- Medidas:
  - `total_sales` (ventas)
  - `total_profit` (utilidad)
  - `order_count` (cantidad de órdenes)
  - `total_units` (unidades vendidas)

El modelo se construye en dbt con `stg_orders` como staging model y `fct_sales_summary` como la tabla de hechos agregada por mes, región y categoría.

## Integrante(s)

- Nombre: Matias Nicolas Araya Vega 
- Sección: Jueves LAB
- Nombre: 
- Sección:

