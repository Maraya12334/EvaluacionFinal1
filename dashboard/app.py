import os
import time
import duckdb
import dash
from dash import dcc, html, Input, Output, callback
import plotly.express as px

# --- Cargar datos desde DuckDB al iniciar la app ---
# read_only=True evita bloqueos si el pipeline corre en paralelo
DB_PATH = "data/transformed/superstore.duckdb"


def load_data(retries: int = 30, delay: float = 1.0):
    for attempt in range(retries):
        if os.path.exists(DB_PATH):
            con = duckdb.connect(DB_PATH, read_only=True)
            df = con.execute("SELECT * FROM analytics.fct_sales_summary").df()
            con.close()
            return df
        time.sleep(delay)
    raise FileNotFoundError(f"DuckDB file not found after waiting: {DB_PATH}")


df = load_data()

app = dash.Dash(__name__, title="Superstore Dashboard")

# --- Layout (diseño visual) del dashboard ---
app.layout = html.Div(style={"fontFamily": "sans-serif", "padding": "20px"}, children=[

    html.H2("📊 Superstore Sales Dashboard",
            style={"color": "#004F45"}),

    # Filtro por región
    html.Div([
        html.Label("Filtrar por Región:",
                   style={"fontWeight": "bold", "color": "#004F45"}),
        dcc.Dropdown(
            id="region-filter",
            options=[{"label": r, "value": r}
                     for r in sorted(df["region"].unique())],
            multi=True,
            placeholder="Todas las regiones..."
        )
    ], style={"width": "40%", "marginBottom": "20px"}),

    # KPIs: tres métricas clave en fila
    html.Div(id="kpi-row",
             style={"display": "flex", "gap": "20px",
                    "marginBottom": "20px"}),

    # Gráficos
    dcc.Graph(id="sales-chart"),
    dcc.Graph(id="profit-chart"),
])

# --- Callback: actualiza todo cuando cambia el filtro ---
# Dash ejecuta esta función automáticamente al cambiar el Dropdown
@callback(
    Output("kpi-row", "children"),
    Output("sales-chart", "figure"),
    Output("profit-chart", "figure"),
    Input("region-filter", "value")
)
def update_dashboard(regions):
    # Filtrar por región si se seleccionó alguna
    filtered = df if not regions else df[df["region"].isin(regions)]

    # KPIs calculados sobre los datos filtrados
    kpi_style = {"background": "#e1f5f2", "border": "1px solid #009C88",
                "borderRadius": "8px", "padding": "16px 24px",
                "textAlign": "center", "flex": "1"}
    kpis = [
        html.Div([html.H3(f"${filtered['total_sales'].sum():,.0f}",
                          style={"color":"#004F45"}),
                      html.P("Ventas Totales")], style=kpi_style),
        html.Div([html.H3(f"${filtered['total_profit'].sum():,.0f}",
                          style={"color":"#004F45"}),
                      html.P("Ganancia Total")], style=kpi_style),
        html.Div([html.H3(f"{int(filtered['order_count'].sum()):,}",
                          style={"color":"#004F45"}),
                      html.P("N° de Órdenes")], style=kpi_style),
    ]

    # Gráfico 1: ventas mensuales por categoría
    monthly = filtered.groupby(["month","category"])["total_sales"].sum().reset_index()
    sales_fig = px.bar(monthly, x="month", y="total_sales",
                       color="category",
                       title="Ventas Mensuales por Categoría",
                       labels={"total_sales":"USD", "month":"Mes"})

    # Gráfico 2: rentabilidad mensual total
    profit_m = filtered.groupby("month")["total_profit"].sum().reset_index()
    profit_fig = px.line(profit_m, x="month", y="total_profit",
                         title="Rentabilidad Mensual", markers=True,
                         labels={"total_profit":"USD", "month":"Mes"})

    return kpis, sales_fig, profit_fig

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)
