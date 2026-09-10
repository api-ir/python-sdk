"""
API.IR Python SDK — وب سرویس قبض گاز

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/GasBill"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def gas_bill(
    bill_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس قبض گاز

    وضعیت پرداخت و بدهی‌های قبوض گاز مشترکین را به‌صورت دقیق ارائه می‌کند. این سرویس برای کنترل مصرف، مدیریت پرداخت‌ها و جلوگیری از قطعی خدمات گاز کاربرد فراوان دارد.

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
