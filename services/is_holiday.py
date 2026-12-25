"""
API.IR Python SDK
استعلام تعطیلی امروز
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IsHoliday"


def is_holiday(weekend: Optional[bool] = None, timeout: Optional[int] = None) -> ApiResult:
    """
    تعیین تعطیل بودن امروز برای اجرا یا توقف سرویس‌ها

    :param weekend: تعطیلات آخر هفته هم در نظر گرفته شود
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی امروز تعطیل است
    """
    return request(URL, {
        "weekend": weekend,
    }, timeout)
