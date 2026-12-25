"""
API.IR Python SDK
Echo
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/Sandbox/Echo"


def echo(name: str, timeout: Optional[int] = None) -> ApiResult:
    """
    تست و پیاده‌سازی رایگان با ساختاری یکسان با سایر وب‌سرویس‌ها

    :param name: نام شما
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["greeting"]
    """
    return request(URL, {
        "name": name,
    }, timeout)
