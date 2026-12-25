"""
API.IR Python SDK
وب سرویس قبض آب با جزئیات
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/WatterBillInfo"


def watter_bill_info(bill_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    وضعیت پرداخت قبض آب به‌همراه مشخصات مشترک

    :param bill_id: شناسه قبض
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["amount"]
    """
    return request(URL, {
        "billID": bill_id,
    }, timeout)
