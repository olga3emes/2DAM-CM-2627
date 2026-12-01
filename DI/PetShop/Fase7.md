# Fase 7 - Generics en Dart

## Objetivo

En esta fase aprenderás a crear código reutilizable mediante Generics.

Los Generics permiten escribir una sola clase o función capaz de trabajar con diferentes tipos de datos manteniendo la seguridad de tipos.

Aprenderás:

- `<T>`
- Clases genéricas
- Métodos genéricos
- Restricciones de tipos
- Repositorios reutilizables
- Aplicación práctica con Mascotas, Clientes y Pedidos

---

# Escenario

Hasta ahora tenemos clases como:

```dart
Mascota
Cliente
Pedido
```

Podríamos crear un repositorio para cada una:

```dart
MascotaRepository
ClienteRepository
PedidoRepository
```

Pero gran parte del código sería idéntico.

Los Generics solucionan este problema.

---

# Paso 1. Primera clase genérica

```dart
class Caja<T> {
  T contenido;

  Caja(this.contenido);
}
```

Uso:

```dart
var cajaString = Caja<String>('Hola');
var cajaNumero = Caja<int>(10);
```

---

# Paso 2. Obtener el valor

```dart
class Caja<T> {
  T contenido;

  Caja(this.contenido);

  T obtener() {
    return contenido;
  }
}
```

Uso:

```dart
print(cajaString.obtener());
```

---

# Paso 3. Lista genérica

```dart
class Catalogo<T> {
  final List<T> elementos = [];

  void agregar(T elemento) {
    elementos.add(elemento);
  }
}
```

---

# Paso 4. Aplicarlo a Mascota

```dart
var catalogoMascotas = Catalogo<Mascota>();

catalogoMascotas.agregar(
  Mascota(1, 'Toby', 'Perro', 2, 500, true),
);
```

---

# Paso 5. Repositorio genérico

Crear:

```text
lib/repositories/repository.dart
```

```dart
class Repository<T> {
  final List<T> _items = [];

  void add(T item) {
    _items.add(item);
  }

  List<T> getAll() {
    return _items;
  }
}
```

---

# Paso 6. Utilizar el repositorio

```dart
final mascotasRepository =
    Repository<Mascota>();

final clientesRepository =
    Repository<Cliente>();
```

---

# Paso 7. Añadir elementos

```dart
mascotasRepository.add(
  Mascota(
    1,
    'Toby',
    'Perro',
    2,
    500,
    true,
  ),
);
```

---

# Paso 8. Recuperar datos

```dart
var mascotas =
    mascotasRepository.getAll();
```

---


# Paso 9. Métodos genéricos

```dart
T primero<T>(List<T> datos) {
  return datos.first;
}
```

Uso:

```dart
print(
  primero<String>(['A', 'B', 'C'])
);
```

---

# Paso 10. Múltiples tipos genéricos

```dart
class Par<K, V> {
  K clave;
  V valor;

  Par(this.clave, this.valor);
}
```

Uso:

```dart
var producto =
    Par<String, int>('Pienso', 50);
```

---

# Paso 11. Restricciones de tipo

```dart
abstract class Entidad {
  int id;

  Entidad(this.id);
}
```

```dart
class Repository<T extends Entidad> {
  final List<T> items = [];
}
```

Ahora solo se podrán almacenar entidades válidas.

---

# Paso 12. Entidades de la tienda

```dart
class Mascota extends Entidad {
  String nombre;

  Mascota(
    super.id,
    this.nombre,
  );
}
```

```dart
class Cliente extends Entidad {
  String nombre;

  Cliente(
    super.id,
    this.nombre,
  );
}
```

---

# Paso 13. Buscar por ID

```dart
T? findById(int id) {
  return items.where(
    (item) => item.id == id,
  ).firstOrNull;
}
```

Nota: en versiones sin `firstOrNull`, usar:

```dart
T? findById(int id) {
  try {
    return items.firstWhere(
      (item) => item.id == id,
    );
  } catch (_) {
    return null;
  }
}
```

---

# Paso 14. Caso práctico completo

```dart
final mascotasRepo =
    Repository<Mascota>();

final clientesRepo =
    Repository<Cliente>();

mascotasRepo.add(
  Mascota(1, 'Toby'),
);

clientesRepo.add(
  Cliente(1, 'Ana'),
);
```

Un único repositorio sirve para cualquier entidad.

---

# Ejercicio práctico

Crear un repositorio genérico que implemente:

```dart
add()
remove()
getAll()
findById()
```

Y utilizarlo con:

```dart
Mascota
Cliente
Pedido
```

---

# Mini proyecto

Implementa tres repositorios utilizando la misma clase genérica:

```dart
Repository<Mascota>
Repository<Cliente>
Repository<Pedido>
```

Añade varios objetos y muestra el contenido de cada repositorio.

---

# Conceptos aprendidos

| Concepto | Uso |
|-----------|------|
| T | Tipo genérico |
| Clase genérica | Repository<T> |
| Métodos genéricos | primero<T>() |
| Varios tipos | Par<K,V> |
| Restricciones | T extends Entidad |
| Reutilización | Un repositorio para todo |

---

# Reto final

Construye una solución completa con:

```dart
Entidad
Mascota
Cliente
Pedido
Repository<T>
```

Implementa:

```dart
add()
remove()
findById()
getAll()
```

Y demuestra que el mismo repositorio puede gestionar mascotas, clientes y pedidos sin duplicar código.


