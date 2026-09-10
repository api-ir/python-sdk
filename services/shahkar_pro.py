"""
API.IR Python SDK — احراز هویت شاهکار Pro

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ShahkarPro"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def shahkar_pro(
    national_code: str,
    mobile: str,
    is_company: bool,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    احراز هویت شاهکار Pro

    وب سرویس شاهکار پرو تطبیق کد ملی با شماره موبایل را استعلام می نماید. در این نسخه دیتا به صورت رمز شده استعلام می گردد. همچنین امکان استعلام شناسه ملی و سیم کارت اشخاص حقوقی هم دارد. تفاوت کلیدی آن با نسخه شاهکار در پایداری بالاتر ان به دلیل تفاوت آن در معماری ارتباطی ان است و مناسب کسب و کار های سازمان ها و کسب و کار های بزرگ است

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
