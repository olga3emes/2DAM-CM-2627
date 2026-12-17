from docutils.nodes import ValidationError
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

    total_sprints = fields.Integer(compute='_compute_total_sprints', string='Total Sprints')


    @api.depends('sprint_ids')
    def _compute_total_sprints(self):
        for proyecto in self:
            proyecto.total_sprints = len(proyecto.sprints_ids)

    @api.constrains('fecha_inicio', 'fecha_fin')
    def _check_fechas(self):
        for proyecto in self:
            if proyecto.fecha_inicio and proyecto.fecha_fin and proyecto.fecha_inicio > proyecto.fecha_fin:
                raise ValidationError('La fecha de fin de proyecto no puede ser mayor a la fecha de inicio.')