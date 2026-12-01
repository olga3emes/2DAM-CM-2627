# Fase 8 - Generators en Dart

## Objetivo

En esta fase aprenderás a utilizar Generators para producir datos de forma eficiente sin cargar todos los elementos en memoria.

Aprenderás:

- Iterable
- Generator síncrono (`sync*`)
- Generator asíncrono (`async*`)
- `yield`
- `yield*`
- Streams
- Informes de la tienda de mascotas

---

# Escenario

La tienda dispone de cientos de mascotas, clientes y pedidos.

En lugar de generar listas completas, podemos producir los datos bajo demanda.

---

# Paso 1. ¿Qué es un Generator?

Un Generator devuelve elementos uno a uno.

```dart
Iterable<int> numeros() sync* {
  yield 1;
  yield 2;
  yield 3;
}
```

Uso:

```dart
for (final numero in numeros()) {
  print(numero);
}
```

Resultado:

```text
1
2
3
```

---

# Paso 2. Utilizar sync*

```dart
Iterable<String> categorias() sync* {
  yield 'Perro';
  yield 'Gato';
  yield 'Ave';
  yield 'Pez';
}
```

---

# Paso 3. Generator para el catálogo

```dart
Iterable<Mascota> generarCatalogo(
  List<Mascota> mascotas,
) sync* {
  for (final mascota in mascotas) {
    yield mascota;
  }
}
```

---

# Paso 4. Filtrar mascotas disponibles

```dart
Iterable<Mascota> disponibles(
  List<Mascota> mascotas,
) sync* {
  for (final mascota in mascotas) {
    if (mascota.disponible) {
      yield mascota;
    }
  }
}
```

---

# Paso 5. Utilizar yield*

Permite delegar en otro Generator.

```dart
Iterable<int> numeros() sync* {
  yield 1;
  yield 2;
}

Iterable<int> todos() sync* {
  yield 0;
  yield* numeros();
  yield 3;
}
```

---

# Paso 6. Informe de precios

```dart
Iterable<String> informePrecios(
  List<Mascota> mascotas,
) sync* {
  for (final mascota in mascotas) {
    yield '${mascota.nombre} - ${mascota.precio} €';
  }
}
```

---

# Paso 7. Generator asíncrono

```dart
Stream<String> eventos() async* {
  yield 'Inicio';

  await Future.delayed(
    Duration(seconds: 1),
  );

  yield 'Fin';
}
```

---

# Paso 8. Consumir un Stream

```dart
await for (
  final evento in eventos()
) {
  print(evento);
}
```

---
AQUÍ--------------------------

# Paso 9. Simular ventas en tiempo real

```dart
Stream<String> ventas() async* {
  yield 'Venta de Toby';

  await Future.delayed(
    Duration(seconds: 2),
  );

  yield 'Venta de Luna';

  await Future.delayed(
    Duration(seconds: 2),
  );

  yield 'Venta de Nemo';
}
```

---

# Paso 10. Procesar ventas

```dart
await for (
  final venta in ventas()
) {
  print(venta);
}
```

---

# Paso 11. Generador de pedidos

```dart
Iterable<Pedido> generarPedidos(
  List<Pedido> pedidos,
) sync* {
  for (final pedido in pedidos) {
    yield pedido;
  }
}
```

---

# Paso 12. Crear informes reutilizables

```dart
Iterable<String> resumenMascotas(
  List<Mascota> mascotas,
) sync* {
  for (final mascota in mascotas) {
    yield '${mascota.nombre} (${mascota.especie})';
  }
}
```

---

# Ejercicio práctico

Crear un Generator que muestre únicamente las mascotas con precio superior a:

```text
300 €
```

Utilizando:

```dart
sync*
yield
```

---

# Mini proyecto

Construir un sistema de informes:

```text
Informe de mascotas
Informe de clientes
Informe de pedidos
```

Cada informe deberá generarse mediante Generators.

---

# Conceptos aprendidos

| Concepto | Uso |
|-----------|------|
| Iterable | Secuencia de datos |
| sync* | Generator síncrono |
| async* | Generator asíncrono |
| yield | Emitir elemento |
| yield* | Delegar elementos |
| Stream | Flujo de eventos |
| await for | Consumir Streams |

---

# Reto final

Implementa:

```dart
catalogoCompleto()
mascotasDisponibles()
mascotasPremium()
ventasTiempoReal()
```

Donde:

- `catalogoCompleto()` devuelve todas las mascotas.
- `mascotasDisponibles()` devuelve las disponibles.
- `mascotasPremium()` devuelve las que cuestan más de 300 €.
- `ventasTiempoReal()` genera ventas mediante `async*`.

Muestra todos los resultados usando:

```dart
for
await for
```

