# Pegar como una celda NUEVA del notebook, después de la celda que define ejecutar_lote()
# y ANTES de la celda de métricas (la que llama a preparar() y consistencia()).
#
# Objetivo: tener >= 2 repeticiones de algunos escenarios para poder medir consistencia.
# Se usa un escenario por categoría (5 escenarios) para gastar poca cuota:
#   5 escenarios x 2 repeticiones nuevas = 10 corridas (~10-15 min con PAUSA_S=4).
# ejecutar_lote() es reanudable: salta las corridas ya registradas (rep 1) y solo corre las pendientes.

SUBCONJUNTO = [e for e in ESCENARIOS if e['id'] in ('R1', 'A1', 'M1', 'S1', 'B3')]
ejecutar_lote(SUBCONJUNTO, n_rep=3)

# Luego vuelve a ejecutar, en este orden: la celda de métricas (preparar/consistencia),
# el análisis de logs, las figuras, el dashboard y la exportación del paquete de evidencia.
# Si la cuota diaria se agota, el lote se detiene; vuelve a ejecutar esta celda más tarde.
