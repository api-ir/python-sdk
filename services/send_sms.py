"""
API.IR Python SDK — ارسال پیامک خدماتی

https://api.ir
"""

from typing import List

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/SendSms"

# مهلت پیش‌فرض این سرویس به ثانیه — ارسال گروهی پیامک به فهرستی از شماره‌ها
TIMEOUT = 120


def send_sms(
    message: str,
    mobiles: List[str],
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    ارسال پیامک خدماتی

    این وب سرویس برای ارسال انواع پیامک به تمامی شماره ها با خط اختصاصی و خدماتی می باشد.

    :param message: متن پیامک
    :param mobiles: موبابل ها به صورت لیست
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — ارسال گروهی پیامک به فهرستی از شماره‌ها
    :return: مقدار data از نوع int است
    """
    return request(URL, {
        "message": message,
        "mobiles": mobiles,
    }, timeout=timeout)
