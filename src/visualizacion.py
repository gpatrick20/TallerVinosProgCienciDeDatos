import matplotlib.pyplot as plt
from sklearn import tree

def visualizar_arbol(modelo, feature_names, class_names):
    plt.figure(figsize=(18, 10))
    tree.plot_tree(
        modelo,
        feature_names=feature_names,
        class_names=class_names,
        filled=True,
        rounded=True,
        fontsize=9,
        proportion=True
    )
    plt.title("Árbol de decisión - Clasificación de vinos")
    plt.show()

def obtener_variable_raiz(modelo, feature_names):
    indice_raiz = modelo.tree_.feature[0]
    if indice_raiz != -2:
        return feature_names[indice_raiz]
    return "No hay variable raíz"