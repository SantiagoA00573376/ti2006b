# Tablero de auditoría en Power BI

## Ver la versión con datos cargados

Descarga [Atlas_FEMSA_Tablero.pbix](Atlas_FEMSA_Tablero.pbix) y ábrelo en Power BI Desktop. Incluye el corte académico y corresponde al diseño que se ve en el [video](../video/Atlas_FEMSA_Como_probar_el_tablero.mp4).

## Abrir y editar el tablero rediseñado

1. Descarga o clona el repositorio completo. En Windows es más cómodo guardarlo en una ruta corta, por ejemplo `C:\Atlas`.
2. Descomprime el [paquete de datos](../tablas/Datos_PowerBI_Atlas_FEMSA.zip) en una carpeta local. Asegúrate de que los siete CSV queden juntos.
3. Abre [Atlas_FEMSA_Tablero_Redisenado.pbip](redisenado/Atlas_FEMSA_Tablero_Redisenado.pbip) en Power BI Desktop.
4. En **Inicio → Transformar datos → Editar parámetros**, indica en `RutaTablasAtlas` la carpeta que contiene los CSV. Aplica el cambio y actualiza el informe.
5. Para comprobar la carga, abre **Panorama** y verifica **84,893 asientos** y **4,449 avisos** con todos los filtros abiertos. En **Prioridades** deben aparecer **1,032 casos** y **235 de prioridad alta**.

Power BI Desktop activa los botones con **Ctrl + clic**. En **Prioridades**, selecciona una fila antes de abrir **Ver asiento**.

## Variante para conectar a Databricks

El [proyecto con conexión al SQL Warehouse](databricks/Atlas_FEMSA_Databricks.pbip) usa los parámetros `HostDatabricks` y `RutaWarehouse`. Completa ambos con la información del warehouse al que tienes acceso y autentícate en Power BI. El modelo apunta a las tablas `workspace.femsa_atlas.atlas_sep2026_*`. Revisa la [guía del notebook](../etapa-2/implementacion/Databricks/FEMSA_Atlas_Guia.md) y el [flujo de conexión](../etapa-2/implementacion/FLUJO_EN_LAS_HERRAMIENTAS.md) para preparar las tablas.

La [guía funcional](../etapa-2/implementacion/Guia_Tablero_Atlas_FEMSA.md) explica qué pregunta responde cada página. El diseño editable aplica el enfoque de [Unslop, de Damir Sokolovsky](https://github.com/heydamir/unslop).
