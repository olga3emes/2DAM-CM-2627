# **Odoo 19 en Docker**

Consideraciones importantes:

1. **PyCharm no ejecuta Odoo**.
2. Odoo ya se ejecuta dentro del contenedor.
3. El código del módulo se escribe en Windows/Linux con PyCharm.
4. Docker monta automáticamente la carpeta de addons dentro del contenedor.
5. Las actualizaciones del módulo se realizan desde Docker u Odoo.

De hecho, este entorno es muy parecido al que encontrarás en una empresa.

---

# 1\. Entendiendo nuestro entorno Docker

Tenemos:

```Yaml
services:

  db:
    image: postgres:18

  odoo19:
    image: odoo:19
```

Por tanto tenemos dos contenedores:

```PlainText
┌────────────────┐
│ PostgreSQL 18  │
└───────┬────────┘
        │
        │
┌───────▼────────┐
│ Odoo 19        │
└────────────────┘
```

---

## PostgreSQL

Este contenedor guarda:

- usuarios
- productos
- clientes
- facturas
- nuestros módulos

Configuración:

```Yaml
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo19@2025
```

---

## Odoo 19

Configuración relevante:

```Yaml
volumes:
  - ./addons:/mnt/extra-addons
```

Esta línea es fundamental.

Significa:

```PlainText
PC local
   addons
      │
      ▼
Contenedor
/mnt/extra-addons
```

Todo lo que creemos dentro de:

```PlainText
addons

```

aparecerá automáticamente dentro del contenedor.

---

# 2\. Abrir el proyecto en PyCharm

Supongamos esta estructura:

```PlainText
ProyectoOdoo/
│
├── addons/
├── etc/
├── postgresql/
└── docker-compose.yml
```

---

Abrimos en PyCharm:

```PlainText
File
→ Open
→ ProyectoOdoo
```

Veremos:

```PlainText
ProyectoOdoo
│
├── addons
├── etc
├── postgresql
└── docker-compose.yml
```

---

# 3\. Arrancar Docker
(nosotros ya lo tenemos arrancado, pero es importante que sepáis cómo hacerlo)
Terminal:

```Shell
docker compose up -d

```

Comprobamos:

```Shell
docker ps
```

Deberían aparecer:

```PlainText
postgres
odoo19

```

---

# 4\. Acceder a Odoo

Abrimos:

```PlainText
http://localhost:8069
```

Odoo está expuesto por:

```Yaml
ports:
  - "8069:8069"
```

---

# 5\. Crear nuestro primer módulo

Dentro de PyCharm:

```PlainText
addons

```

clic derecho

```PlainText
New
Directory
```

Nombre:

```PlainText
biblioteca
```

---

Resultado:

```PlainText
addons
│
└── biblioteca
```

---

# 6\. Crear las carpetas estándar

Dentro de biblioteca:

```PlainText
biblioteca
│
├── models
├── views
├── security
├── demo
```

---

### Explicación para alumnos

Cada carpeta tiene una responsabilidad concreta.

| Carpeta | Contenido |
| --- | --- |
| models | Python |
| views | XML |
| security | permisos |
| demo | datos de prueba |

Es una aplicación organizada siguiendo el principio:

> una responsabilidad por carpeta.

---

# 7\. Crear manifest.py

En la raíz:

```Python
{
    'name': 'Biblioteca',
    'version': '19.0.1.0',
    'category': 'Education',
    'summary': 'Gestión de libros',
    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/libro_views.xml',
    ],

    'demo': [
        'demo/libro_demo.xml',
    ],

    'installable': True,
    'application': True,
}
```

---

# ¿Por qué existe este fichero?

Imagina una aplicación Android:

```PlainText
AndroidManifest.xml
```

o Maven:

```PlainText
pom.xml
```

Odoo necesita un fichero que responda:

```PlainText
¿Cómo te llamas?
¿Qué dependencias tienes?
¿Qué archivos debo cargar?
```

Ese fichero es:

```Python
__manifest__.py
```

---

# 8\. Crear los init.py

Primer archivo:

```Python
# biblioteca/__init__.py

from . import models
```

---

Segundo archivo:

```Python
# biblioteca/models/__init__.py

from . import libro
```

---

# ¿Por qué son necesarios?

Cuando Odoo instala un módulo:

```PlainText
biblioteca
↓
models
↓
libro.py
```

Python no recorre carpetas automáticamente.

Debemos indicarle explícitamente:

```Python
from . import models
```

y después:

```Python
from . import libro
```

---

# 9\. Crear nuestro modelo

Archivo:

```PlainText
models/libro.py
```

Código:

```Python
from odoo import models, fields

class Libro(models.Model):

    _name = 'biblioteca.libro'
    _description = 'Libro'
    _order = 'titulo'

    titulo = fields.Char(
        string='Título',
        required=True
    )

    autor = fields.Char(
        string='Autor'
    )

    paginas = fields.Integer(
        string='Páginas'
    )

    disponible = fields.Boolean(
        string='Disponible',
        default=True
    )
``` 

---

# Explicación línea a línea

## Importación

```Python
from odoo import models, fields
```

Necesitamos:

```Python
models
```

para crear tablas.

y

```Python
fields
```

para definir columnas.

---

## Clase

```Python
class Libro(models.Model):
```

Hereda del framework ORM de Odoo.

Sería equivalente a:

```Java
class Libro extends Entity
```

