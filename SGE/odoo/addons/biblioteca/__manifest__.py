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