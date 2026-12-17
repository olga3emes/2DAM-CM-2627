


Estructura de pruebas
test/
├── descuentos_test.dart
├── iva_test.dart
├── repository_test.dart
├── extensions_test.dart
├── estadisticas_service_test.dart
└── excepciones_test.dart

1. Tests de descuentos
Archivo
test/descuentos_test.dart

import 'package:test/test.dart';

double aplicarDescuento(
  double precio,
  double porcentaje,
) {
  return precio - (precio * porcentaje);
}

void main() {

  group('Descuentos', () {

    test('10%', () {
      expect(
        aplicarDescuento(100, 0.10),
        90,
      );
    });

    test('20%', () {
      expect(
        aplicarDescuento(100, 0.20),
        80,
      );
    });

    test('Sin descuento', () {
      expect(
        aplicarDescuento(100, 0),
        100,
      );
    });
  });
}

2. Tests de IVA
Archivo
test/iva_test.dart

import 'package:test/test.dart';

double calcularIVA(
  double precio,
) {
  return precio * 1.21;
}

void main() {

  group('IVA', () {

    test('100€', () {
      expect(
        calcularIVA(100),
        121,
      );
    });

    test('200€', () {
      expect(
        calcularIVA(200),
        242,
      );
    });

    test('0€', () {
      expect(
        calcularIVA(0),
        0,
      );
    });
  });
}

3. Repository
Implementación
class Repository<T extends Entidad> {

  final List<T> _items = [];

  void add(T item) {
    _items.add(item);
  }

  List<T> getAll() {
    return _items;
  }

  T? findById(int id) {

    try {
      return _items.firstWhere(
        (e) => e.id == id,
      );
    } catch (_) {
      return null;
    }
  }

  void remove(int id) {
    _items.removeWhere(
      (e) => e.id == id,
    );
  }
}

Test Repository
import 'package:test/test.dart';

class Entidad {
  int id;
  Entidad(this.id);
}

class Mascota extends Entidad {
  String nombre;

  Mascota(
    super.id,
    this.nombre,
  );
}

void main() {

  group('Repository', () {

    late Repository<Mascota> repo;

    setUp(() {
      repo = Repository<Mascota>();
    });

    test('Añadir elemento', () {

      repo.add(
        Mascota(1, 'Toby'),
      );

      expect(
        repo.getAll().length,
        1,
      );
    });

    test('Buscar por ID', () {

      repo.add(
        Mascota(1, 'Toby'),
      );

      expect(
        repo.findById(1)?.nombre,
        'Toby',
      );
    });

    test('Eliminar elemento', () {

      repo.add(
        Mascota(1, 'Toby'),
      );

      repo.remove(1);

      expect(
        repo.getAll().isEmpty,
        true,
      );
    });
  });
}

4. Tests de Extensions
Extension
extension PrecioExtension on double {

  String toEuro() {
    return '${toStringAsFixed(2)} €';
  }
}

Test
import 'package:test/test.dart';

void main() {

  group('Extensions', () {

    test('Conversión euro', () {

      expect(
        25.5.toEuro(),
        '25.50 €',
      );
    });

    test('Conversión entero', () {

      expect(
        100.0.toEuro(),
        '100.00 €',
      );
    });
  });
}

5. EstadisticasService
Servicio
import 'dart:isolate';

class Mascota {

  final double precio;

  Mascota(this.precio);
}

class EstadisticasService {

  Future<double> valorCatalogo(
    List<Mascota> mascotas,
  ) async {

    return Isolate.run(() {

      return mascotas.fold(
        0.0,
        (total, m) =>
            total + m.precio,
      );
    });
  }
}

Test
import 'package:test/test.dart';

void main() {

  group(
    'Estadísticas',
    () {

      final service =
          EstadisticasService();

      test(
        'Valor total catálogo',
        () async {

          final total =
              await service.valorCatalogo([
            Mascota(500),
            Mascota(300),
            Mascota(200),
          ]);

          expect(
            total,
            1000,
          );
        },
      );
    },
  );
}

6. Tests de excepciones
import 'package:test/test.dart';

void lanzarError() {
  throw Exception(
    'Error de prueba',
  );
}

void main() {

  test(
    'Debe lanzar excepción',
    () {

      expect(
        lanzarError,
        throwsException,
      );
    },
  );
}

7. setUp() y tearDown()
late List<String> clientes;

setUp(() {

  clientes = [
    'Ana',
    'Juan',
  ];
});

tearDown(() {

  clientes.clear();
});

8. Ejecutar pruebas
dart test


Resultado esperado:

All tests passed!

9. Cobertura

Ejecutar:

dart test --coverage=coverage


Se generará:

coverage/

Resultado final

Con esta batería de pruebas verificas:

Elemento	    Cubierto
Descuentos	        ✅
IVA	                ✅
Repository	        ✅
Extensions	        ✅
EstadisticasService	✅
Búsqueda por ID	    ✅
Excepciones	        ✅
setUp / tearDown	✅
Cobertura > 80%	    ✅
