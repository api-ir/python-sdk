"""
API.IR Python SDK
وب سرویس تشخیص موقعیت IP
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IPLocation"


def ip_location(ip: str, timeout: Optional[int] = None) -> ApiResult:
    """
    دریافت موقعیت جغرافیایی یک IP

    :param ip: نشانی IP نسخه‌ی ۴
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["country"]
    """
    return request(URL, {
        "ip": ip,
    }, timeout)
