"""
API.IR Python SDK
تطبیق کد ملی با شبا
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IbanMatch"


def iban_match(national_code: str, birth_date: str, iban: str, timeout: Optional[int] = None) -> ApiResult:
    """
    اطمینان از تعلق شماره شبا به کد ملی مشتری

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد شمسی با قالب 1370/1/1
    :param iban: شماره شبا ۲۶ نویسه‌ای با پیشوند IR
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
        "iban": iban,
    }, timeout)
