
Modelo Mascota
class Mascota {
  final String nombre;
  final double precio;
  final int stock;

  Mascota(
    this.nombre,
    this.precio,
    this.stock,
  );
}


Simulación de acceso a datos


Future<List<Mascota>> obtenerMascotas() async {
  await Future.delayed(
    Duration(seconds: 2),
  );

  return [
    Mascota('Toby', 500, 10),
    Mascota('Luna', 300, 15),
    Mascota('Nemo', 25, 50),
    Mascota('Piolín', 120, 20),
  ];
}

Future<List<String>> obtenerClientes() async {
  await Future.delayed(
    Duration(seconds: 1),
  );

  return [
    'Ana',
    'Juan',
    'Marta',
  ];
}

Future<List<String>> obtenerPedidos() async {
  await Future.delayed(
    Duration(seconds: 1),
  );

  return [
    'Pedido-1',
    'Pedido-2',
    'Pedido-3',
  ];
}

Servicio de estadísticas


import 'dart:isolate';

class EstadisticasService {

  Future<double> valorCatalogo(
    List<Mascota> mascotas,
  ) async {

    return await Isolate.run(() {

      return mascotas.fold(
        0.0,
        (total, mascota) =>
            total + mascota.precio,
      );
    });
  }

  Future<double> precioMedio(
    List<Mascota> mascotas,
  ) async {

    return await Isolate.run(() {

      double total = mascotas.fold(
        0.0,
        (suma, mascota) =>
            suma + mascota.precio,
      );

      return total / mascotas.length;
    });
  }

  Future<int> stockTotal(
    List<Mascota> mascotas,
  ) async {

    return await Isolate.run(() {

      return mascotas.fold(
        0,
        (total, mascota) =>
            total + mascota.stock,
      );
    });
  }
}

ReceivePort y SendPort

Función ejecutada en un Isolate independiente:

import 'dart:isolate';

void procesarProgreso(
  SendPort sendPort,
) {

  sendPort.send(
    'Calculando catálogo...'
  );

  sendPort.send(
    'Calculando precio medio...'
  );

  sendPort.send(
    'Calculando stock...'
  );

  sendPort.send(
    'Proceso terminado'
  );
}

Programa principal
import 'dart:isolate';

Future<void> main() async {

  print(
    '===== PETSHOP ====='
  );

  print(
    'Cargando datos...'
  );

  final resultados =
      await Future.wait([
    obtenerMascotas(),
    obtenerClientes(),
    obtenerPedidos(),
  ]);

  final mascotas =
      resultados[0] as List<Mascota>;

  final clientes =
      resultados[1] as List<String>;

  final pedidos =
      resultados[2] as List<String>;

  print(
    'Mascotas: ${mascotas.length}'
  );

  print(
    'Clientes: ${clientes.length}'
  );

  print(
    'Pedidos: ${pedidos.length}'
  );

  final receivePort =
      ReceivePort();

  receivePort.listen((mensaje) {

    print(
      '[PROGRESO] $mensaje'
    );
  });

  await Isolate.spawn(
    procesarProgreso,
    receivePort.sendPort,
  );

  final estadisticas =
      EstadisticasService();

  final valorFuture =
      estadisticas.valorCatalogo(
        mascotas,
      );

  final mediaFuture =
      estadisticas.precioMedio(
        mascotas,
      );

  final stockFuture =
      estadisticas.stockTotal(
        mascotas,
      );

  final resultadosCalculo =
      await Future.wait([
    valorFuture,
    mediaFuture,
    stockFuture,
  ]);

  final valorCatalogo =
      resultadosCalculo[0]
          as double;

  final precioMedio =
      resultadosCalculo[1]
          as double;

  final stockTotal =
      resultadosCalculo[2]
          as int;

  print(
    '\n===== ESTADÍSTICAS ====='
  );

  print(
    'Valor catálogo: '
    '${valorCatalogo.toStringAsFixed(2)} €'
  );

  print(
    'Precio medio: '
    '${precioMedio.toStringAsFixed(2)} €'
  );

  print(
    'Stock total: '
    '$stockTotal unidades'
  );

  receivePort.close();
}

Salida esperada
===== PETSHOP =====

Cargando datos...

Mascotas: 4
Clientes: 3
Pedidos: 3

[PROGRESO] Calculando catálogo...
[PROGRESO] Calculando precio medio...
[PROGRESO] Calculando stock...
[PROGRESO] Proceso terminado

===== ESTADÍSTICAS =====

Valor catálogo: 945.00 €
Precio medio: 236.25 €
Stock total: 95 unidades


