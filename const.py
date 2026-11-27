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


# Customer-facing messages for Plutu error codes (docs.plutu.ly/api-documentation/errors).
# key: group -> (English, Arabic). The raw Plutu reply is only written to the log.
PLUTU_ERROR_GROUPS = {
    'AMOUNT_EXCEEDED_MAXIMUM': 'limit',
    'SANDBOX_TRANSACTION_LIMIT_EXCEEDED': 'limit',
    'INVALID_AMOUNT_FORMAT': 'amount',
    'AMOUNT_NOT_ALLOWED': 'amount',
    'INVALID_AMOUNT': 'amount',
    'NOT_ALLOWED_AMOUNT': 'amount',
    'CURRENCY_NOT_SUPPORTED': 'amount',
    'INVALID_INPUTS': 'inputs',
    'INVALID_MOBILE_NUMBER': 'mobile',
    'EMPTY_MOBILE_NUMBER': 'mobile',
    'NOT_SUBSCRIBED': 'mobile',
    'INVALID_INVOICE_AMOUNT_OR_NUMBER': 'duplicate',
    'EXCEED_MONTHLY_AMOUNT': 'customer_limit',
    'INSUFFICIENT_BALANCE': 'customer_limit',
    'PHONE_NUMBER_IS_LOCKED': 'customer_limit',
    'ALLOWED_ATTEMPTS_EXCEEDED': 'customer_limit',
    'CHECK_BANK_ACCOUNT': 'customer_limit',
    'MAINTENANCE_MODE': 'unavailable',
    'BACKEND_ERROR': 'unavailable',
    'BACKEND_SERVER_ERROR': 'unavailable',
    'TOO_MAY_REQUESTS': 'unavailable',
    'SERVICE_NOT_AVAILABLE': 'unavailable',
    'AUTH_ERROR': 'unavailable',
    'ADD_PAYMENT_ERROR': 'unavailable',
    'UNAUTHORIZED': 'setup',
    'DENIED_ACCESS_GATEWAY': 'setup',
    'MISSING_PARAMETER': 'setup',
    'FORBIDDEN_IP_ADDRESS': 'setup',
    'TEST_MODE_NOT_SUPPORTED': 'setup',
    'INACTIVE_API': 'setup',
    'INVALID_CREDENTIALS': 'setup',
    'UNAUTHORIZED_MERCHANT_ACCOUNT': 'setup',
    'INVALID_MERCHANT_CATEGORY': 'setup',
}

PLUTU_ERROR_MESSAGES = {
    'limit': (
        "This amount is above the online payment limit. Please contact us to pay it another way.",
        "المبلغ أعلى من الحد المسموح للدفع الإلكتروني. تواصل معنا للدفع بطريقة أخرى.",
    ),
    'amount': (
        "The payment amount could not be accepted. Please contact us.",
        "لم يتم قبول مبلغ الدفع. يرجى التواصل معنا.",
    ),
    'inputs': (
        "Some payment details are not valid. Check your mobile number and try again, or contact us.",
        "بعض بيانات الدفع غير صحيحة. تأكد من رقم هاتفك وحاول مرة أخرى، أو تواصل معنا.",
    ),
    'mobile': (
        "The mobile number is not valid for this payment method. Use a Libyan number (09XXXXXXXX) or choose another method.",
        "رقم الهاتف غير صالح لطريقة الدفع هذه. استخدم رقماً ليبياً (09XXXXXXXX) أو اختر طريقة أخرى.",
    ),
    'duplicate': (
        "A payment for this invoice was already started. Please wait a few minutes and refresh the page before trying again.",
        "تم بدء دفع لهذه الفاتورة من قبل. انتظر بضع دقائق وحدّث الصفحة قبل المحاولة مرة أخرى.",
    ),
    'customer_limit': (
        "Your bank or wallet refused this payment (balance or limit). Try another card or method.",
        "رفض المصرف أو المحفظة هذا الدفع (الرصيد أو الحد المسموح). جرّب بطاقة أو طريقة أخرى.",
    ),
    'unavailable': (
        "The payment service is temporarily unavailable. Please try again in a few minutes.",
        "خدمة الدفع غير متاحة مؤقتاً. يرجى المحاولة بعد بضع دقائق.",
    ),
    'setup': (
        "This payment method is not available right now. Please choose another method or contact us.",
        "طريقة الدفع هذه غير متاحة حالياً. اختر طريقة أخرى أو تواصل معنا.",
    ),
    'connection': (
        "Could not reach the payment service. Please try again in a few minutes.",
        "تعذر الاتصال بخدمة الدفع. يرجى المحاولة بعد بضع دقائق.",
    ),
    'other': (
        "The payment could not be started. Please try again or contact us.",
        "تعذر بدء عملية الدفع. حاول مرة أخرى أو تواصل معنا.",
    ),
}
