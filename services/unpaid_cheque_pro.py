"""
API.IR Python SDK
استعلام تعداد چک برگشتی پرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidChequePro"


def unpaid_cheque_pro(national_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام تعداد، مبلغ و فهرست چک‌های برگشتی با شعبه

    :param national_code: کد ملی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["chequeList"]
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout)
