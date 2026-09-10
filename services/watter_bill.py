"""
API.IR Python SDK — وب سرویس قبض آب

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/WatterBill"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def watter_bill(
    bill_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس قبض آب

    وضعیت پرداخت قبوض آب مشترکین را بررسی و اطلاعات دقیق از بدهی‌ها و پرداخت‌های انجام‌شده ارائه می‌دهد. این سرویس برای تسهیل مدیریت پرداخت‌ها و جلوگیری از قطعی خدمات آب کاربرد دارد.

    :param bill_id: شناسه قبض
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - amount (int): مبلغ
        - billID (str): شناسه قبض
        - payID (str): شناسه پرداخت
        - date (str): تاریخ
    """
    return request(URL, {
        "billID": bill_id,
    }, timeout=timeout)
