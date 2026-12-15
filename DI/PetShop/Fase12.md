# Fase 12 - Testing en Dart

## Objetivo

En esta fase aprenderás a verificar automáticamente que tu aplicación PetShop funciona correctamente mediante pruebas unitarias.

Aprenderás:

- Testing
- Tests unitarios
- Assertions
- Grupos de pruebas
- SetUp y TearDown
- Mocking básico
- Cobertura de código
- Pruebas de servicios y repositorios

---

# Escenario

La aplicación ya dispone de:

- Modelos
- Repositorios
- Supabase
- Streams
- Isolates

Ahora necesitamos garantizar que cualquier cambio futuro no rompa funcionalidades existentes.

---

# Paso 1. Instalar test

```bash
dart pub add test --dev
```

Verificar en:

```yaml
dev_dependencies:
  test: ^1.x.x
```

---

# Paso 2. Crear carpeta de pruebas

```text
project/
├── lib/
├── test/
│   └── mascota_test.dart
```

---

# Paso 3. Primera prueba

```dart
import 'package:test/test.dart';

void main() {
  test('2 + 2 debe ser 4', () {
    expect(2 + 2, 4);
  });
}
```

Ejecutar:

```bash
dart test
```

---

# Paso 4. Probar una función

```dart
double aplicarDescuento(
  double precio,
  double porcentaje,
) {
  return precio - (precio * porcentaje);
}
```

Test:

```dart
test('Descuento del 10%', () {
  expect(
    aplicarDescuento(100, 0.10),
    90,
  );
});
```

---

# Paso 5. Agrupar pruebas

```dart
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
});
```

---

# Paso 6. SetUp

```dart
late Mascota mascota;

setUp(() {
  mascota = Mascota(
    1,
    'Toby',
    'Perro',
    2,
    500,
    true,
  );
});
```

---

# Paso 7. TearDown

```dart
tearDown(() {
  print('Fin de prueba');
});
```

---

# Paso 8. Test de Mascota

```dart
test('Nombre correcto', () {
  expect(
    mascota.nombre,
    'Toby',
  );
});
```

---

# Paso 9. Test de Extensions

```dart
test('Conversión a euros', () {
  expect(
    25.5.toEuro(),
    '25.50 €',
  );
});
```

---

# Paso 10. Test de Repository

```dart
final repo = Repository<Mascota>();
```

```dart
test('Añadir mascota', () {

  repo.add(
    Mascota(
      1,
      'Toby',
      'Perro',
      2,
      500,
      true,
    ),
  );

  expect(
    repo.getAll().length,
    1,
  );
});
```

---

# Paso 11. Test de búsqueda

```dart
test('Buscar por ID', () {

  final resultado =
      repo.findById(1);

  expect(
    resultado?.nombre,
    'Toby',
  );
});
```

---

# Paso 12. Test de EstadisticasService

```dart
test(
  'Valor total catálogo',
  () async {

    final total = await service
        .valorCatalogo([
      Mascota(
        1,
        'Toby',
        'Perro',
        2,
        500,
        true,
      ),
      Mascota(
        2,
        'Luna',
        'Gato',
        1,
        300,
        true,
      ),
    ]);

    expect(total, 800);
  },
);
```

---

# Paso 13. Probar excepciones

```dart
test('Debe lanzar excepción', () {

  expect(
    () => throw Exception(),
    throwsException,
  );
});
```

---

# Paso 14. Cobertura de código

Ejecutar:

```bash
dart test --coverage=coverage
```

Generará:

```text
coverage/
```

---

# Caso práctico

Crear pruebas para:

```text
Mascota
Cliente
Pedido
Repository
EstadisticasService
```

---

# Ejercicio práctico

Crear una función:

```dart
double calcularIVA(
  double precio,
)
```

Y escribir tres pruebas distintas.

---

# Mini proyecto

Crear el directorio:

```text
test/
├── mascota_test.dart
├── repository_test.dart
├── extensions_test.dart
└── estadisticas_service_test.dart
```

Cada archivo debe contener múltiples pruebas organizadas mediante grupos.

---

# Conceptos aprendidos

| Concepto | Uso |
|-----------|------|
| test() | Prueba individual |
| group() | Agrupar casos |
| expect() | Validación |
| setUp() | Preparación |
| tearDown() | Limpieza |
| throwsException | Verificar errores |
| Coverage | Medir cobertura |

---

# Reto final

Construye una batería completa de pruebas para PetShop:

1. Verificar descuentos.
2. Verificar IVA.
3. Verificar Repository<T>.
4. Verificar Extensions.
5. Verificar EstadisticasService.
6. Verificar búsquedas por ID.
7. Verificar excepciones.
8. Conseguir una cobertura mínima del 80%.

Al finalizar esta fase habrás recorrido los principales conceptos de Dart:

- POO
- Funciones y parametrización
- Colecciones
- Null Safety
- Extensions
- Generics
- Generators
- Async/Await
- Streams
- Concurrencia e Isolates
- Testing
- Supabase

Y tendrás una base sólida para construir aplicaciones Dart y Flutter profesionales; y tu profe Olga no sabe si llegará viva, así que lo celebramos juntos si lo conseguimos todo! (L)
