# Evidencia de la ejecución (corrida base: 19 y 22 de noviembre de 2026)

- `trazas_agente.jsonl`: una línea JSON por corrida (20 registros: 19 válidos y 1 error fatal por cuota diaria).
- `eventos_agente.log`: bitácora de eventos. Conserva solo la sesión del 22 de noviembre; las corridas del 19 de noviembre están únicamente en las trazas.
- `kpis.csv`, `metricas_por_categoria.csv`, `metricas_por_escenario.csv`: métricas calculadas desde las trazas.
- `dashboard_vitalis.html`: dashboard Plotly (necesita internet para cargar plotly.js). `captura_dashboard.png`: captura del mismo.
- `figuras/`: figuras 1 a 5.
- `pruebas_unitarias.txt`: salida de las 6 pruebas de `evaluar()`.

Limitación: una repetición por escenario, por lo que la consistencia entre ejecuciones no se calculó.
