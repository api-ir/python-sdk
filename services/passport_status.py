"""
API.IR Python SDK
استعلام وضعیت پاسپورت
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PassportStatus"


def passport_status(national_code: str, mobile: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اعتبار و وضعیت گذرنامه‌ی فرد

    :param national_code: کد ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["passportStatus"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout)
