"""
API.IR Python SDK — احراز هویت شاهکار Lite

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ShahkarLite"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def shahkar_lite(
    national_code: str,
    mobile: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    احراز هویت شاهکار Lite

    این وب سرویس نسخه Lite وب سرویس شاهکار است. شاهکار تطبیق کد ملی با شماره موبایل را استعلام می کند. تفاوت آن به نسخه اصلی شاهکار در قیمت و نوع ارسال دیتا است. در نسخه اصلی شاهکار دیتا به صورت رمز شده استعلام می گردد. این نسخه مناسب کسب و کار های کوچک می باشد.

    :param national_code: کد ملی
    :param mobile: موبایل با فرمت 09120001111
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout=timeout)
