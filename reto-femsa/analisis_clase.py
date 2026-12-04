"""Preparación inicial de los registros del reto financiero.

Estructura por bloques para seguir el ejemplo de clase. El Excel original
se conserva intacto; la tabla resultante es un archivo CSV nuevo.
"""

# ============================================================
# 1. ARCHIVOS Y LIBRERÍAS
# ============================================================
from pathlib import Path

import pandas as pd

CARPETA_PROYECTO = Path(__file__).resolve().parent
ARCHIVO_EXCEL = CARPETA_PROYECTO / "data" / "raw" / "AnalisisDeRegistros_Datos.xlsx"
ARCHIVO_SALIDA = CARPETA_PROYECTO / "data" / "processed" / "registros_pandas.csv"


# ============================================================
# 2. FUNCIONES
# ============================================================
def cargar_datos(ruta):
    """Lee las hojas del Excel. Cada hoja es un DataFrame de pandas."""
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    # dtype="string" protege claves y ceros iniciales al leer el Excel.
    hojas = pd.read_excel(
        ruta,
        sheet_name=["Registros", "Cat_Cuentas", "Cat_Sociedades"],
        dtype="string",
        engine="openpyxl",
    )
    return hojas["Registros"], hojas["Cat_Cuentas"], hojas["Cat_Sociedades"]


def limpiar_datos(df):
    """Limpia una copia sin modificar los datos originales."""
    limpio = df.copy()

    # Conservar las fechas originales y agregar versiones interpretables.
    limpio["fecha_creacion"] = pd.to_datetime(
        limpio["txtGLcreate"], format="%Y%m%d", errors="coerce"
    )
    limpio["fecha_contable"] = pd.to_datetime(
        limpio["datGLdate"], format="%Y%m%d", errors="coerce"
    )

    # Conservar los importes originales y crear columnas numéricas nuevas.
    limpio["importe_original_numerico"] = pd.to_numeric(limpio["varAmt"], errors="coerce")
    limpio["importe_mxp_numerico"] = pd.to_numeric(limpio["valAmt_mxp"], errors="coerce")
    return limpio


def integrar_catalogos(df, cuentas, sociedades):
    """Añade el rubro de la cuenta y el país de la sociedad."""
    cuentas = cuentas[["txtAccNo", "Rubro", "Naturaleza"]].copy()
    sociedades = sociedades[["txtCia", "Sociedad", "Pais"]].copy()

    # many_to_one verifica que cada clave del catálogo sea única.
    resultado = df.merge(cuentas, on="txtAccNo", how="left", validate="many_to_one")
    resultado = resultado.merge(sociedades, on="txtCia", how="left", validate="many_to_one")
    return resultado


def revisar_calidad(df):
    """Muestra cifras básicas; no borra ni reemplaza valores faltantes."""
    clave = ["txtCia", "txtYear", "txtDocNo", "txtBatchNo"]
    print("\n--- REVISIÓN DE DATOS ---")
    print("Número de líneas:", len(df))
    print("Claves de línea repetidas:", int(df.duplicated(subset=clave).sum()))
    print("Fechas contables sin interpretar:", int(df["fecha_contable"].isna().sum()))
    print("Cuentas sin rubro:", int(df["Rubro"].isna().sum()))
    print("\nValores vacíos por columna:")
    print(df.isna().sum().to_string())


# ============================================================
# 3. PROGRAMA PRINCIPAL
# ============================================================
def main():
    print("Leyendo el archivo de FEMSA; esto puede tardar unos minutos...")
    df_original, catalogo_cuentas, catalogo_sociedades = cargar_datos(ARCHIVO_EXCEL)

    # pd.read_excel ya devuelve un DataFrame: no hace falta pd.DataFrame(df_original).
    print("\nPrimeros registros originales:")
    print(df_original.head().to_string(index=False))

    df_limpio = limpiar_datos(df_original)
    df_preparado = integrar_catalogos(df_limpio, catalogo_cuentas, catalogo_sociedades)
    revisar_calidad(df_preparado)

    ARCHIVO_SALIDA.parent.mkdir(parents=True, exist_ok=True)
    df_preparado.to_csv(ARCHIVO_SALIDA, index=False, encoding="utf-8-sig")
    print(f"\nTabla preparada guardada en: {ARCHIVO_SALIDA}")


# Solo ejecuta el programa cuando abrimos este archivo directamente.
if __name__ == "__main__":
    main()
