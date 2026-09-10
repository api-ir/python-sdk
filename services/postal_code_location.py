"""
API.IR Python SDK — سرویس دریافت لوکیشن با کدپستی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalCodeLocation"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def postal_code_location(
    postal_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    سرویس دریافت لوکیشن با کدپستی

    وب سرویس استعلام و دریافت لوکیشن با کد پستی، این وب سرویس نقش مهمی در تحویل و ارسال مرسولات پستی و راهنمایی پستی یا پیک دارد.

    :param postal_code: کد پستی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - mapUrl (str): لینک نمایش لوکیشن
        - lat (float): عرض جغرافیایی
        - long (float): طول جغرافیایی
    """
    return request(URL, {
        "postalCode": postal_code,
    }, timeout=timeout)
