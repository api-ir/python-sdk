"""
API.IR Python SDK
استعلام گواهینامه رانندگی جدید
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/DrivingLicense"


def driving_license(national_code: str, mobile: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اعتبار گواهینامه رانندگی (نسخه جدید)

    :param national_code: کد ملی یا شناسه ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["licenses"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout)
