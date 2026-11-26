API_VERSION = '2024-01-01' 
DEFAULT_PAYMENT_METHODS_CODES = [
    'localbankcards',
    'tlync',
    'mpgs',
]
# Plutu has no currency field: each service charges one currency only (docs.plutu.ly).
# Local Bank Cards and T-Lync charge Libyan dinars; MPGS (Mastercard) charges US dollars.
METHOD_CURRENCIES = {
    'localbankcards': 'LYD',
    'tlync': 'LYD',
    'mpgs': 'USD',
}
# Methods that need the customer's Libyan mobile number.
METHODS_NEEDING_MOBILE = {'localbankcards', 'tlync'}
STATUS_MAPPING = {
    'draft': ('requires_confirmation', 'requires_action'),
    'pending': ('processing', 'pending'),
    'authorized': ('requires_capture',),
    'done': ('succeeded',),
    'cancel': ('canceled',),
    'error': ('requires_payment_method', 'failed',),
}
SUPPORTED_CURRENCIES = {
    'USD',
    'LYD'
}
PAYMENT_METHODS_MAPPING = {
    'bank_transfer': 'banktransfer',
}
