from odoo import api, fields, models


class ServiceRequest(models.Model):
    _name = "dx.service.request"
    _description = "DX Service Request"
    _order = "create_date desc"

    name = fields.Char(string="Reference", required=True, copy=False, default="New")
