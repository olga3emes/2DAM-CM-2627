```dart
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
    return '$nombre ($especie) - ${precio.toStringAsFixed(2)} €';
  }
}

import 'models/mascota.dart';

void main() {
  // 1. Lista de mascotas
  List<Mascota> catalogo = [
    Mascota(1, 'Toby', 'Perro', 2, 500, true),
    Mascota(2, 'Luna', 'Gato', 1, 300, true),
    Mascota(3, 'Nemo', 'Pez', 1, 25, true),
    Mascota(4, 'Piolín', 'Ave', 1, 120, true),
    Mascota(5, 'Rocky', 'Perro', 3, 450, true),
  ];

  // 2. Obtener categorías únicas con Set
  Set<String> categorias =
      catalogo.map((m) => m.especie).toSet();

  // 3. Stock mediante Map
  Map<String, int> stock = {
    'Pienso': 50,
    'Correa': 15,
    'Jaula': 10,
    'Juguete': 30,
  };

  // 4. Valor total del catálogo
  double valorTotal = catalogo.fold(
    0,
    (acumulado, mascota) =>
        acumulado + mascota.precio,
  );

  // 5. Ordenar por precio
  catalogo.sort(
    (a, b) => a.precio.compareTo(b.precio),
  );

  print('===== CATÁLOGO =====');

  for (final mascota in catalogo) {
    print(mascota);
  }

  print('\n===== CATEGORÍAS =====');

  for (final categoria in categorias) {
    print(categoria);
  }

  print('\n===== STOCK =====');

  stock.forEach((producto, cantidad) {
    print('$producto -> $cantidad unidades');
  });

  print(
    '\nValor total del catálogo: '
    '${valorTotal.toStringAsFixed(2)} €',
  );
}
```