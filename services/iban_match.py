"""
API.IR Python SDK — تطبیق کد ملی با شبا

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IbanMatch"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def iban_match(
    national_code: str,
    birth_date: str,
    iban: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تطبیق کد ملی با شبا

    با وب سرویس استعلام تطبیق کد ملی با شبا می توانید مطمئن شوید که شبا دریافتی متعلق به کد ملی مشتری باشد.

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد به فرمت : 1370/1/1
    :param iban: شماره شبا 26 رقمی به فرمت IR000000000000000000000000
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
        "iban": iban,
    }, timeout=timeout)
