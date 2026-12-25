"""
API.IR Python SDK
استعلام نمره منفی گواهینامه
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/DrivingScore"


def driving_score(
    national_code: str,
    mobile: str,
    license_number: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    استعلام نمره منفی گواهینامه و اجازه‌ی رانندگی

    :param national_code: کد ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param license_number: شماره گواهینامه
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["licenseNumber"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "licenseNumber": license_number,
    }, timeout)
