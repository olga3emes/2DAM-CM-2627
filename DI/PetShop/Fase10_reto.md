

lib/
├── models/
│   ├── mascota.dart
│   └── pedido.dart
│
├── services/
│   └── monitor_service.dart
│
└── main.dart

Modelo Mascota
class Mascota {
  final int id;
  final String nombre;

  Mascota(
    this.id,
    this.nombre,
  );

  @override
  String toString() {
    return nombre;
  }
}

Modelo Pedido
class Pedido {
  final int id;
  final String cliente;

  Pedido(
    this.id,
    this.cliente,
  );

  @override
  String toString() {
    return 'Pedido #$id - $cliente';
  }
}

### Servicio de monitorización

import 'dart:async';

class MonitorService {

  Stream<String> mascotasStream() async* {

    await Future.delayed(
      Duration(seconds: 1),
    );

    yield 'Nueva mascota: Toby';

    await Future.delayed(
      Duration(seconds: 2),
    );

    yield 'Mascota actualizada: Luna';

    await Future.delayed(
      Duration(seconds: 2),
    );

    yield 'Mascota eliminada: Nemo';
  }

  Stream<String> pedidosStream() async* {

    await Future.delayed(
      Duration(seconds: 3),
    );

    yield 'Nuevo pedido #101';

    await Future.delayed(
      Duration(seconds: 2),
    );

    yield 'Nuevo pedido #102';
  }

  Stream<String> stockStream() async* {

    await Future.delayed(
      Duration(seconds: 2),
    );

    yield 'Stock actualizado: Pienso';

    await Future.delayed(
      Duration(seconds: 3),
    );

    yield 'Stock actualizado: Correa';
  }
}

### Programa principal

import 'dart:async';

import 'services/monitor_service.dart';

Future<void> main() async {

  final monitor =
      MonitorService();

  print(
    '===== MONITOR EN TIEMPO REAL ====='
  );

  StreamSubscription<String>
      mascotasSubscription =
      monitor.mascotasStream().listen(
    (evento) {
      print(
        '[MASCOTAS] $evento',
      );
    },
  );

  StreamSubscription<String>
      pedidosSubscription =
      monitor.pedidosStream().listen(
    (evento) {
      print(
        '[PEDIDOS] $evento',
      );
    },
  );

  StreamSubscription<String>
      stockSubscription =
      monitor.stockStream().listen(
    (evento) {
      print(
        '[STOCK] $evento',
      );
    },
  );

  await Future.delayed(
    Duration(seconds: 8),
  );

  print(
    '\nCancelando suscripciones...'
  );

  await mascotasSubscription.cancel();

  await pedidosSubscription.cancel();

  await stockSubscription.cancel();

  print(
    'Monitor detenido.'
  );
}

### Versión usando await for
### Ventas en tiempo real
Stream<String> ventasTiempoReal() async* {

  yield 'Venta: Toby';

  await Future.delayed(
    Duration(seconds: 2),
  );

  yield 'Venta: Luna';

  await Future.delayed(
    Duration(seconds: 2),
  );

  yield 'Venta: Piolín';

  await Future.delayed(
    Duration(seconds: 2),
  );

  yield 'Venta: Nemo';
}


Consumir:

await for (
  final venta
      in ventasTiempoReal()
) {
  print(venta);
}

Simulación de Supabase Realtime

Cuando conectes Supabase más adelante, la lógica será muy parecida:

supabase
    .channel(
      'public:mascotas',
    )
    .onPostgresChanges(
      event:
          PostgresChangeEvent.all,
      schema: 'public',
      table: 'mascotas',
      callback: (payload) {

        print(
          'Cambio detectado'
        );

        print(payload);
      },
    )
    .subscribe();

Salida esperada
===== MONITOR EN TIEMPO REAL =====

[MASCOTAS] Nueva mascota: Toby

[STOCK] Stock actualizado: Pienso

[PEDIDOS] Nuevo pedido #101

[MASCOTAS] Mascota actualizada: Luna

[PEDIDOS] Nuevo pedido #102

[STOCK] Stock actualizado: Correa

[MASCOTAS] Mascota eliminada: Nemo

Cancelando suscripciones...

Monitor detenido.

