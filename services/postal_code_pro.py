"""
API.IR Python SDK — سرویس استعلام کدپستی نسخه Pro

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalCodePro"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def postal_code_pro(
    postal_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    سرویس استعلام کدپستی نسخه Pro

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
        - mapUrl (str): لینک نمایش لوکیشن
        - lat (float): عرض جغرافیایی
        - long (float): طول جغرافیایی
    """
    return request(URL, {
        "postalCode": postal_code,
    }, timeout=timeout)
