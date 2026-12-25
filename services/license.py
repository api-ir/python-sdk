"""
API.IR Python SDK
استعلام اعتبار مجوز شغلی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/License"


def license(tracking_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اعتبار مجوز شغلی (پروانه کسب) با کد پیگیری

    :param tracking_code: کد پیگیری مجوز
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["title"]
    """
    return request(URL, {
        "trackingCode": tracking_code,
    }, timeout)
