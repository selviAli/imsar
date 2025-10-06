# -*- coding: utf-8 -*-
# from odoo import http


# class Imsar(http.Controller):
#     @http.route('/imsar/imsar', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/imsar/imsar/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('imsar.listing', {
#             'root': '/imsar/imsar',
#             'objects': http.request.env['imsar.imsar'].search([]),
#         })

#     @http.route('/imsar/imsar/objects/<model("imsar.imsar"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('imsar.object', {
#             'object': obj
#         })

