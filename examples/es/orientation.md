# Lecturas de sensores · Ejemplo ficticio

## §1 · Coordenada sobre un eje fijo

Cada fila de X es una observación. Las columnas contienen las lecturas de tres sensores en las mismas unidades. Ya se ha fijado el origen de referencia. Se pide obtener, para cada observación, una coordenada con signo en la dirección del vector columna unitario w.

```text
X = [[1, 2, 3],
     [4, 1, 2]]
w = [2, 1, 2]^T / 3
```

## §2 · Mi borrador

«Para la primera observación tomé la fila correspondiente y obtuve un escalar con un producto escalar. Para el conjunto usé w^T X. Mi compañera escribió w^T X^T. ¿Ambos métodos deberían dar el mismo vector columna? ¿Tengo que restar primero la media de cada columna?»
