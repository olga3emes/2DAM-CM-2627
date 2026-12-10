from email.policy import default

from odoo import models,fields

class Sprint(models.Model):
    _nombre = 'scrum.sprint'
    _descripcion = "Sprint"

    nombre = fields.Char(
        string='Nombre',
        required=True
    )

    fecha_inicio = fields.Date(
        string='Fecha Inicio',
    )

    fecha_fin = fields.Date(
        string='Fecha Fin',
    )

    estado = fields.Selection([
        ('Planned', 'Planificado'),
        ('Todo', 'Iniciado'),
        ('In progress','En progreso'),
        ('Completed', 'Completado'),

    ], default='planificado')

    proyecto_id = fields.Many2one(
        'scrum.proyecto',
        string='Proyecto',
    )

    historia_ids = fields.One2many(
        'scrum.historia',
        'sprint_id',
    )