en Java.

---

## \_name

```Python
_name = 'biblioteca.libro'
```

Identificador interno.

Odoo creará:

```PlainText
biblioteca_libro
```

en PostgreSQL.

---

# Relación con la base de datos

Los alumnos suelen ver esto por primera vez.

Es importante explicar:

No hacemos:

```Sql
CREATE TABLE libro
```

Porque Odoo usa un ORM(Object Relational Mapping).

Nosotros declaramos:

```Python
titulo = fields.Char()
```

y Odoo genera la tabla automáticamente.

---

# 10\. Crear vistas

Archivo:

```PlainText
views/libro_views.xml
```

---

## ¿Qué es XML?

Python define los datos.

XML define la interfaz gráfica.

Separación clásica:

```PlainText
Python = lógica

XML = interfaz
```

---

# Vista lista

```Xml
<record id="view_libro_list"
        model="ir.ui.view">

    <field name="name">
        biblioteca.libro.list
    </field>

    <field name="model">
        biblioteca.libro
    </field>

    <field name="arch" type="xml">

        <list>
            <field name="titulo"/>
            <field name="autor"/>
            <field name="paginas"/>
        </list>

    </field>

</record>
```

---

# Odoo 19

En Odoo 19 la vista principal de tabla es:

```Xml
<list>
```

No:

```Xml
<tree>
```

que era la nomenclatura tradicional.

Esto es importante porque muchos tutoriales de Internet son de Odoo 14, 15 o 16.

---

# Vista formulario

```Xml
<record id="view_libro_form"
        model="ir.ui.view">

    <field name="name">
        biblioteca.libro.form
    </field>

    <field name="model">
        biblioteca.libro
    </field>

    <field name="arch" type="xml">

        <form>

            <sheet>

                <group>

                    <field name="titulo"/>
                    <field name="autor"/>
                    <field name="paginas"/>
                    <field name="disponible"/>

                </group>

            </sheet>

        </form>

    </field>

</record>
```

---

# 11\. Acción

Cuando el usuario pulse un menú:

```PlainText
Biblioteca
    Libros
```

Odoo debe saber qué abrir.

Para eso usamos:

```Xml
<record id="action_libro"
        model="ir.actions.act_window">

    <field name="name">Libros</field>

    <field name="res_model">
        biblioteca.libro
    </field>

    <field name="view_mode">
        list,form
    </field>

</record>
```

---

# 12\. Menús

```Xml
<menuitem
    id="menu_biblioteca_root"
    name="Biblioteca"/>
```

---

```Xml
<menuitem
    id="menu_biblioteca_libro"
    name="Libros"
    parent="menu_biblioteca_root"
    action="action_libro"/>
```

---

Resultado:

```PlainText
Biblioteca
 └── Libros
```

---

# 13\. Permisos

Archivo:

```PlainText
security/ir.model.access.csv
```

Contenido:

```CSV
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink

access_biblioteca_libro,biblioteca.libro,model_biblioteca_libro,,1,1,1,1
```

---

# Error típico de alumnos

Olvidar este archivo.

Resultado:

```PlainText
Access Error
```

al abrir el menú.

Es uno de los errores más frecuentes en prácticas.

---

# 14\. Actualizar el módulo en Docker

Aquí está la diferencia más grande respecto a instalaciones clásicas.

No ejecutamos:

```Shell
odoo-bin
```

desde PyCharm.

Odoo ya está corriendo dentro del contenedor.

---

Entramos:

```Shell
docker exec -it <nombre_contenedor> bash

```

por ejemplo:

```Shell
docker exec -it odoo19 bash
```

---

Actualizar:

```Shell
odoo -u biblioteca \
-d odoo19 \
--stop-after-init
```

---

O también, mucho más cómodo desde Odoo:

```PlainText
Aplicaciones
↓
Actualizar lista
↓
Biblioteca
↓
Actualizar
```

---

# 15\. Cómo depurar errores

Lo primero que se debe aprender:

```Shell
docker logs odoo19

```

---

o

```Shell
docker compose logs -f odoo19
```

---

Cuando una vista XML falla aparecerá algo parecido a:

```PlainText
ParseError
```

indicando:

```PlainText
archivo
línea
vista
```

---

# 16\. Práctica siguiente recomendada

Después de este módulo básico, la segunda práctica suele ser:

```PlainText
Biblioteca
│
├── Autor
├── Libro
└── Categoría
```

para aprender los conceptos más importantes de Odoo 19:

- Many2one
- One2many
- Búsquedas
- Campos calculados
- Botones
- Decoradores @api.depends

porque son los conceptos que realmente se encuentran luego en módulos estándar de Ventas, Compras, Inventario o Recursos Humanos.

---

## Esquema final para los alumnos

```PlainText
PyCharm
   ↓
Crear módulo en addons/
   ↓
Docker monta addons en /mnt/extra-addons
   ↓
Odoo detecta el módulo
   ↓
Lee __manifest__.py
   ↓
Carga __init__.py
   ↓
Carga modelos Python
   ↓
Crea tablas PostgreSQL
   ↓
Carga permisos CSV
   ↓
Carga vistas XML
   ↓
Carga menús y acciones
   ↓
El usuario utiliza el módulo
```

Este flujo completo suele ser la explicación más útil para que se entienda qué ocurre realmente cuando se instala un módulo Odoo 19 dentro de un entorno Docker como el nuestro.

