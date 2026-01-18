from odoo import models, fields

class PosConfig(models.Model):
    _inherit = 'pos.config'

    inventory_control = fields.Selection([
        ('no_picking', 'Do not create picking'),
        ('no_validation', 'Do not validate picking'),
        ('no_accounting', 'Do not create accounting entries'),
    ], string='Inventory Control')
