# -*- coding: utf-8 -*-
{
    'name': 'Tess Product Catalog Fields',
    'summary': 'Adds catalog fields to products: an image URL and a Catalogo flag.',
    'version': '19.0.2.0.0',
    'category': 'Productivity',
    'author': 'Tess',
    'license': 'LGPL-3',
    'depends': ['product'],
    'data': [
        'views/product_template_views.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
}
