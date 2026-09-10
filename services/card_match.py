"""
API.IR Python SDK — تطبیق کد ملی با کارت بانکی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardMatch"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def card_match(
    national_code: str,
    birth_date: str,
    card_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تطبیق کد ملی با کارت بانکی

    با وب سرویس تطبیق کد ملی با کارت بانکی می توانید از دریافت صحیح کارت ملی متعلق به مشتری مطمئن شوید

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد به فرمت : 1370/1/1
    :param card_number: شماره کارت بانکی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
        "cardNumber": card_number,
    }, timeout=timeout)
