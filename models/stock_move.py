from odoo import models, fields, api

class StockMove(models.Model):
    _inherit = "stock.move"

    x_discount = fields.Float(string="Discount (%)")
    x_price_after_discount = fields.Float(
        string="Price After Discount"
    )

    def write(self, vals):
        res = super().write(vals)
        # لو اتغير الخصم على الموف، نعمل مزامنة مع purchase.order.line
        if "x_discount" in vals:
            for move in self:
                if move.purchase_line_id:
                    move.purchase_line_id.discount = vals["x_discount"]
        return res
