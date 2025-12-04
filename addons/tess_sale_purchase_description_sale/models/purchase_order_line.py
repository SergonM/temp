# -*- coding: utf-8 -*-
from odoo import fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    product_description_sale = fields.Text(
        related='product_id.description_sale',
        string='Sales Description',
        readonly=True,
    )
