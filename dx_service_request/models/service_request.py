from odoo import _, api, fields, models
from odoo.exceptions import UserError


class ServiceRequest(models.Model):
    _name = "dx.service.request"
    _description = "DX Service Request"
    _order = "create_date desc"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(
        string="Reference",
        required=True,
        copy=False,
        default="New",
        tracking=True,
    )
    partner_id = fields.Many2one(
        comodel_name="res.partner",
        string="Customer",
        required=True,
        tracking=True,
    )
    request_date = fields.Date(
        string="Request Date",
        default=fields.Date.context_today,
        required=True,
    )
    priority = fields.Selection(
        selection=[
            ("0", "Low"),
            ("1", "Normal"),
            ("2", "High"),
            ("3", "Urgent"),
        ],
        string="Priority",
        default="1",
        tracking=True,
    )
    state = fields.Selection(
        selection=[
            ("draft", "Draft"),
            ("confirmed", "Confirmed"),
            ("in_progress", "In Progress"),
            ("done", "Done"),
            ("cancelled", "Cancelled"),
        ],
        string="Status",
        default="draft",
        required=True,
        tracking=True,
    )
    description = fields.Text(string="Description")
    technician_id = fields.Many2one(
        comodel_name="res.users",
        string="Assigned Technician",
        tracking=True,
    )
    estimated_hours = fields.Float(string="Estimated Hours", default=1.0)
    actual_hours = fields.Float(string="Actual Hours")
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        default=lambda self: self.env.company,
        required=True,
    )
    overrun_hours = fields.Float(
        string="Overrun Hours",
        compute="_compute_overrun_hours",
        store=True,
    )

    @api.depends("estimated_hours", "actual_hours")
    def _compute_overrun_hours(self):
        for rec in self:
            rec.overrun_hours = max(rec.actual_hours - rec.estimated_hours, 0.0)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "New") == "New":
                seq = self.env["ir.sequence"].next_by_code("dx.service.request")
                vals["name"] = seq or "New"
        return super().create(vals_list)

    def action_confirm(self):
        for rec in self:
            if rec.state != "draft":
                raise UserError(_("Only draft requests can be confirmed."))
            rec.state = "confirmed"

    def action_start(self):
        for rec in self:
            if rec.state != "confirmed":
                raise UserError(_("Only confirmed requests can be started."))
            if not rec.technician_id:
                raise UserError(_("Assign a technician before starting."))
            rec.state = "in_progress"

    def action_done(self):
        for rec in self:
            if rec.state != "in_progress":
                raise UserError(_("Only in-progress requests can be marked done."))
            rec.state = "done"

    def action_cancel(self):
        for rec in self:
            if rec.state == "done":
                raise UserError(_("Cannot cancel a completed request."))
            rec.state = "cancelled"

    def action_reset_to_draft(self):
        for rec in self:
            rec.state = "draft"
