"""
API.IR Python SDK
استعلام تاریخچه پلاک
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PlateHistory"


def plate_history(national_code: str, plate_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    تاریخچه‌ی پلاک، مدل خودرو و تاریخ نصب و فک

    :param national_code: کد ملی
    :param plate_number: پلاک خودرو
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["plateHistory"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "plateNumber": plate_number,
    }, timeout)
