{
    'name': 'farida work',
    'version': '1.0',
    'category': 'Inventory',
    'summary': 'Training module to add discount field in stock picking',
    'author': 'Farida',
    'depends': ['stock','purchase'],
    'data': [
        'security/ir.model.access.csv',
        'views/stock_move_view.xml',
        'views/stock_picking_view.xml',
    ],
    'installable': True,
    'application': False,
    'sequence': 10,
}
