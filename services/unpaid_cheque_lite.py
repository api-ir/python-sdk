"""
API.IR Python SDK — استعلام تعداد چک برگشتی Lite

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidChequeLite"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def unpaid_cheque_lite(
    national_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تعداد چک برگشتی Lite

    این سرویس به بانک ها و کسب وکارها کمک می کند تا ریسک اعتباری مشتریان را بهتر ارزیابی و مدیریت کنند. این نسخه از چک برگشتی نسخه Lite یا سبک آن بوده و فقط تعداد چک برگشتی فرد را استعلام می نماید. در نسخه های دیگر حسب سطح دسترسی بالاتر داده های بیشتری در خروجی نمایش داده می شود متفاوت است.

    :param national_code: کد ملی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - count (int): تعداد چک برگشتی
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout=timeout)
