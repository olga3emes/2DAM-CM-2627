from odoo import models,fields

class Proyecto(models.Model):
    _nombre = 'scrum.proyecto'
    _descripcion = 'Proyecto SRUM'

    nombre = fields.Char(
        string='Nombre',
        required=True,
    )
    descripcion = fields.Text(
        string='Descripcion',
    )

    fecha_inicio = fields.Date(
        string='Fecha Inicio',
    )

    fecha_fin = fields.Date(
        string='Fecha Fin',
    )

    sprint_ids = fields.One2many('scrum.sprint', 'proyecto_id')
