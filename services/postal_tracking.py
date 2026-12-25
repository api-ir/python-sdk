"""
API.IR Python SDK
سرویس رهیگیری بسته پستی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalTracking"


def postal_tracking(tracking_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    پیگیری وضعیت و رویدادهای مرسوله‌ی پستی با کد رهگیری

    :param tracking_code: کد رهگیری مرسوله
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["details"]
    """
    return request(URL, {
        "trackingCode": tracking_code,
    }, timeout)
