"""
API.IR Python SDK — استعلام نام مالک کارت بانکی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CardInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def card_info(
    card_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام نام مالک کارت بانکی

    با این وب سرویس می توانید نام صاحب یک کارت بانکی را استعلام نمایید

    :param card_number: شماره کارت بانکی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - name (str): نام کارت
    """
    return request(URL, {
        "cardNumber": card_number,
    }, timeout=timeout)
