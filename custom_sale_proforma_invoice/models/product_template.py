from odoo import models, fields, api, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    hs_code = fields.Char(string="HS Code"  ,store=True)
    manufacturer_id = fields.Char( string="Manufacturer" , store=True)
    shelf_life_id = fields.Many2one('product.shelf.life', string='Shelf Life')
