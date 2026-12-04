# Tablas del corte académico

El [ZIP](Datos_PowerBI_Atlas_FEMSA.zip) contiene las exportaciones usadas en el tablero de Atlas. La muestra cubre enero a septiembre de 2026 y la revisión operativa se concentra en septiembre.

| Archivo | Filas | Qué representa una fila |
| --- | ---: | --- |
| `asientos.csv` | 84,893 | Un asiento contable |
| `lineas.csv` | 200,000 | Una línea del asiento |
| `evaluaciones.csv` | 424,465 | El resultado de una regla para un asiento |
| `cola_revision.csv` | 1,032 | Un asiento seleccionado para revisión |
| `contrapartes.csv` | 1,164 | Un asiento y una combinación de prefijo y familias |
| `relaciones.csv` | 53 | Una relación entre familias por sociedad y moneda |
| `senales_dashboard.csv` | 9,980 | Un asiento y una relación con sus señales de monto |

`asiento_id` enlaza el asiento con sus líneas, evaluaciones y motivos. Un asiento puede contribuir a varios vínculos del grafo. Los conteos de expedientes usan asientos distintos. El ZIP incluye un `LEEME.txt` para importar los archivos por separado.

El libro de origen se obtiene en los materiales institucionales del socio formador. Para abrir el proyecto del equipo con estas exportaciones, sigue la [guía de Power BI](../power-bi/README.md).
