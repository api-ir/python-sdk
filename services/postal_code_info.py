"""
API.IR Python SDK — سرویس استعلام کدپستی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalCodeInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def postal_code_info(
    postal_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    سرویس استعلام کدپستی

    با این وب سرویس می توانید با داشتن کد پستی آدرس دقیق آن را از پست استعلام کنید

    :param postal_code: کد پستی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - province (str): استان
        - city (str): شهر
        - town (str): شهرستان / بخش
        - district (str): منطقه / ناحیه
        - street (str): خیابان اصلی
        - street2 (str): خیابان فرعی / کوچه
        - number (str): پلاک
        - floor (str): طبقه
        - sideFloor (str): جهت طبقه (مثلاً شرقی یا غربی)
        - buildingName (str): نام ساختمان
        - description (str): توضیحات تکمیلی
        - address (str): آدرس
    """
    return request(URL, {
        "postalCode": postal_code,
    }, timeout=timeout)
