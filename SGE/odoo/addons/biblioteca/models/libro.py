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

