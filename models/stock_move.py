from odoo import models

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _create_valuation_layers(self, **kwargs):
        pos_order = self.env['pos.order'].search(
            [('picking_id', '=', self.picking_id.id)], limit=1
        )
        if pos_order and pos_order.config_id.inventory_control == 'no_accounting':
            return self.env['stock.valuation.layer']
        return super()._create_valuation_layers(**kwargs)
