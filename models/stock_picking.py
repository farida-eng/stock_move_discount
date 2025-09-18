from odoo import models

class StockPicking(models.Model):
    _inherit = "stock.picking"

    def button_validate(self):
        # قبل الفاليديشن: ننسخ الخصم من purchase.order.line → stock.move
        for move in self.move_ids_without_package:
            if move.purchase_line_id and hasattr(move.purchase_line_id, "discount"):
                move.x_discount = move.purchase_line_id.discount
        # بعد كده نكمل البروسيس العادي
        return super().button_validate()
