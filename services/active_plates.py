"""
API.IR Python SDK
استعلام پلاک های فعال
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ActivePlates"


def active_plates(national_code: str, mobile: str, timeout: Optional[int] = None) -> ApiResult:
    """
    فهرست پلاک‌های فعال فرد با وضعیت فک و تاریخ

    :param national_code: کد ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: فهرست نتیجه در result["data"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout)
