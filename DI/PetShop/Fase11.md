# Fase 11 - Concurrencia e Isolates en Dart

## Objetivo

En esta fase aprenderás a ejecutar tareas pesadas sin bloquear la aplicación utilizando concurrencia e Isolates.

Aprenderás:

- Concurrencia
- Event Loop
- Future.wait()
- Isolates
- Isolate.run()
- ReceivePort
- SendPort
- Procesamiento paralelo

---

# Escenario

La tienda de mascotas ya puede:

- Gestionar mascotas
- Gestionar clientes
- Gestionar pedidos
- Utilizar Supabase
- Recibir eventos en tiempo real

Ahora necesitamos procesar grandes cantidades de datos sin que la aplicación se ralentice.

---

# Paso 1. ¿Qué es la concurrencia?

Dart utiliza un modelo basado en:

```text
Event Loop
```

Las tareas asíncronas se ejecutan sin bloquear el hilo principal.

---

# Paso 2. Future.wait()

Ejecutar varias operaciones simultáneamente.

```dart
final resultados = await Future.wait([
  obtenerMascotas(),
  obtenerClientes(),
  obtenerPedidos(),
]);
```

---

# Paso 3. Medir rendimiento

```dart
final inicio = DateTime.now();

await Future.wait([
  obtenerMascotas(),
  obtenerClientes(),
]);

final fin = DateTime.now();

print(fin.difference(inicio));
```

---

# Paso 4. ¿Qué es un Isolate?

Un Isolate es una unidad de ejecución independiente.

Cada Isolate:

- Tiene su propia memoria.
- Tiene su propio Event Loop.
- No comparte variables.

---

# Paso 5. Primer Isolate

```dart
import 'dart:isolate';

Future<void> main() async {
  final resultado = await Isolate.run(() {
    return 2 + 2;
  });

  print(resultado);
}
```

---

# Paso 6. Cálculo pesado

```dart
int calcularStockTotal(
  List<int> cantidades,
) {
  return cantidades.reduce(
    (a, b) => a + b,
  );
}
```

---

# Paso 7. Ejecutarlo en un Isolate

```dart
final total = await Isolate.run(
  () => calcularStockTotal([
    10,
    20,
    30,
    40,
  ]),
);
```

---

# Paso 8. Procesar grandes listas

```dart
final total = await Isolate.run(() {
  return List.generate(
    1000000,
    (i) => i,
  ).reduce((a, b) => a + b);
});
```

---

# Paso 9. ReceivePort

Permite recibir mensajes entre Isolates.

```dart
final receivePort = ReceivePort();
```

---

# Paso 10. Enviar mensajes

```dart
receivePort.listen((mensaje) {
  print(mensaje);
});
```

---

# Paso 11. Función para otro Isolate

```dart
void procesarStock(
  SendPort sendPort,
) {
  sendPort.send(
    'Stock calculado',
  );
}
```

---

# Paso 12. Lanzar Isolate manualmente

```dart
await Isolate.spawn(
  procesarStock,
  receivePort.sendPort,
);
```

---

# Paso 13. Estadísticas de ventas

```dart
double calcularMedia(
  List<double> ventas,
) {
  return ventas.reduce(
    (a, b) => a + b,
  ) /
      ventas.length;
}
```

---

# Paso 14. Procesamiento paralelo

```dart
final resultado =
    await Isolate.run(() {
  return calcularMedia([
    120,
    450,
    230,
    780,
  ]);
});
```

---

# Caso práctico

Calcular:

```text
Valor total del catálogo
Precio medio
Stock total
Pedidos del día
```

Utilizando Isolates para evitar bloqueos.

---

# Ejercicio práctico

Generar una lista de:

```text
1.000.000 mascotas ficticias
```

Y calcular:

```text
Precio medio
Precio máximo
Precio mínimo
```

Dentro de un Isolate.

---

# Mini proyecto

Crear un servicio de estadísticas:

```dart
EstadisticasService
```

Métodos:

```dart
calcularStockTotal()
calcularVentasTotales()
calcularPrecioMedio()
```

Todos ejecutados con Isolate.run().

---

# Conceptos aprendidos

| Concepto | Uso |
|-----------|------|
| Concurrencia | Varias tareas simultáneas |
| Future.wait | Paralelismo lógico |
| Isolate | Procesamiento independiente |
| Isolate.run | Tareas pesadas |
| SendPort | Envío de mensajes |
| ReceivePort | Recepción de mensajes |
| Spawn | Crear Isolates |

---

# Reto final

Construye un sistema de estadísticas para PetShop que:

1. Cargue mascotas, clientes y pedidos simultáneamente con Future.wait().
2. Calcule el valor total del catálogo en un Isolate.
3. Calcule la media de precios en otro Isolate.
4. Calcule el stock total en otro Isolate.
5. Muestre todos los resultados por consola.
6. Utilice ReceivePort y SendPort para enviar mensajes de progreso.
