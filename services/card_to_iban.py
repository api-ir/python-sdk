"""
API.IR Python SDK
سرویس تبدیل کارت به شبا
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardToIban"


def card_to_iban(card_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت مشخصات شبای یک کارت بانکی

    :param card_number: شماره کارت بانکی ۱۶ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["iban"]
    """
    return request(URL, {
        "cardNumber": card_number,
    }, timeout)
