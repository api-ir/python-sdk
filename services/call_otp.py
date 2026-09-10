"""
API.IR Python SDK — وب سرویس OTP تلفنی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CallOTP"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def call_otp(
    code: str,
    number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس OTP تلفنی

    نرخ ارسال پیامک با خط خدماتی از بهترین شبکه پیامکی کمتر 95%است برای همین شرکت هایی مثل دیجیکالا و بانی مد ارسال کد تلفنی را به عنوان پشتیبان پیامک پیاده سازی کردند. بنابراین شما هم برای اینکه هیچ مشتری از دست ندهید می توانید این سرویس به عنوان پشتیبان ارسال کد های پیامکی پیاده سازی کنید.

    :param code: کد یکبار مصرف یا OTP
    :param number: شماره موبایل 09121112222 یا تلفن ثابت به فرمت 02122228888
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "code": code,
        "number": number,
    }, timeout=timeout)
