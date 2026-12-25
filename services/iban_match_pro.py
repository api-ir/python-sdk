"""
API.IR Python SDK
تطبیق کد ملی با شبا پرو (سیاح)
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IbanMatchPro"


def iban_match_pro(national_code: str, iban: str, timeout: Optional[int] = None) -> ApiResult:
    """
    تطبیق شبا با کد ملی بدون تاریخ تولد (سیاح)

    :param national_code: کد ملی
    :param iban: شماره شبا ۲۶ نویسه‌ای با پیشوند IR
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "iban": iban,
    }, timeout)
