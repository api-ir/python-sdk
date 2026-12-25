"""
API.IR Python SDK
استعلام دارنده اینماد
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Enamad"


def enamad(domain: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام وضعیت نماد اعتماد الکترونیکی یک وب‌سایت

    :param domain: نام دامنه
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["title"]
    """
    return request(URL, {
        "domain": domain,
    }, timeout)
