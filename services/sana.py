"""
API.IR Python SDK
استعلام سامانه ثنا
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Sana"


def sana(national_code: str, is_company: bool, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام داشتن یا نداشتن شماره ثنا برای شخص حقیقی یا حقوقی

    :param national_code: کد ملی یا شناسه ملی
    :param is_company: شخص حقوقی True و شخص حقیقی False
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی ثبت‌نام ثنا دارد
    """
    return request(URL, {
        "nationalCode": national_code,
        "isCompany": is_company,
    }, timeout)
