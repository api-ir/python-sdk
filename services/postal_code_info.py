"""
API.IR Python SDK
سرویس استعلام کدپستی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalCodeInfo"


def postal_code_info(postal_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام آدرس دقیق یک کد پستی از پست

    :param postal_code: کد پستی ۱۰ رقمی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["address"]
    """
    return request(URL, {
        "postalCode": postal_code,
    }, timeout)
