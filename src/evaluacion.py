from sklearn.metrics import accuracy_score, classification_report

def evaluar_modelo(modelo, X_test, y_test):
    y_pred = modelo.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print("Accuracy del modelo:", accuracy)
    print("\nReporte de clasificación:")
    print(classification_report(y_test, y_pred))

    return accuracy, y_pred