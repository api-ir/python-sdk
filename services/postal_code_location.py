"""
API.IR Python SDK
سرویس دریافت لوکیشن با کدپستی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalCodeLocation"


def postal_code_location(postal_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت موقعیت جغرافیایی یک کد پستی

    :param postal_code: کد پستی ۱۰ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["mapUrl"]
    """
    return request(URL, {
        "postalCode": postal_code,
    }, timeout)
