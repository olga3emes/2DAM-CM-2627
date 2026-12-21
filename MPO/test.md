# Preguntas Test de Repaso

## BLOQUE 1. AMAZON EC2

### 1. ¿Cuál es la principal función del servicio Amazon EC2?

A) Proporcionar capacidad de computación mediante servidores virtuales en la nube.
B) Almacenar objetos de forma ilimitada.
C) Gestionar exclusivamente usuarios y permisos.
D) Administrar nombres de dominio.

### 2. ¿Qué sucede normalmente cuando se detiene una instancia EC2 respaldada por Amazon EBS?

A) Se elimina automáticamente la instancia y todos sus volúmenes.
B) Se pierden todos los datos almacenados en EBS.
C) Se detiene la ejecución de la instancia, pero se conservan los datos de los volúmenes EBS.
D) La instancia continúa ejecutándose, pero sin conexión a Internet.

### 3. ¿Qué componente de AWS permite crear una imagen reutilizable para lanzar instancias EC2?

A) Amazon Reutilizable Image(ARI).
B) Amazon Machine Image (AMI).
C) Amazon System Image (ASI).
D) Policies (IAM)

### 4. ¿Qué servicio permite distribuir automáticamente el tráfico entrante entre varias instancias EC2?

A) Amazon IAM.
B) Amazon EBS.
C) Amazon S3.
D) Elastic Load Balancing.

### 5. ¿Cuál de las siguientes afirmaciones sobre Amazon EBS es correcta?

A) Solo permite almacenar archivos mediante HTTP.
B) Es un servicio de almacenamiento de objetos.
C) Se utiliza exclusivamente para gestionar permisos.
D) Proporciona almacenamiento persistente en bloques para instancias EC2.

### 6. ¿Qué característica ofrece EC2 Auto Scaling?

A) Ajustar automáticamente el número de instancias según la demanda y las políticas configuradas.
B) Crear usuarios IAM automáticamente.
C) Convertir instancias EC2 en buckets S3.
D) Cifrar automáticamente todas las conexiones de red.


## BLOQUE 2. AMAZON S3

### 7. ¿Qué tipo de almacenamiento proporciona Amazon S3?

A) Almacenamiento en bloques.
B) Almacenamiento de objetos.
C) Almacenamiento exclusivo de bases de datos relacionales.
D) Memoria RAM distribuida.

### 8. ¿Qué característica debe cumplir el nombre de un bucket S3 de propósito general?

A) Ser único únicamente dentro de la cuenta AWS.
B) Contener obligatoriamente letras mayúsculas.
C) Tener exactamente 20 caracteres.
D) Ser único dentro del espacio de nombres correspondiente a su partición de AWS.

### 9. ¿Para qué sirve el versionado en Amazon S3?

A) Para reducir eliminaciones no deseadas.
B) Para convertir objetos en bases de datos.
C) Para conservar varias versiones de un mismo objeto.
D) Para impedir cualquier modificación de los permisos.

### 10. ¿Qué clase de almacenamiento S3 está diseñada para datos de acceso frecuente que requieren baja latencia?

A) S3 Standard.
B) S3 Glacier Deep Archive.
C) S3 One Zone-IA.
D) S3 Glacier Flexible Retrieval.

### 11. ¿Cuál es la finalidad principal de una política de ciclo de vida de S3?

A) Crear instancias EC2 automáticamente.
B) Modificar las credenciales IAM de los usuarios.
C) Transicionar o eliminar objetos automáticamente según reglas configuradas.
D) Bloquear todas las conexiones HTTPS.

### 12. ¿Qué mecanismo permite proteger los objetos de S3 frente a eliminaciones o sobrescrituras durante un periodo de retención?

A) Amazon Route 53 (Servicio de DNS de AWS)
B) S3 Versioning (Sistema de Versionado de S3)
C) EC2 Auto Scaling (Mecanismo de Autoescalado de EC2)
D) Amazon CloudFront( Servicio de Distribución de Contenido de AWS )

## BLOQUE 3. AWS IAM

### 13. ¿Cuál es la función principal de AWS Identity and Access Management (IAM)?

A) Gestionar identidades y controlar el acceso a recursos de AWS.
B) Almacenar archivos multimedia.
C) Crear redes privadas virtuales.
D) Monitorizar exclusivamente el rendimiento de EC2.

### 14. ¿Qué principio de seguridad recomienda AWS al asignar permisos IAM?

A) Conceder permisos administrativos a todos los usuarios.
B) Compartir las credenciales del usuario raíz.
C) Permitir todas las acciones de forma predeterminada.
D) Aplicar el principio de mínimo privilegio.

### 15. ¿Qué elemento IAM permite agrupar usuarios para administrar permisos comunes?

A) IAM Role.
B) IAM Group.
C) Security Group.
D) Network ACL.

### 16. ¿Cuál es una característica de los roles IAM?

