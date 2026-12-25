"""
API.IR Python SDK
استعلام مشخصات کارت بانکی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/BankCardInfo"


def bank_card_info(card_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام نام دارنده، شماره شبا و شماره حساب از شماره کارت

    :param card_number: شماره کارت بانکی ۱۶ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["name"]
    """
    return request(URL, {
        "cardNumber": card_number,
    }, timeout)
