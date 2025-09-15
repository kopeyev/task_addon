from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TestModel(models.Model):
    _name = 'test.model'
    _description = 'Test Model'
    _order = 'name'

    name = fields.Char(required=True, string="Name")
    production_date = fields.Date()
    color = fields.Selection([
            ("red", "Red"),
            ("blue", "Blue"),
            ("green", "Green"),
            ("black", "Black"),
            ("white", "White"),
        ],
        default="red",
        string="Color",)
    weight = fields.Float(string="Weight")
    hide_test_button = fields.Boolean(compute='_compute_hide_button')


    def action_test_custom_button(self):
        return False

    def _compute_hide_button(self):
        user = self.env.user
        for rec in self:
            if user.has_group("task_addon.group_test_three") or user.has_group("task_addon.group_test_two"):
                rec.hide_test_button = False
            elif user.has_group("task_addon.group_test_one"):
                rec.hide_test_button = (rec.create_uid != user)
            else:
                rec.hide_test_button = True

    def write(self, vals):
        user = self.env.user
        for rec in self:
            if user.has_group("task_addon.group_test_three"):
                continue
            elif user.has_group("task_addon.group_test_two") or user.has_group("task_addon.group_test_one"):
                if rec.create_uid != user:
                    raise ValidationError("You can only edit the records you created")
            else:
                raise ValidationError("You do not have permission to edit records.")
        return super().write(vals)
