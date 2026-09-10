"""
API.IR Python SDK — استعلام تعداد چک برگشتی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidCheque"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def unpaid_cheque(
    national_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تعداد چک برگشتی

    در این نسخه علاوه بر تعداد چک ، مبلغ چک های برگشت خورده نیز استعلام می گردد. این سرویس به بانک‌ها و کسب‌وکارها کمک می‌کند تا ریسک اعتباری مشتریان را بهتر ارزیابی و مدیریت کنند و به نسبت نسخه Lite که فقط تعداد را بر می گرداند در ریسک اعتباری ارزیابی بهتری خواهد داشت. این سرویس به کسب و کارها در سطح 2 قابل ارائه است.

    :param national_code: کد ملی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - count (int): تعداد چک برگشتی
        - sumAmount (int): جمع مبلغ چک های برگشتی
        - sumBouncedAmount (int): جمع مبلغ برگشتی چک ها
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout=timeout)
