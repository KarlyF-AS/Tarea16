# -*- coding: utf-8 -*-
from odoo import http

class PartnerChineseStats(http.Controller):
    @http.route('/partner_chinese_stats', auth='public')
    def index(self, **kw):
        return "Hello, world"

    @http.route('/partner_chinese_stats/partners', auth='public')
    def list(self, **kw):
        partners = http.request.env['res.partner'].search([])
        return http.request.render('partner_chinese_stats.listing', {
            'root': '/partner_chinese_stats',
            'objects': partners,
        })

    @http.route('/partner_chinese_stats/partners/<model("res.partner"):obj>', auth='public')
    def object(self, obj, **kw):
        return http.request.render('partner_chinese_stats.object', {
            'object': obj
        })
