"""
API.IR Python SDK — وب سرویس قبض برق با جزئیات

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PowerBillInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def power_bill_info(
    bill_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس قبض برق با جزئیات

    اطلاعات مربوط به وضعیت پرداخت قبوض برق + مشخصات مشترک را استعلام می نماید. این سرویس به مشترکین کمک می کند تا از وضعیت مصرف و پرداخت های خود به صورت دقیق مطلع شوند و مدیریت بهتری روی قبوض برق خود داشته باشند.

    :param bill_id: شناسه قبض
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - info (dict با کلیدهای ownerName، address، postalCode، usageType، meterNumber، fileNumber، city، capacity، previousReadDate، currentReadDate، currentConsumption، previousNumber، currentNumber)
        - print (str)
        - amount (int): مبلغ
        - billID (str): شناسه قبض
        - payID (str): شناسه پرداخت
        - date (str): تاریخ
    """
    return request(URL, {
        "billID": bill_id,
    }, timeout=timeout)
