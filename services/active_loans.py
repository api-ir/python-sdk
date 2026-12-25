"""
API.IR Python SDK
استعلام تسهیلات فعال بانکی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ActiveLoans"


def active_loans(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام تسهیلات و وام‌های فعال، مانده بدهی و معوقات

    :param national_code: کد ملی یا شناسه ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["count"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
