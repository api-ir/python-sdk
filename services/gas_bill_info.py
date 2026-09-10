"""
API.IR Python SDK — وب سرویس قبض گاز با جزئیات

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/GasBillInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def gas_bill_info(
    bill_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس قبض گاز با جزئیات

    وضعیت پرداخت و بدهی های قبوض گاز مشترکین به همراه مشخصات اشتراک را استعلام می نماید. این سرویس برای کنترل مصرف، مدیریت پرداخت ها و جلوگیری از قطعی خدمات گاز کاربرد فراوان دارد.

    :param bill_id: شناسه اشتراک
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
