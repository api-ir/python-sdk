"""
API.IR Python SDK
وب سرویس بگراند پویا برنامه
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Wallpaper"


def wallpaper(timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت روزانه‌ی تصویر پس‌زمینه‌ی جدید برای نرم‌افزار یا سایت

    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]
    """
    return request(URL, {}, timeout)
