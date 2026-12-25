"""
API.IR Python SDK
اعتبار سنجی ایمیل
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CheckEmail"


def check_email(email: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام صحت آدرس و فعال بودن یک ایمیل

    :param email: نشانی ایمیل
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی ایمیل معتبر است
    """
    return request(URL, {
        "email": email,
    }, timeout)