A) Solo pueden utilizarse con Amazon S3.
B) Requieren compartir contraseñas entre usuarios.
C) Permiten obtener credenciales temporales para acceder a recursos de AWS.
D) No pueden asociarse a instancias EC2.

### 17. ¿Qué ocurre si una política IAM contiene una denegación explícita aplicable a una acción?

A) La acción se permite si existe otra política que la autorice.
B) La acción se permite únicamente desde EC2.
C) La acción se ejecuta con privilegios administrativos.
D) La acción se deniega aunque otra política la permita.

### 18. ¿Qué práctica es recomendable para proteger el usuario raíz de una cuenta AWS?

A) Utilizarlo para todas las tareas diarias.
B) Compartir sus credenciales con los administradores.
C) Activar MFA y reservarlo para tareas que requieran específicamente esa identidad.
D) Desactivar todos los mecanismos de autenticación.

## BLOQUE 4. SECURITY GROUPS Y NETWORK ACL

### 19. ¿Qué característica diferencia a los Security Groups de las Network ACL?

A) Los Security Groups permiten reglas explícitas de denegación.
B) Los Security Groups son stateful y las Network ACL son stateless.
C) Las Network ACL solo funcionan con Amazon S3.
D) Los Security Groups se aplican exclusivamente a subredes completas.

### 20. ¿Qué significa que un Security Group sea stateful?

A) Que el tráfico de respuesta a una conexión permitida se autoriza automáticamente.
B) Que todas sus reglas deben configurarse por duplicado.
C) Que bloquea automáticamente cualquier conexión saliente.
D) Que únicamente permite tráfico HTTP.

### 21. ¿En qué nivel de una VPC se aplica una Network ACL?

A) A una identidad IAM.
B) A un bucket S3.
C) A una subred.
D) A una AMI.

### 22. ¿Qué tipo de reglas admite una Network ACL?

A) Únicamente reglas de entrada.
B) Únicamente reglas de salida.
C) Solo reglas que permiten tráfico.
D) Reglas de entrada y salida que pueden permitir o denegar tráfico.

### 23. ¿Cómo se evalúan las reglas de una Network ACL?

A) Se evalúan por número de regla, de menor a mayor, hasta encontrar una coincidencia.
B) Se ejecutan todas simultáneamente y se aplica la más restrictiva.
C) Se evalúan siempre por orden alfabético.
D) Se aplican únicamente cuando falla un Security Group.

### 24. Una instancia EC2 tiene un Security Group que permite tráfico TCP entrante por el puerto 443 desde Internet. Sin embargo, la Network ACL de su subred bloquea ese tráfico. ¿Qué sucede?

A) El tráfico se permite porque el Security Group tiene prioridad.
B) El tráfico se bloquea debido a la regla de la Network ACL.
C) AWS elimina automáticamente la regla de la Network ACL.
D) La instancia cambia automáticamente al puerto 80.



## BLOQUE 5. AWS WELL-ARCHITECTED FRAMEWORK

### 25. ¿Cuántos pilares principales tiene AWS Well-Architected Framework?

A) Cuatro.
B) Cinco.
C) Siete.
D) Seis.

### 26. ¿Qué pilar de AWS Well-Architected se centra en proteger información, sistemas y activos?

A) Excelencia operativa.
B) Seguridad.
C) Optimización de costes.
D) Eficiencia del rendimiento.

### 27. ¿Qué práctica está relacionada con el pilar de fiabilidad?

A) Implementar mecanismos de recuperación automática ante fallos.
B) Utilizar siempre la instancia EC2 más cara.
C) Desactivar la monitorización para reducir costes.
D) Almacenar todas las copias de seguridad en una única instancia.

### 28. ¿Qué pilar busca utilizar los recursos informáticos de forma eficiente y adaptarlos a las necesidades del sistema?

A) Seguridad.
B) Sostenibilidad.
C) Eficiencia del rendimiento.
D) Excelencia operativa.

### 29. ¿Cuál de las siguientes prácticas está relacionada con el pilar de optimización de costes?

A) Mantener permanentemente encendidas todas las instancias.
B) Seleccionar siempre los recursos de mayor capacidad.
C) Desactivar las métricas de consumo.
D) Ajustar los recursos a la demanda y eliminar aquellos que no se utilizan.

### 30. ¿Cuál de las siguientes acciones contribuye al pilar de sostenibilidad de AWS Well-Architected?

A) Duplicar todos los recursos sin evaluar su necesidad.
B) Mantener instancias inactivas permanentemente.
C) Optimizar la utilización de recursos para reducir el consumo energético y el impacto ambiental.
D) Desactivar los mecanismos de escalado automático.


# Soluciones

1.a
2.c
3.b
4.d
5.d
6.a
7.b
8.d
9.c
10.a
11.c
12.b
13.a
14.d
15.b
16.c
17.d
18.c
19.b
20.a
21.c
22.d
23.a
24.b
25.d
26.b
27.a
28.c
29.d
30.c
