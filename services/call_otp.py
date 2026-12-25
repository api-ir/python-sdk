"""
API.IR Python SDK
وب سرویس OTP تلفنی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CallOTP"


def call_otp(code: str, number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    اعلام کد یک‌بارمصرف از طریق تماس تلفنی، پشتیبان پیامک

    :param code: کد یک‌بارمصرف
    :param number: شماره موبایل یا تلفن ثابت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تماس ثبت شد
    """
    return request(URL, {
        "code": code,
        "number": number,
    }, timeout)
