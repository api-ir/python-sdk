"""
API.IR Python SDK
وب سرویس قبض تلفن ثابت
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TelBill"


def tel_bill(tel: str, timeout: Optional[int] = None) -> ApiResult:
    """
    بررسی وضعیت پرداخت و بدهی قبض تلفن ثابت

    :param tel: شماره تلفن ثابت همراه با کد شهر
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["amount"]
    """
    return request(URL, {
        "tel": tel,
    }, timeout)
