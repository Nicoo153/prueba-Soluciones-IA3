# Clínica Vitalis · Observabilidad y trazabilidad del agente de IA (EP3)

Evaluación Parcial 3 · Ingeniería de Soluciones con IA (ISY1010) · Duoc UC.
Se instrumenta el agente **Vitalis AI** (LangChain + LangGraph + Gemini) con métricas de observabilidad,
se analizan sus trazas y se presenta un dashboard con recomendaciones de optimización.
Todos los datos son **ficticios** (simulación académica).

## Contenido

| Ruta | Descripción |
|---|---|
| `Vitalis_EP3_Observabilidad.ipynb` | Notebook principal (Colab): agente, `Observador`, 19 escenarios, métricas, análisis de logs, figuras, dashboard y exportación. |
| `vitalis_eval.py` | Criterios de evaluación (`evaluar()`), separados para probarlos sin LLM. |
| `tests/test_evaluar.py` | 6 pruebas unitarias deterministas de `evaluar()`. |
| `dashboard_streamlit.py` | Dashboard con filtros por categoría y fecha. |
| `celda_consistencia.py` | Celda para correr repeticiones y medir consistencia entre ejecuciones. |
| `evidencia/` | Trazas (`trazas_agente.jsonl`), bitácora (`eventos_agente.log`), figuras, `dashboard_vitalis.html` y salida de las pruebas. |
| `bocetos/` | Bocetos de diseño: arquitectura de observabilidad y layout del dashboard. |
| `docs/` | Informe técnico. |
| `requirements.txt` | Dependencias. |

## Cómo ejecutarlo

1. Abrir `Vitalis_EP3_Observabilidad.ipynb` en Google Colab.
2. Guardar la clave en **Secretos de Colab** con el nombre `GOOGLE_API_KEY` (no escribirla en el código ni subirla al repositorio).
3. Ejecutar el notebook de arriba abajo. El ejecutor es reanudable: si se agota la cuota diaria del modelo, se detiene y retoma donde quedó.
4. Para medir consistencia, ejecutar `celda_consistencia.py` como celda nueva (requiere al menos 2 repeticiones por escenario) y volver a correr las secciones de métricas, figuras y dashboard.

## Pruebas unitarias (sin API ni Colab)

```bash
python -m unittest discover -s tests -v
```

## Dashboard

- **Plotly estático:** abrir `evidencia/dashboard_vitalis.html` en el navegador.
- **Streamlit con filtros:**

```bash
pip install -r requirements.txt
streamlit run dashboard_streamlit.py   # lee evidencia/trazas_agente.jsonl o un .jsonl subido
```

## Métricas

Precisión, consistencia, frecuencia de errores (fatales y lógicos de herramienta), latencia (p50, p95, máx., con desglose
modelo / herramientas / otros) y uso de recursos (tokens, llamadas al modelo, RAM y CPU). Cada corrida se guarda como una
línea JSON en `trazas_agente.jsonl`.

## Limitaciones conocidas

Una repetición por escenario en la corrida base, ejecución secuencial de un solo usuario (sin prueba de concurrencia),
criterios de precisión basados en coincidencia de texto y modelo en plan gratuito con cuota diaria.

## Seguridad y privacidad

- Sin claves en el repositorio (`.gitignore` excluye `.env` y bases locales).
- Las trazas guardan hasta 1.500 caracteres de la respuesta del agente: en producción deben anonimizarse y tener plazo de retención.
