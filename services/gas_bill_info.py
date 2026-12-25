"""
API.IR Python SDK
وب سرویس قبض گاز با جزئیات
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/GasBillInfo"


def gas_bill_info(bill_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    وضعیت پرداخت قبض گاز به‌همراه مشخصات اشتراک

    :param bill_id: شناسه اشتراک
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["amount"]
    """
    return request(URL, {
        "billID": bill_id,
    }, timeout)
