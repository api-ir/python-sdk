"""
API.IR Python SDK
استعلام پلاک های فعال پرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ActivePlatesPro"


def active_plates_pro(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    فهرست پلاک‌های فعال فرد فقط با کد ملی، همراه با محل شماره‌گذاری

    :param national_code: کد ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: فهرست نتیجه در result["data"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
