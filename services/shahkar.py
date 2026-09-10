"""
API.IR Python SDK — احراز هویت شاهکار

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Shahkar"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def shahkar(
    national_code: str,
    mobile: str,
    is_company: bool,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    احراز هویت شاهکار

    وب سرویس شاهکار تطبیق کد ملی با شماره موبایل را استعلام می نماید. در این نسخه دیتا به صورت رمز شده استعلام می گردد. همچنین امکان استعلام شناسه ملی و سیم کارت اشخاص حقوقی هم دارد

    :param national_code: کد ملی یا شناسه ملی
    :param mobile: موبایل با فرمت 09120001111
    :param is_company: حقوقی یا حقیقی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "isCompany": is_company,
    }, timeout=timeout)
