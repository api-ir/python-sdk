"""
API.IR Python SDK
استعلام نام دارنده شبا
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IbanInfo"


def iban_info(iban: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام نام شخص، نام بانک و فعال بودن شبا

    :param iban: شماره شبا ۲۶ نویسه‌ای با پیشوند IR
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["name"]
    """
    return request(URL, {
        "iban": iban,
    }, timeout)
