"""
API.IR Python SDK — وب سرویس OTP تلفنی alt

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CallOTPalt"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def call_otp_alt(
    code: str,
    number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس OTP تلفنی alt

    تماس با قابلیت هایی که دارد به عنوان گزینه پشتیبان برای پیامک نیز می باشد. سرویس CallOTPalt با شبکه مجزا به عنوان گزینه پشتیبان سرویس CallOTP می باشد

    :param code: کد یکبار مصرف یا OTP
    :param number: شماره موبایل 09121112222 یا تلفن ثابت به فرمت 02122228888
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "code": code,
        "number": number,
    }, timeout=timeout)
