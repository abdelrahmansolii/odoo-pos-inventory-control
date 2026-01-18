from odoo import models

class PosOrder(models.Model):
    _inherit = 'pos.order'

    def _create_picking(self):
        if self.config_id.inventory_control == 'no_picking':
            return False
        return super()._create_picking()
