"""
API.IR Python SDK — استعلام سامانه ثنا

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Sana"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def sana(
    national_code: str,
    is_company: bool,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام سامانه ثنا

    این وب سرویس با دریافت شماره شناسه ملی، وضعیت داشتن یا نداشتن شماره ثنا را استعلام کرده و نتیجه را به‌صورت فوری و دقیق اعلام می‌کند. این سرویس برای تایید ثبت‌نام در سیستم ثنا و دسترسی به اطلاعات مرتبط با آن کاربرد دارد.

    :param national_code: کد ملی یا شناسه ملی
    :param is_company: حقوقی یا حقیقی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "nationalCode": national_code,
        "isCompany": is_company,
    }, timeout=timeout)
