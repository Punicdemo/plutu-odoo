# Existing databases: the method records are noupdate, so set their currencies here.
from odoo import api, SUPERUSER_ID


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    lyd = env.ref('base.LYD', raise_if_not_found=False)
    usd = env.ref('base.USD', raise_if_not_found=False)
    for xmlid, currency in (
        ('payment_plutu.payment_method_localbankcards', lyd),
        ('payment_plutu.payment_method_tlync', lyd),
        ('payment_plutu.payment_method_mpgs', usd),
    ):
        method = env.ref(xmlid, raise_if_not_found=False)
        if method and currency:
            method.supported_currency_ids = [(6, 0, currency.ids)]
