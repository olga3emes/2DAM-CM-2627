from odoo import models,fields

class Tarea(models.Model):

    _nombre = 'tarea.historia'
    _descripcion = 'Tarea'

    nombre = fields.Char(
        string='Nombre',
        required=True
    )

    horas_estimadas = fields.Float( string='Horas estimadas')

    completada = fields.Boolean(string='¿Completada?')

    historia_id = fields.Many2one(
        'scrum.historia',
    )