# -*- coding: utf-8 -*-
{
    'name': "partner_chinese_stats",
    'summary': "Módulo que permite ver el signo del horóscopo chino",
    'description': """
Este módulo extiende el modelo res.partner añadiendo:
- Fecha de nacimiento
- Edad (calculada automáticamente)
- Signo del horóscopo chino (calculado automáticamente)
- Código de socio
- Nivel de fidelidad
    """,
    'author': "Karly y la desesperación en sangre propia",
    'website': "https://www.lasangre.com",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['base', 'contacts'],
    'data': [
        'views/views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
}
