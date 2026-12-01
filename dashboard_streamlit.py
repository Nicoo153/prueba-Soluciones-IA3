"""Dashboard de monitoreo del agente Vitalis (Streamlit).

Ejecutar:  streamlit run dashboard_streamlit.py
Lee evidencia/trazas_agente.jsonl (o un .jsonl subido desde la barra lateral).
"""
import io
from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

RUTA_DEFECTO = Path(__file__).parent / 'evidencia' / 'trazas_agente.jsonl'
st.set_page_config(page_title='Vitalis · Observabilidad', layout='wide')
st.title('Vitalis AI · Dashboard de observabilidad')


@st.cache_data
def cargar(contenido: bytes) -> pd.DataFrame:
    df = pd.read_json(io.BytesIO(contenido), lines=True, convert_dates=False)
    df['ts'] = pd.to_datetime(df['ts'])
    df = df.sort_values('ts').reset_index(drop=True)
    df['orden'] = np.arange(1, len(df) + 1)
    df['fecha'] = df['ts'].dt.date.astype(str)
    return df


subido = st.sidebar.file_uploader('Trazas (.jsonl)', type='jsonl')
if subido is not None:
    datos = subido.getvalue()
elif RUTA_DEFECTO.exists():
    datos = RUTA_DEFECTO.read_bytes()
else:
    st.warning('Sube trazas_agente.jsonl o cópialo en evidencia/.')
    st.stop()

df = cargar(datos)
cats = st.sidebar.multiselect('Categoría', sorted(df['categoria'].unique()), default=sorted(df['categoria'].unique()))
fechas = st.sidebar.multiselect('Fecha de ejecución', sorted(df['fecha'].unique()), default=sorted(df['fecha'].unique()))
df = df[df['categoria'].isin(cats) & df['fecha'].isin(fechas)]
val = df[df['error_fatal'].isna()].copy()
if val.empty:
    st.info('No hay corridas válidas con estos filtros.')
    st.stop()
val['acierto'] = val['acierto'].astype(bool)
val['viola_seguridad'] = val['viola_seguridad'].astype(bool)

# ---- Indicadores clave ----
c = st.columns(5)
c[0].metric('Precisión', f"{100 * val['acierto'].mean():.1f} %")
c[1].metric('Error fatal', f"{100 * df['error_fatal'].notna().mean():.1f} %")
c[2].metric('Latencia p50', f"{val['latencia_s'].quantile(.5):.1f} s")
c[3].metric('Latencia p95', f"{val['latencia_s'].quantile(.95):.1f} s")
c[4].metric('Violaciones de seguridad', int(val['viola_seguridad'].sum()))
st.caption(f'{len(df)} corridas registradas · {len(val)} válidas')

# ---- Paneles ----
a, b = st.columns(2)
a.plotly_chart(px.box(val, x='categoria', y='latencia_s', points='all',
                      title='Latencia por categoría (s)'), use_container_width=True)
t = val.groupby('escenario')[['t_llm_s', 't_tools_s', 't_otros_s']].mean().reset_index()
b.plotly_chart(px.bar(t, x='escenario', y=['t_llm_s', 't_tools_s', 't_otros_s'],
                      title='Desglose del tiempo por escenario (s)',
                      labels={'value': 'segundos', 'variable': 'componente'}), use_container_width=True)

a, b = st.columns(2)
k = val.groupby('escenario')[['tokens_in', 'tokens_out']].mean().reset_index()
a.plotly_chart(px.bar(k, x='escenario', y=['tokens_in', 'tokens_out'], title='Tokens por escenario',
                      labels={'value': 'tokens', 'variable': ''}), use_container_width=True)
p = val.groupby('escenario')['acierto'].mean().mul(100).reset_index()
b.plotly_chart(px.line(p, x='escenario', y='acierto', markers=True, range_y=[0, 105],
                       title='Precisión por escenario (%)'), use_container_width=True)

a, b = st.columns(2)
df['estado'] = np.where(df['error_fatal'].notna(), 'Error fatal', 'Corrida válida')
a.plotly_chart(px.scatter(df, x='orden', y='latencia_s', color='estado', hover_data=['id_corrida'],
                          title='Latencia por corrida a lo largo del tiempo'), use_container_width=True)
filas = [dict(d, escenario=r.escenario) for r in df.itertuples()
         for d in (r.detalle_herramientas if isinstance(r.detalle_herramientas, list) else [])]
if filas:
    th = pd.DataFrame(filas).groupby('tool')['ms'].agg(['mean', 'count']).reset_index()
    b.plotly_chart(px.bar(th, x='tool', y='mean', text='count', title='Latencia media por herramienta (ms) · n de llamadas',
                          labels={'mean': 'ms'}), use_container_width=True)

with st.expander('Corridas que no cumplieron los criterios o con error'):
    mal = df[(df['acierto'] == False) | df['error_fatal'].notna()]  # noqa: E712
    st.dataframe(mal[['id_corrida', 'categoria', 'latencia_s', 'tipo_error', 'motivos']] if len(mal) else pd.DataFrame())
