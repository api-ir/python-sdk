"""
API.IR Python SDK — استعلام مشخصات کارت بانکی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/BankCardInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def bank_card_info(
    card_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام مشخصات کارت بانکی

    با این وب سرویس می توانید از طریق شماره کارت، نام دارنده کارت + شماره شبا + شماره حساب را استعلام نمایید

    :param card_number: شماره کارت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - name (str): نام کارت
        - iban (str): شماره شبا
        - accountNumber (str): شماره حساب
    """
    return request(URL, {
        "cardNumber": card_number,
    }, timeout=timeout)
