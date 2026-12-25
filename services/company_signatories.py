"""
API.IR Python SDK
استعلام صاحبین حق امضا شرکت‌ها
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanySignatories"


def company_signatories(national_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    فهرست صاحبان حق امضای شرکت طبق روزنامه رسمی

    :param national_id: شناسه ملی شرکت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["title"]
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout)
