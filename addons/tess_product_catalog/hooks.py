# -*- coding: utf-8 -*-
from odoo import SUPERUSER_ID, api


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})

    # Populate variant fields from template values so existing data is preserved after the migration.
    env.cr.execute(
        """
            UPDATE product_product AS pp
               SET catalog_image_url = pt.catalog_image_url
            FROM product_template AS pt
            WHERE pt.id = pp.product_tmpl_id
              AND pt.catalog_image_url IS NOT NULL
              AND pp.catalog_image_url IS NULL
        """
    )
    env.cr.execute(
        """
            UPDATE product_product AS pp
               SET catalog_is_catalog = pt.catalog_is_catalog
            FROM product_template AS pt
            WHERE pt.id = pp.product_tmpl_id
              AND COALESCE(pt.catalog_is_catalog, FALSE)
              AND NOT COALESCE(pp.catalog_is_catalog, FALSE)
        """
    )