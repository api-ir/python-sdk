"""
API.IR Python SDK
احراز هویت شاهکار Pro
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ShahkarPro"


def shahkar_pro(
    national_code: str,
    mobile: str,
    is_company: bool,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    نسخه Pro شاهکار با پایداری بالاتر، مناسب سازمان‌ها و کسب‌وکارهای بزرگ

    :param national_code: کد ملی یا شناسه ملی
    :param mobile: شماره موبایل با قالب 09120001111
    :param is_company: شخص حقوقی True و شخص حقیقی False
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تطابق دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "isCompany": is_company,
    }, timeout)
