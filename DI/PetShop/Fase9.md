# Fase 9 - Asincronía con Future, Async y Await

## Objetivo

En esta fase conectarás tu aplicación PetShop con Supabase utilizando programación asíncrona.

Aprenderás:

- Future
- async
- await
- Manejo de errores
- Consultas a Supabase
- Inserciones
- Actualizaciones
- Eliminaciones
- Operaciones concurrentes

---

# Escenario

Hasta ahora los datos estaban en memoria.

A partir de esta fase trabajaremos con datos reales almacenados en Supabase.

---

# Paso 1. ¿Qué es un Future?

Un Future representa un valor que estará disponible más adelante.

```dart
Future<String> obtenerMensaje() async {
  return 'Hola';
}
```

Uso:

```dart
var mensaje = await obtenerMensaje();
print(mensaje);
```

---

# Paso 2. Simular una operación lenta

```dart
Future<void> cargarCatalogo() async {
  await Future.delayed(
    Duration(seconds: 2),
  );

  print('Catálogo cargado');
}
```

---

# Paso 3. Utilizar async y await

```dart
Future<void> main() async {
  await cargarCatalogo();
}
```

---

# Paso 4. Conectarse a Supabase

```dart
import 'package:supabase/supabase.dart';
```

```dart
final supabase = SupabaseClient(
  url,
  anonKey,
);
```

---

# Paso 5. Obtener mascotas

```dart
Future<List<dynamic>> obtenerMascotas() async {
  return await supabase
      .from('mascotas')
      .select();
}
```

Uso:

```dart
final mascotas = await obtenerMascotas();
print(mascotas);
```

---

# Paso 6. Insertar una mascota

```dart
Future<void> insertarMascota() async {
  await supabase
      .from('mascotas')
      .insert({
        'nombre': 'Rocky',
        'especie': 'Perro',
        'edad': 3,
        'precio': 450,
      });
}
```

---

# Paso 7. Actualizar una mascota

```dart
Future<void> actualizarPrecio() async {
  await supabase
      .from('mascotas')
      .update({
        'precio': 550,
      })
      .eq('id', 1);
}
```

---

# Paso 8. Eliminar una mascota

```dart
Future<void> eliminarMascota() async {
  await supabase
      .from('mascotas')
      .delete()
      .eq('id', 1);
}
```

---

# Paso 9. Manejo de errores

```dart
try {
  final mascotas =
      await obtenerMascotas();

  print(mascotas);
} catch (e) {
  print('Error: $e');
}
```

---

# Paso 10. Crear un Repository asíncrono

```dart
class MascotaRepository {
  final SupabaseClient supabase;

  MascotaRepository(this.supabase);

  Future<List<dynamic>> obtenerTodas() async {
    return await supabase
        .from('mascotas')
        .select();
  }
}
```

---

# Paso 11. Mapear resultados a objetos

```dart
Future<List<Mascota>> obtenerTodas() async {
  final datos = await supabase
      .from('mascotas')
      .select();

  return datos.map<Mascota>((m) {
    return Mascota(
      m['id'],
      m['nombre'],
      m['especie'],
      m['edad'],
      (m['precio'] as num).toDouble(),
      true,
    );
  }).toList();
}
```

---

# Paso 12. Future.wait()

Consultar varias tablas simultáneamente.

```dart
final resultados =
    await Future.wait([
      obtenerMascotas(),
      obtenerClientes(),
      obtenerPedidos(),
    ]);
```

---

# Paso 13. Crear pedidos

```dart
Future<void> crearPedido(
  int clienteId,
  int mascotaId,
) async {
  await supabase
      .from('pedidos')
      .insert({
        'cliente_id': clienteId,
        'mascota_id': mascotaId,
      });
}
```

---

# Paso 14. Caso práctico completo

```dart
Future<void> cargarDatos() async {
  final mascotas =
      await obtenerMascotas();

  print(
    'Mascotas: ${mascotas.length}',
  );
}
```

---

# Ejercicio práctico

Implementa los métodos:

```dart
crearMascota()
listarMascotas()
actualizarMascota()
eliminarMascota()
```

Utilizando Supabase.

---

# Mini proyecto

Crear un repositorio completo para Mascota:

```dart
MascotaRepository
```

Con:

```dart
create()
getAll()
update()
delete()
```

Todos los métodos deben devolver Future.

---

# Conceptos aprendidos

| Concepto | Uso |
|-----------|------|
| Future | Operaciones futuras |
| async | Método asíncrono |
| await | Esperar resultado |
| try/catch | Gestión de errores |
| Future.wait | Concurrencia |
| Supabase | Persistencia de datos |
| CRUD | Crear, leer, actualizar y borrar |

---

# Reto final

Construye un sistema completo que:

1. Obtenga mascotas desde Supabase.
2. Inserte nuevas mascotas.
3. Actualice precios.
4. Elimine mascotas.
5. Cargue mascotas, clientes y pedidos simultáneamente usando `Future.wait()`.
6. Muestre los resultados en consola.


