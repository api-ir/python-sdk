"""
API.IR Python SDK
استعلام تعداد چک برگشتی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidCheque"


def unpaid_cheque(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام تعداد و مبلغ چک‌های برگشتی (سطح ۲)

    :param national_code: کد ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["count"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
