"""
API.IR Python SDK
ارسال پیامک خدماتی
https://api.ir
"""
from typing import List, Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/SendSms"


def send_sms(message: str, mobiles: List[str], timeout: Optional[int] = None) -> ApiResult:
    """
    ارسال انواع پیامک با خط اختصاصی و خدماتی به فهرستی از شماره‌ها

    :param message: متن پیامک
    :param mobiles: فهرست شماره‌های موبایل
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]
    """
    return request(URL, {
        "message": message,
        "mobiles": mobiles,
    }, timeout)
