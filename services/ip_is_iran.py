"""
API.IR Python SDK
وب سرویس تشخیص IP ایرانی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IPIsIran"


def ip_is_iran(ip: str, timeout: Optional[int] = None) -> ApiResult:
    """
    تشخیص ایرانی بودن IP کاربر

    :param ip: نشانی IP نسخه‌ی ۴
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی آی‌پی ایرانی است
    """
    return request(URL, {
        "ip": ip,
    }, timeout)
