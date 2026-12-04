# Atlas · Reto financiero FEMSA

Proyecto del equipo Atlas para revisar registros contables. El flujo prepara el Excel académico, aplica reglas de revisión en Databricks y lleva a Power BI las prioridades, las relaciones entre cuentas, las señales de monto y el detalle del asiento.

## Material del equipo

| Material | Dónde está |
| --- | --- |
| Entendimiento del reto | [Reporte del socio formador](docs/01-entendimiento/Entendimiento_del_socio_formador.pdf) |
| Organización y arquitectura | [Actividad 2.13, Jira y diagrama editable](docs/02-organizacion/) · [Arquitectura técnica y controles](etapa-2/implementacion/ARQUITECTURA_Y_CONTROLES.md) |
| Exploración de datos | [Reporte y presentación del avance](docs/03-exploracion/) · [SQL, Python y evidencia](etapa-2/) |
| Modelo dimensional | [PDF](docs/Modelo_Dimensional_Reto_Financiero_FEMSA_Atlas.pdf) · [Diagrama editable](docs/Modelo_Dimensional_FEMSA_Atlas.drawio) |
| Databricks | [Notebook principal](etapa-2/implementacion/Databricks/FEMSA_Atlas_Auditoria.ipynb) · [Guía de ejecución y consultas](etapa-2/implementacion/Databricks/) |
| Grafos, IQR y reglas | [Investigación e implementación](etapa-2/implementacion/INVESTIGACION_GRAFO_IQR_FEMSA.md) · [Configuración R01–R05](etapa-2/implementacion/reglas_piloto.json) |
| Power BI | [Tablero editable, versión rediseñada](power-bi/redisenado/Atlas_FEMSA_Tablero_Redisenado.pbip) · [Archivo con datos cargados, versión anterior al rediseño](power-bi/Atlas_FEMSA_Tablero.pbix) · [Guía de Power BI](power-bi/README.md) |
| Tablas analíticas | [Paquete con las siete tablas](tablas/Datos_PowerBI_Atlas_FEMSA.zip) · [Diccionario y conteos](tablas/README.md) |
| Video | [Recorrido grabado en Power BI](video/Atlas_FEMSA_Como_probar_el_tablero.mp4) |

Si ya tienes el repositorio clonado, actualízalo con `git pull --ff-only`. Para abrir el tablero editable, conserva juntas las carpetas del informe y el modelo semántico de `power-bi/redisenado`. Las instrucciones para cargar los datos en tu computadora están en la [guía de Power BI](power-bi/README.md).

El recorrido muestra **Panorama → Prioridades → Detalle del asiento** y luego **Red de cuentas → Señales de monto**. Se grabó sobre el diseño anterior. Las mismas vistas y cifras están disponibles en el proyecto rediseñado.

## Preparación de registros contables

Flujo para preparar líneas de diario, incorporar catálogos y generar un reporte de calidad a partir de un libro Excel autorizado. El original se lee sin modificar y los resultados se guardan localmente.

## Ejecutar en Visual Studio Code

Abre la carpeta del proyecto y selecciona el intérprete de tu entorno de Python. En la terminal integrada de Windows, crea el entorno, instala las dependencias y ejecuta el programa con la ruta de tu libro.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py --entrada "ruta\al\libro-autorizado.xlsx"
```

El libro debe contener las hojas `Registros`, `Cat_Cuentas`, `Cat_Sociedades`, `Cat_TiposDoc` y `Cat_Usuarios`. Las claves de asociación son `txtAccNo`, `txtCia`, `txtDocType` y `txtUserId`, respectivamente. El programa comprueba las hojas y los encabezados mínimos antes de procesar los datos.

## Resultados locales

- `data/processed/registros_preparados.csv` conserva las columnas originales e incorpora fechas ISO y atributos de los catálogos.
- `reports/calidad_datos.json` registra el conteo de líneas y documentos, las claves repetidas, las fechas sin interpretar, los vacíos y las referencias sin catálogo.

La clave propuesta de un asiento combina sociedad, ejercicio y número de documento. La clave de línea añade `txtBatchNo`. Las repeticiones se reportan y quedan disponibles para revisión. El flujo actual prepara y perfila datos.

## Evolución del diseño de BI

El [diagrama inicial](docs/arquitectura_bi.drawio) consideraba PostgreSQL. El piloto que se llevó a las herramientas utiliza Databricks y tablas Delta para preparar el corte y Power BI para revisarlo. Las reglas R01 a R05 se prueban con las líneas de un mismo asiento. R06 y R07 requieren identificadores adicionales para enlazar documentos de activos o compras.

La cobertura de evaluación es **100 × asientos evaluados / asientos dentro del alcance para las mismas sociedades y el mismo periodo**. Un asiento se considera evaluado cuando se aplican todas las reglas que le corresponden en esa etapa. Los asientos dentro del alcance que quedan sin evaluar permanecen en el denominador y se reportan aparte con su motivo.

Los libros de origen se consultan en los materiales institucionales del reto. El repositorio del equipo reúne las salidas analíticas del corte académico. Las carpetas para archivos de origen y resultados locales están excluidas de Git.
