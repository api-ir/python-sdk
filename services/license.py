"""
API.IR Python SDK — استعلام اعتبار مجوز شغلی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/License"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def license(
    tracking_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام اعتبار مجوز شغلی

    با این وب سرویس می توانید اعتبار مجوز شغلی (پروانه کسب) شخصی یا شرکتی را استعلام بگیرید و از معتبر بودن مجوز صنفی اطمینان حاصل نمایید.

    :param tracking_code: کد پیگیری مجوز
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - title (str): عنوان مجوز
        - trackingCode (str): کد پیگیری مجوز
        - isuuer (str): صادر کننده مجوز
        - fullName (str): نام کامل
        - fatherName (str): نام پدر
        - nationalCode (str): کد ملی
        - phone (str): تلفن
        - issueDate (str): تاریخ صدور
        - expireDate (str): تاریخ انقضاء<
        - province (str): استان
        - city (str): شهر
        - address (str): آدرس
        - postalCode (str): کد پستی
    """
    return request(URL, {
        "trackingCode": tracking_code,
    }, timeout=timeout)
