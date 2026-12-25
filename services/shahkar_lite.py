"""
API.IR Python SDK
احراز هویت شاهکار Lite
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ShahkarLite"


def shahkar_lite(national_code: str, mobile: str, timeout: Optional[int] = None) -> ApiResult:
    """
    نسخه Lite شاهکار؛ تطبیق کد ملی با موبایل، مناسب کسب‌وکارهای کوچک

    :param national_code: کد ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout)
