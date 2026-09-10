"""
API.IR Python SDK — استعلام نام دارنده شبا

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IbanInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def iban_info(
    iban: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام نام دارنده شبا

    با این وب سرویس می توانید نام شخص و نام بانک و وضعیت فعال بودن شبا بانکی را استعلام نمایید

    :param iban: شماره شبا 26 رقمی به فرمت IR000000000000000000000000
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - name (str): نام
        - bankName (str): نام بانک
        - active (bool): فعال است؟
    """
    return request(URL, {
        "iban": iban,
    }, timeout=timeout)
