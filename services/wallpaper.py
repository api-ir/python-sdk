"""
API.IR Python SDK — وب سرویس بگراند پویا برنامه

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Wallpaper"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def wallpaper(timeout: int = TIMEOUT) -> ApiResult:
    """
    وب سرویس بگراند پویا برنامه

    این وب سرویس به صورت روزانه تصاویر بک گراند جدیدی از سراسر جهان به شما نمایش می دهد که می تواند محیط نرم افزار و سایت شما را جذاب کند

    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع str است
    """
    return request(URL, {}, timeout=timeout)
