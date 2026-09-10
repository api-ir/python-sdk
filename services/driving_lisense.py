"""
API.IR Python SDK — استعلام گواهینامه رانندگی قدیم

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/DrivingLisense"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def driving_lisense(
    national_code: str,
    mobile: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام گواهینامه رانندگی قدیم

    وب سرویس استعلام گواهینامه رانندگی، این امکان را به شما می دهد که اعتبار گواهینامه فرد را بررسی کنید

    :param national_code: کد ملی یا شناسه ملی
    :param mobile: موبایل با فرمت 09120001111
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - lisenses (list[dict] با کلیدهای nationalCode، firstName، lastName، title، requestDate، confirmDate، printDate، postalBarcode، rahvarStatus، lisenseNumber، validYears): گواهینامه ها
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout=timeout)
