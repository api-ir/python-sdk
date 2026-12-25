"""
API.IR Python SDK
استعلام اگهی های روزنامه رسمی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyNewspapers"


def company_newspapers(national_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام آگهی‌های منتشرشده‌ی شرکت در روزنامه‌های رسمی

    :param national_id: شناسه ملی شرکت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: فهرست نتیجه در result["data"]
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout)
