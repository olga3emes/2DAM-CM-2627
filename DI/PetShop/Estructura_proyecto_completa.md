petshop/
│
├── bin/
│   └── petshop.dart
│
├── lib/
│   │
│   ├── models/
│   │   ├── entidad.dart
│   │   ├── animal.dart
│   │   ├── mascota.dart
│   │   ├── perro.dart
│   │   ├── gato.dart
│   │   ├── ave.dart
│   │   ├── pez.dart
│   │   ├── conejo.dart
│   │   ├── cliente.dart
│   │   └── pedido.dart
│   │
│   ├── database/
│   │   └── supabase_client.dart
│   │
│   ├── repositories/
│   │   ├── repository.dart
│   │   ├── mascota_repository.dart
│   │   ├── cliente_repository.dart
│   │   └── pedido_repository.dart
│   │
│   ├── services/
│   │   ├── venta_service.dart
│   │   ├── estadisticas_service.dart
│   │   ├── monitor_service.dart
│   │   └── catalogo_service.dart
│   │
│   ├── extensions/
│   │   ├── precio_extension.dart
│   │   ├── string_extension.dart
│   │   ├── fecha_extension.dart
│   │   └── mascota_extension.dart
│   │
│   ├── generators/
│   │   ├── catalogo_generator.dart
│   │   ├── pedidos_generator.dart
│   │   ├── informes_generator.dart
│   │   └── ventas_generator.dart
│   │
│   ├── streams/
│   │   ├── realtime_service.dart
│   │   └── ventas_stream.dart
│   │
│   ├── isolates/
│   │   ├── stock_isolate.dart
│   │   ├── estadisticas_isolate.dart
│   │   └── progreso_isolate.dart
│   │
│   └── utils/
│       ├── constants.dart
│       ├── validators.dart
│       └── formatters.dart
│
├── test/
│   │
│   ├── models/
│   │   ├── mascota_test.dart
│   │   ├── cliente_test.dart
│   │   └── pedido_test.dart
│   │
│   ├── repositories/
│   │   ├── repository_test.dart
│   │   ├── mascota_repository_test.dart
│   │   └── cliente_repository_test.dart
│   │
│   ├── services/
│   │   ├── venta_service_test.dart
│   │   ├── estadisticas_service_test.dart
│   │   └── monitor_service_test.dart
│   │
│   ├── extensions/
│   │   ├── precio_extension_test.dart
│   │   ├── fecha_extension_test.dart
│   │   └── mascota_extension_test.dart
│   │
│   ├── integration/
│   │   └── supabase_integration_test.dart
│   │
│   └── exceptions_test.dart
│
├── sql/
│   ├── 001_mascotas.sql
│   ├── 002_clientes.sql
│   ├── 003_pedidos.sql
│   └── policies.sql
│
├── .env
├── pubspec.yaml
├── README.md
└── analysis_options.yaml



Fase	                        Directorios principales
Fase 1 POO	                    models/
Fase 2 Funciones	            services/
Fase 3 Herencia	                animal.dart, perro.dart, gato.dart, etc.
Fase 4 Colecciones	            catalogo_service.dart
Fase 5 Null Safety		        Todos los modelos
Fase 6 Extensions		        extensions/
Fase 7 Generics		            repository.dart
Fase 8 Generators		        generators/
Fase 9 Async/Await + Supabase	database/ y repositories/
Fase 10 Streams		            streams/
Fase 11 Isolates	            isolates/
Fase 12 Testing	                test/