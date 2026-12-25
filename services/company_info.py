"""
API.IR Python SDK
استعلام شخص حقوقی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyInfo"


def company_info(national_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اطلاعات ثبتی شخص حقوقی با شناسه ملی

    :param national_id: شناسه ملی شرکت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["name"]
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout)
