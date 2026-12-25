"""
API.IR Python SDK
استعلام تعداد چک برگشتی Lite
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidChequeLite"


def unpaid_cheque_lite(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام فقط تعداد چک‌های برگشتی فرد

    :param national_code: کد ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["count"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
