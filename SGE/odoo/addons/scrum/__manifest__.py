{
    'name': 'Scrum',
    'version': '1.0.0',
    'description': 'Scrum',
    'category': 'Productividad',
    'author': 'olga3emes',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',

        'views/proyecto_views.xml',
        'views/tarea_views.xml',
        'views/sprint_views.xml',
        'views/historia_views.xml',
    ],

    'installable': True,
    'application': True,

}