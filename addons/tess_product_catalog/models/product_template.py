# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    catalog_image_url = fields.Char(
        string='URL de imagen',
        compute='_compute_catalog_image_url',
        inverse='_set_catalog_image_url',
        search='_search_catalog_image_url',
        help='URL externa para la imagen de catálogo.',
    )
    catalog_is_catalog = fields.Boolean(
        string='Catálogo',
        compute='_compute_catalog_is_catalog',
        inverse='_set_catalog_is_catalog',
        search='_search_catalog_is_catalog',
        help='Activa esta opción para indicar que el producto pertenece al catálogo.',
    )

    @api.depends('product_variant_ids.catalog_image_url')
    def _compute_catalog_image_url(self):
        self._compute_template_field_from_variant_field('catalog_image_url')

    def _set_catalog_image_url(self):
        self._set_product_variant_field('catalog_image_url')

    def _search_catalog_image_url(self, operator, value):
        return [('product_variant_ids.catalog_image_url', operator, value)]

    @api.depends('product_variant_ids.catalog_is_catalog')
    def _compute_catalog_is_catalog(self):
        self._compute_template_field_from_variant_field('catalog_is_catalog', default=False)

    def _set_catalog_is_catalog(self):
        self._set_product_variant_field('catalog_is_catalog')

    def _search_catalog_is_catalog(self, operator, value):
        return [('product_variant_ids.catalog_is_catalog', operator, value)]
