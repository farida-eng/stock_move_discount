from odoo import models

class StockPicking(models.Model):
    _inherit = "stock.picking"

    def button_validate(self):
        for move in self.move_ids_without_package:
            if move.purchase_line_id and hasattr(move.purchase_line_id, "discount"):
                move.x_discount = move.purchase_line_id.discount
        return super().button_validate()
