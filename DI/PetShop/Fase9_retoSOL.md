

Estructura del proyecto
lib/
├── models/
│   └── mascota.dart
│
├── repositories/
│   └── mascota_repository.dart
│
├── database/
│   └── supabase_client.dart
│
└── main.dart

1. Modelo Mascota
class Mascota {
  int id;
  String nombre;
  String especie;
  int edad;
  double precio;
  bool disponible;

  Mascota(
    this.id,
    this.nombre,
    this.especie,
    this.edad,
    this.precio,
    this.disponible,
  );

  @override
  String toString() {
    return '''
ID: $id
Nombre: $nombre
Especie: $especie
Edad: $edad
Precio: $precio €
Disponible: $disponible
''';
  }
}

2. Configuración Supabase
import 'package:supabase/supabase.dart';

class DatabaseConfig {
  static const url =
      'TU_URL';

  static const anonKey =
      'TU_ANON_KEY';

  static final client =
      SupabaseClient(
        url,
        anonKey,
      );
}

3. Repository
import 'package:supabase/supabase.dart';
import '../models/mascota.dart';

class MascotaRepository {

  final SupabaseClient supabase;

  MascotaRepository(this.supabase);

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
        m['disponible'] ?? true,
      );
    }).toList();
  }

  Future<void> insertarMascota(
    Mascota mascota,
  ) async {

    await supabase
        .from('mascotas')
        .insert({
      'nombre': mascota.nombre,
      'especie': mascota.especie,
      'edad': mascota.edad,
      'precio': mascota.precio,
      'disponible': mascota.disponible,
    });
  }

  Future<void> actualizarPrecio(
    int id,
    double nuevoPrecio,
  ) async {

    await supabase
        .from('mascotas')
        .update({
      'precio': nuevoPrecio,
    })
        .eq('id', id);
  }

  Future<void> eliminarMascota(
    int id,
  ) async {

    await supabase
        .from('mascotas')
        .delete()
        .eq('id', id);
  }
}

4. Métodos para clientes y pedidos
Future<List<dynamic>> obtenerClientes(
  SupabaseClient supabase,
) async {

  return await supabase
      .from('clientes')
      .select();
}

Future<List<dynamic>> obtenerPedidos(
  SupabaseClient supabase,
) async {

  return await supabase
      .from('pedidos')
      .select();
}

5. Programa principal
import 'database/supabase_client.dart';
import 'models/mascota.dart';
import 'repositories/mascota_repository.dart';

Future<void> main() async {

  final repo =
      MascotaRepository(
        DatabaseConfig.client,
      );

  try {

    print(
      '===== INSERTAR ====='
    );

    await repo.insertarMascota(
      Mascota(
        0,
        'Rocky',
        'Perro',
        3,
        450,
        true,
      ),
    );

    print(
      'Mascota insertada'
    );

    print(
      '\n===== LISTAR ====='
    );

    final mascotas =
        await repo.obtenerTodas();

    for (final mascota
        in mascotas) {

      print(mascota);
    }

    print(
      '\n===== ACTUALIZAR ====='
    );

    await repo.actualizarPrecio(
      1,
      600,
    );

    print(
      'Precio actualizado'
    );

    print(
      '\n===== ELIMINAR ====='
    );

    await repo.eliminarMascota(1);

    print(
      'Mascota eliminada'
    );

  } catch (e) {

    print(
      'Error: $e'
    );
  }
}

### 6. Future.wait()

Cargar todo simultáneamente.

Future<void> cargarTodo() async {

  final supabase =
      DatabaseConfig.client;

  final resultados =
      await Future.wait([
    supabase
        .from('mascotas')
        .select(),

    supabase
        .from('clientes')
        .select(),

    supabase
        .from('pedidos')
        .select(),
  ]);

  final mascotas =
      resultados[0];

  final clientes =
      resultados[1];

  final pedidos =
      resultados[2];

  print(
    'Mascotas: ${mascotas.length}'
  );

  print(
    'Clientes: ${clientes.length}'
  );

  print(
    'Pedidos: ${pedidos.length}'
  );
}

### Salida esperada
===== INSERTAR =====
Mascota insertada

===== LISTAR =====
Toby
Luna
Nemo
Rocky

===== ACTUALIZAR =====
Precio actualizado

===== ELIMINAR =====
Mascota eliminada

Mascotas: 4
Clientes: 3
Pedidos: 2

