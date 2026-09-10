"""
API.IR Python SDK — وب سرویس OTP پیامکی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/SmsOTP"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def sms_otp(
    code: str,
    mobile: str,
    template: int = 1,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس OTP پیامکی

    برای ارسال کد یا رمز پیامکی به تمامی شماره ها دیگه به خط خدماتی یا خرید پنل پیامکی نیازی ندارید. کدهای شما از بهترین و سریع ترین شبکه پیامکی با خط 8 رقمی رند به تمامی شماره ها ارسال می شود.

    :param code: کد یا OTP
    :param mobile: موبایل به فرمت 09121112222
    :param template: کد=0 کد ورود=1 کد تایید=2 رمز=3 رمز ورود=4 و برای افزودن نام به انتها پیامک به پشتیبانی پیام دهید (اختیاری؛ پیش‌فرض 1)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "code": code,
        "mobile": mobile,
        "template": template,
    }, timeout=timeout)
