"""
API.IR Python SDK
وب سرویس دریافت IP برنامه (کلاینت)
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MyIP"


def my_ip(timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت IP برنامه برای بررسی اتصال و تنظیم محدودیت IP کلیدها

    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]
    """
    return request(URL, {}, timeout)
