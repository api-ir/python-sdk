"""
API.IR Python SDK
استعلام اعضای هیئت مدیره
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyMembers"


def company_members(national_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    فهرست اعضای هیئت مدیره و سهامداران شرکت با سمت‌ها

    :param national_id: شناسه ملی شرکت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["boardMembers"]
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout)
