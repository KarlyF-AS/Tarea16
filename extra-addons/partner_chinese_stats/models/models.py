# -*- coding: utf-8 -*-
from tokenize import String

from odoo import models, fields, api


class partner_chinese_stats(models.Model):
     _inherit = 'res.partner'

     f_nac = fields.Integer(string="Edad", readonly = True, compute="_calcular_edad", store=True)
     signo_chino = fields.Char(string="Signo CHino", readonly = True, compute="_calcular_chinada", store=True)

     @api.depends('f_nac')
     def _calcular_edad(self):
        for record in self:
            if record.f_nac:
             record.edad = 130

     @api.depends('f_nac')
     def _calcular_chinada(self):
         for record in self:
             if record.f_nac:
                 record.signo_chino = "Sin signo"