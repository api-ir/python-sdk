"""
API.IR Python SDK
تطبیق کارت بانکی با موبایل
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardMobileMatch"


def card_mobile_match(mobile: str, card_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    اطمینان از تعلق کارت بانکی به شماره موبایل مشتری

    :param mobile: شماره موبایل با قالب 09120001111
    :param card_number: شماره کارت بانکی ۱۶ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "mobile": mobile,
        "cardNumber": card_number,
    }, timeout)
