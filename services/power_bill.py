"""
API.IR Python SDK — وب سرویس قبض برق

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PowerBill"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def power_bill(
    bill_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس قبض برق

    اطلاعات مربوط به وضعیت پرداخت قبوض برق و بدهی‌های مشترک را ارائه می‌دهد. این سرویس به مشترکین کمک می‌کند تا از وضعیت مصرف و پرداخت‌های خود به‌صورت دقیق مطلع شوند و مدیریت بهتری روی قبوض برق خود داشته باشند.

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
