"""
API.IR Python SDK — اعتبار سنجی ایمیل

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CheckEmail"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def check_email(
    email: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    اعتبار سنجی ایمیل

    این وب سرویس صحت آدرس و فعال بودن یک ایمیل را استعلام می نماید

    :param email: ایمیل
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "email": email,
    }, timeout=timeout)
