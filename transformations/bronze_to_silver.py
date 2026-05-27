import pandas as pd

from validators import (
    validate_email,
    validate_nombre
)


df = pd.read_csv(
    "../streaming-ingestion/output_stream.csv"
)


print(
    "Columnas detectadas:"
)

print(df.columns)


# VALIDACIONES

df["correo_valido"] = df[
    "correo"
].apply(validate_email)


df["nombre_valido"] = df[
    "nombre"
].apply(validate_nombre)


print(df.head())

print(df.dtypes)


# ELIMINAR DUPLICADOS

df = df.drop_duplicates()


# ELIMINAR NULOS

df = df.dropna()


# CONVERTIR TIPOS

#df["id"] = df["id"].astype(int)


# EXPORTAR PARQUET

df.to_parquet(
    "output/output_stream.parquet",
    index=False
)


print(
    "Silver parquet generado"
)


print(
    f"Registros finales: {len(df)}"
)