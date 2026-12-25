"""
API.IR Python SDK
وب سرویس تماس تلفنی
https://api.ir
"""
from typing import List, Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Call"


def call(voice_id: str, numbers: List[str], timeout: Optional[int] = None) -> ApiResult:
    """
    برقراری تماس تلفنی و پخش پیام صوتی برای فهرستی از شماره‌ها

    :param voice_id: شناسه فایل صوتی
    :param numbers: فهرست شماره‌های موبایل یا تلفن ثابت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: مقدار result["data"] برابر True یعنی تماس ثبت شد
    """
    return request(URL, {
        "voiceID": voice_id,
        "numbers": numbers,
    }, timeout)
