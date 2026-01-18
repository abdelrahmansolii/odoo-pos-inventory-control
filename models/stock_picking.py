from odoo import models

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        pos_order = self.env['pos.order'].search(
            [('picking_id', '=', self.id)], limit=1
        )
        if pos_order and pos_order.config_id.inventory_control == 'no_validation':
            return True
        return super().button_validate()
