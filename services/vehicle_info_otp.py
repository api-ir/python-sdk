"""
API.IR Python SDK
سرویس رمز OTP دریافت مشخصات و مدل خودرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleInfoOtp"


def vehicle_info_otp(
    national_code: str,
    card_number: str,
    document_number: str,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    ارسال کد یک‌بارمصرف به مالک خودرو، پیش‌نیاز VehicleInfo

    :param national_code: کد ملی مالک خودرو
    :param card_number: شماره بارکد پشت کارت خودرو
    :param document_number: شماره سند خودرو
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه فقط با result["success"] مشخص می‌شود
    """
    return request(URL, {
        "nationalCode": national_code,
        "cardNumber": card_number,
        "documentNumber": document_number,
    }, timeout)
