from pathlib import Path
import pandas as pd


# =========================
# RUTAS
# =========================

INPUT_PATH = Path("data/input/transacciones_bancarias_dummy.csv")
OUTPUT_PATH = Path("data/output/transacciones_limpias.csv")


# =========================
# EXTRACCIÓN
# =========================

def leer_datos(INPUT_PATH):
    print(f"Leyendo el archivo {INPUT_PATH}")
    df = pd.read_csv(INPUT_PATH)
    return df 

# =========================
# VALIDACIÓN
# =========================

def validar_columnas(df):
 columnas_obligatorias = [
        "id_transaccion",
        "fecha_transaccion",
        "hora_transaccion",
        "cliente_id",
        "nombre_cliente",
        "tipo_cliente",
        "segmento_cliente",
        "tipo_cuenta",
        "region_cliente",
        "comuna_cliente",
        "canal",
        "medio_pago",
        "tipo_transaccion",
        "comercio",
        "rubro_comercio",
        "pais_comercio",
        "moneda",
        "monto",
        "estado_transaccion",
        "motivo_rechazo",
        "es_internacional",
        "es_sospechosa",
        "risk_score",
        "motivo_alerta",
 ]
    
 columnas_faltantes = []
    
 for columna in columnas_obligatorias:
    if columna not in df.columns:
        columnas_faltantes.append(columna)
        
    if columnas_faltantes:
        raise ValueError(f"Faltan columnas obligatorias: {columnas_faltantes}")

print("Validación de columnas completa")

def revisar_datos_iniciales(df):

    print("Vista general de la data:")
    print(df.head())

    print("Cantidad de filas y columnas:")
    print(df.shape())

    print("Cantidad de valores nulos por columna:")
    print(df.isna().sum())

    print("Cantidad de transacciones duplicadas:")
    print(df.duplicated().sum())

# =========================
# LIMPIEZA
# =========================

def limpiar_datos(df):
    df = df.copy()

    # TODO:
    # - convertir monto a numérico
    # - convertir risk_score a numérico
    # - normalizar estado_transaccion a minúscula
    # - normalizar moneda a mayúscula
    # - normalizar es_sospechosa a minúscula
    # - corregir valores como "SI" → "si"

    return df


# =========================
# TRANSFORMACIÓN
# =========================

def transformar_datos(df):
    df = df.copy()

    # TODO:
    # - crear columna es_aprobada
    # - crear columna es_rechazada
    # - crear columna nivel_riesgo
    # - crear columna mes_transaccion

    return df


# =========================
# MÉTRICAS
# =========================

def generar_metricas(df):
    metricas = {}

    # TODO:
    # Agregar métricas simples:
    # - total_transacciones
    # - total_clientes
    # - monto_total
    # - transacciones_sospechosas
    # - transacciones_aprobadas
    # - transacciones_rechazadas

    return metricas


# =========================
# CARGA
# =========================

def guardar_resultado(df, ruta_salida):
    # TODO:
    # - crear carpeta output si no existe
    # - guardar dataframe como CSV
    pass


# =========================
# PIPELINE PRINCIPAL
# =========================

def ejecutar_pipeline():
    print("Iniciando pipeline...")

    df = leer_datos(INPUT_PATH)

    validar_columnas(df)
    revisar_datos_iniciales(df)

    df_limpio = limpiar_datos(df)
    df_transformado = transformar_datos(df_limpio)

    metricas = generar_metricas(df_transformado)

    guardar_resultado(df_transformado, OUTPUT_PATH)

    print("Pipeline finalizado")
    print(metricas)


if __name__ == "__main__":
    ejecutar_pipeline()