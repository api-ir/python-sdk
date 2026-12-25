"""
API.IR Python SDK
استعلام وضعیت اتباع
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/NationalityStatus"


def nationality_status(code: str, code_type: int, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اعتبار کارت اتباع از مراجع انتظامی

    :param code: کد تبعه، متناسب با codeType
    :param code_type: نوع کد؛ مقدارها در نکته آمده است
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["firstName"]
    """
    return request(URL, {
        "code": code,
        "codeType": code_type,
    }, timeout)
