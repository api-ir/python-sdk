"""
API.IR Python SDK
وب سرویس OTP پیامکی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/SmsOTP"


def sms_otp(
    code: str,
    mobile: str,
    template: Optional[int] = None,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    ارسال کد یا رمز یک‌بارمصرف پیامکی به تمامی شماره‌ها

    :param code: کد یا رمز
    :param mobile: شماره موبایل با قالب 09120001111
    :param template: قالب پیامک؛ مقدارها در نکته آمده است
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی ارسال شد
    """
    return request(URL, {
        "code": code,
        "mobile": mobile,
        "template": template,
    }, timeout)
