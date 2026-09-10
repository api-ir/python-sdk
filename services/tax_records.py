"""
API.IR Python SDK — استعلام پرونده ها مالیاتی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TaxRecords"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def tax_records(
    inquiry_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام پرونده ها مالیاتی

    با استفاده از این سرویس می توانید پرونده یا پرونده های مالیاتی و وضعیت ثبت نام اشخاص حقیقی یا حقوقی را استعلام بگیرید . به این ترتیب می توانید امور مالی دقیق تر و بهتری داشته باشید

    :param inquiry_code: شماره ملی حقیقی/ شناسه ملی حقوقی/ شماره فراگیر/ شماره رهگیری/ شماره اقتصادی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - records (list[dict] با کلیدهای name، economicCode، registrationStatus، registrationStep): لیست پرونده ها
    """
    return request(URL, {
        "inquiryCode": inquiry_code,
    }, timeout=timeout)
