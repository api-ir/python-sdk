"""
API.IR Python SDK
وب سرویس استعلام جمعی خلافی خودرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleViolationSummary"


def vehicle_violation_summary(
    national_code: str,
    mobile: str,
    plate_number: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    استعلام جمع خلافی‌های خودرو با شناسه قبض و پرداخت

    :param national_code: کد ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param plate_number: پلاک خودرو
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["warningPrice"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "plateNumber": plate_number,
    }, timeout)
