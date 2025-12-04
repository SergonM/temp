# -*- coding: utf-8 -*-
from odoo import fields, models


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    product_description_sale = fields.Text(
        related='product_id.description_sale',
        string='Sales Description',
        readonly=True,
    )
