# Análisis del modelo de clasificación de vinos

## 1. ¿Qué accuracy obtuvo el modelo?
El modelo obtuvo un accuracy de 0.94, lo que indica que clasificó correctamente el 94% de los vinos del conjunto de prueba.

## 2. ¿Qué variable aparece en la raíz del árbol?
La variable que aparece en la raíz del árbol es `color_intensity`. Esto indica que fue la característica que mejor separó las clases en la primera decisión del modelo.

## 3. ¿El modelo parece confiable? Justifique
Sí, el modelo parece confiable, ya que obtuvo un rendimiento alto en el conjunto de prueba. Además, el reporte de clasificación muestra buenos valores de precision, recall y f1-score en las tres clases.

## 4. ¿Se observa overfitting o underfitting?
No se observa un overfitting fuerte, porque el árbol fue limitado con `max_depth=3`, lo que evita que memorice demasiado los datos. Tampoco parece haber underfitting, ya que el modelo logra un desempeño alto y distingue bien las clases.

## 5. ¿Qué otras variables parecen más relevantes?
Además de `color_intensity`, también parecen relevantes variables como `proline`, `flavanoids` y `ash`, ya que aparecen en nodos importantes del árbol y ayudan a seguir separando las clases.