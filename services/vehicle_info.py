"""
API.IR Python SDK
احراز مالکیت و مشخصات و مدل خودرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleInfo"


def vehicle_info(national_code: str, otp_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام مدل، سیستم، کاربری و رنگ خودرو با کد یک‌بارمصرف مالک

    :param national_code: کد ملی
    :param otp_code: کد یک‌بارمصرفی که VehicleInfoOtp برای مالک فرستاده است
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["model"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "otpCode": otp_code,
    }, timeout)
