from odoo import models,fields


class Historia(models.Model):
    _name = 'scrum.historia'
    _descripcion = "Historia de usuario"

    titulo = fields.Char(
        string='Titulo',
        required=True,
    )

    descripcion = fields.Text(
        string='Descripcion',
    )

    prioridad = fields.Selection([
        ('baja', 'Baja')
        ('media', 'Media')
        ('alta', 'Alta')
        ('inmediata', 'Inmediata')
    ])

    sprint_id = fields.Many2one(
        'scrum.sprint',
    )

    tarea_ids = fields.One2many(
        'scrum.tarea',
        'historia_id',
    )