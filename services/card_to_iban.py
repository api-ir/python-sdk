"""
API.IR Python SDK — سرویس تبدیل کارت به شبا

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardToIban"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def card_to_iban(
    card_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    سرویس تبدیل کارت به شبا

    با این وب سرویس می توانید مشخصات شبا یک کارت بانکی را دریافت نمایید

    :param card_number: cardNumber
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - name (str): نام
        - iban (str): شبا
        - bankName (str): نام بانک
    """
    return request(URL, {
        "cardNumber": card_number,
    }, timeout=timeout)
