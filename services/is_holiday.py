"""
API.IR Python SDK — استعلام تعطیلی امروز

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IsHoliday"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def is_holiday(
    weekend: bool = True,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تعطیلی امروز

    این وب سرویس وضعیت تعطیل بودن امروز را تعیین می کند و برای اجرا یا توقف برخی سرویس ها در روز های تعطیل کاربرد دارد

    :param weekend: تعطیلات آخر هفته هم لحاظ شود؟ (اختیاری؛ پیش‌فرض True)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "weekend": weekend,
    }, timeout=timeout)
