"""
API.IR Python SDK — استعلام نمره منفی گواهینامه

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/DrivingScore"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def driving_score(
    national_code: str,
    mobile: str,
    license_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام نمره منفی گواهینامه

    اطلاعات مربوط به نمرات منفی ثبت‌شده روی گواهینامه رانندگی را ارائه می‌دهد. این سرویس به رانندگان و سازمان‌های مرتبط کمک می‌کند تا وضعیت تخلفات رانندگی و امتیاز باقی‌مانده گواهینامه را بررسی کنند.

    :param national_code: کد ملی
    :param mobile: شماره موبایل
    :param license_number: شماره گواهینامه
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - licenseNumber (str): شماره گواهینامه
        - negativeScore (int): امتیاز منفی گواهینامه
        - offenseCount (int): تعداد خلافی
        - rule (str): حکم یا قانون مرتبط با وضعیت گواهینامه
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "licenseNumber": license_number,
    }, timeout=timeout)
