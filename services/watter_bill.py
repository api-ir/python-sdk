"""
API.IR Python SDK
وب سرویس قبض آب
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/WatterBill"


def watter_bill(bill_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    بررسی وضعیت پرداخت و بدهی قبض آب

    :param bill_id: شناسه قبض
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["amount"]
    """
    return request(URL, {
        "billID": bill_id,
    }, timeout)
