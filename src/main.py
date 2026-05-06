from carga_data import cargar_datos
from modelo import entrenar_modelo
from evaluacion import evaluar_modelo
from visualizacion import visualizar_arbol, obtener_variable_raiz

def main():
    X, y, feature_names, class_names = cargar_datos()

    modelo, X_train, X_test, y_train, y_test = entrenar_modelo(X, y)

    accuracy, y_pred = evaluar_modelo(modelo, X_test, y_test)

    variable_raiz = obtener_variable_raiz(modelo, feature_names)
    print("\nVariable raíz del árbol:", variable_raiz)

    visualizar_arbol(modelo, feature_names, class_names)

if __name__ == "__main__":
    main()