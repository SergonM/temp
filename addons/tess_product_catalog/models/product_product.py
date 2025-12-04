# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    catalog_image_url = fields.Char(
        string='URL de imagen',
        help='URL externa para la imagen de catálogo.',
    )
    catalog_is_catalog = fields.Boolean(
        string='Catálogo',
        help='Activa esta opción para indicar que el producto pertenece al catálogo.',
    )
