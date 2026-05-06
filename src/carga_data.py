import pandas as pd
from sklearn.datasets import load_wine

def cargar_datos():
    wine = load_wine()

    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    df["target"] = wine.target

    print("Primeros registros:")
    print(df.head())
    print("\nNombres de variables:")
    print(df.columns.tolist())
    print("\nClases:")
    print(wine.target_names)
    print("\nCantidad de datos y variables:")
    print(df.shape)
    print("\nEstadísticas:")
    print(df.describe())

    X = df[wine.feature_names]
    y = df["target"]

    return X, y, wine.feature_names, wine.target_names