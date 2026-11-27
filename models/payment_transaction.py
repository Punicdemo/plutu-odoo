# Part of Odoo. See LICENSE file for full copyright and licensing details.
import logging
import re
from odoo import _, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.payment_plutu import const

_logger = logging.getLogger(__name__)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    plutu_mobile_number = fields.Char(
        string="Mobile Number",
        help="Customer's mobile number for Plutu/T-Lync payment."
    )
    plutu_birth_year = fields.Char(
        string="Birth Year",
        help="Customer's birth year for Sadad payment."
    )
    plutu_process_id = fields.Char(
        string="Process ID",
        readonly=True,
        help="Process ID returned by Sadad API after sending OTP."
    )
    otp_code = fields.Char(
        string="OTP Code",
        help="One-Time Password sent to the customer's phone."
    )

    def _format_plutu_mobile_number(self, raw_number):
        """Format mobile number for Plutu (Libyan format: 09XXXXXXXX)."""
        if not raw_number:
            return None

        cleaned = re.sub(r'\D', '', raw_number)

        if cleaned.startswith('218'):
            cleaned = cleaned[3:]

        if not cleaned.startswith('0'):
            cleaned = '0' + cleaned

        if len(cleaned) != 10 or not cleaned.startswith('09'):
            raise ValidationError(_(
                "Invalid mobile number format for Plutu: '%s'. "
                "Please use a valid Libyan mobile number (e.g., 0912345678 or +218912345678)."
            ) % raw_number)

        return cleaned

    def _get_specific_rendering_values(self, processing_values):
        res = super()._get_specific_rendering_values(processing_values)
        if self.provider_code != 'plutu':
            return res

        _logger.info("Payment Method Name: %s", self.payment_method_id.name)
        base_url = self.provider_id.get_base_url().rstrip('/')

        method_code = self.payment_method_id.code

        # Plutu has no currency field: refuse a currency the service does not charge in,
        # otherwise e.g. 10 USD would be charged as 10 LYD.
        expected_currency = const.METHOD_CURRENCIES.get(method_code)
        if expected_currency and self.currency_id.name != expected_currency:
            raise ValidationError(_(
                "%(method)s only accepts payments in %(expected)s; this payment is in %(currency)s.",
                method=self.payment_method_id.name,
                expected=expected_currency,
                currency=self.currency_id.name,
            ))

        payload = {
            'amount': '%.2f' % self.amount,
            'invoice_no': self.reference,
            'return_url': base_url + '/payment/plutu/return',
            'callback_url': base_url + '/payment/plutu/webhook',
            'lang': 'ar' if (self.env.lang or self.partner_id.lang or '').startswith('ar') else 'en',
        }

        if method_code in const.METHODS_NEEDING_MOBILE:
            invoice = self.invoice_ids[:1]
            if invoice and invoice.partner_id:
                raw_mobile = self.plutu_mobile_number or invoice.partner_id.phone
            else:
                raw_mobile = self.plutu_mobile_number or self.partner_id.phone
            if not raw_mobile:
                raise ValidationError(_("A valid mobile number is required to process this payment."))
            payload['mobile_number'] = self._format_plutu_mobile_number(raw_mobile)

        payment_link_data = self.provider_id._plutu_make_request(
            f'transaction/{method_code}/confirm', payload=payload
        )
        return {'api_url': payment_link_data['result']['redirect_url']}

    def _extract_reference(self, provider_code, payment_data):
        """Override of `payment` to extract the reference from Plutu's payment data."""
        if provider_code != 'plutu':
            return super()._extract_reference(provider_code, payment_data)

        reference = payment_data.get('invoice_no')
        if not reference:
            raise ValidationError("Plutu: " + _("Received data with missing reference."))
        return reference

    def _extract_amount_data(self, payment_data):
        """Override of `payment` to extract the amount from Plutu's payment data."""
        if self.provider_code != 'plutu':
            return super()._extract_amount_data(payment_data)

        # T-Lync's customer return carries no amount; the server callback does. Skip the check
        # for messages without an amount (returning None tells Odoo to skip it).
        if payment_data.get('amount') in (None, ''):
            return None

        return {
            'amount': float(payment_data.get('amount', 0.0)),
            'currency_code': self.currency_id.name,
        }

    def _apply_updates(self, payment_data):
        """Override of `payment` to update the transaction based on Plutu's payment data."""
        if self.provider_code != 'plutu':
            return super()._apply_updates(payment_data)

        # T-Lync's customer return has no "gateway" field, so rely on approved/canceled.
        # Plutu sends approved as 1/0 (number or text): only exactly 1 means paid.
        if str(payment_data.get('approved', '')).strip().lower() in ('1', 'true'):
            self._set_done()
            _logger.info("Plutu: Payment approved for transaction %s.", self.reference)
        elif str(payment_data.get('canceled', '')).strip().lower() in ('1', 'true'):
            self._set_canceled()
            _logger.info("Plutu: Payment canceled for transaction %s.", self.reference)
        else:
            self._set_pending()
