"""
API.IR Python SDK
وب سرویس قبض موبایل
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MobileBill"


def mobile_bill(mobile: str, timeout: Optional[int] = None) -> ApiResult:
    """
    بررسی وضعیت پرداخت و بدهی قبض موبایل

    :param mobile: شماره موبایل
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["amount"]
    """
    return request(URL, {
        "mobile": mobile,
    }, timeout)
