"""
API.IR Python SDK — تطبیق کارت بانکی با موبایل

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardMobileMatch"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def card_mobile_match(
    mobile: str,
    card_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تطبیق کارت بانکی با موبایل

    با وب سرویس تطبیق موبایل با کارت بانکی می توانید از دریافت صحیح کارت ملی متعلق به مشتری مطمئن شوید.

    :param mobile: موبایل با فرمت 09120001111
    :param card_number: شماره کارت بانکی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "mobile": mobile,
        "cardNumber": card_number,
    }, timeout=timeout)
