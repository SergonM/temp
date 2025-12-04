# -*- coding: utf-8 -*-
{
    'name': 'Sale & Purchase Description Sale',
    'summary': 'Show the product sales description on sale and purchase orders.',
    'version': '1.0.0',
    'category': 'Sales/Sales',
    'sequence': 10,
    'author': 'Tess',
    'license': 'LGPL-3',
    'depends': ['sale', 'purchase'],
    'data': [
        'views/sale_order_views.xml',
        'views/purchase_order_views.xml',
    ],
    'installable': True,
    'application': False,
}
