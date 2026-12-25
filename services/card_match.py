"""
API.IR Python SDK
تطبیق کد ملی با کارت بانکی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardMatch"


def card_match(
    national_code: str,
    birth_date: str,
    card_number: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    اطمینان از تعلق کارت بانکی به کد ملی مشتری

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد شمسی با قالب 1370/1/1
    :param card_number: شماره کارت بانکی ۱۶ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
        "cardNumber": card_number,
    }, timeout)
