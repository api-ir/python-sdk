"""
API.IR Python SDK
استعلام معافیت تحصیلی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/EducationalExemption"


def educational_exemption(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام وضعیت معافیت تحصیلی و تاریخ شروع و پایان آن

    :param national_code: کد ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["requestStatusDescription"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
