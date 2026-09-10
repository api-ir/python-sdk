"""
API.IR Python SDK — وب سرویس دریافت IP برنامه (کلاینت)

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MyIP"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def my_ip(timeout: int = TIMEOUT) -> ApiResult:
    """
    وب سرویس دریافت IP برنامه (کلاینت)

    شناسه IP شما را بر می گرداند و برای بررسی اتصال به اینترنت و تنظیمات دیگر کاربرد دارد و یا محدودیت IP روی کلید ها کاربرد دارد

    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع str است
    """
    return request(URL, {}, timeout=timeout)
