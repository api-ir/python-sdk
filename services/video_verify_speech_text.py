"""
API.IR Python SDK — دریافت متن تصادفی ورودی احراز ویدئویی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VideoVerifySpeechText"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def video_verify_speech_text(timeout: int = TIMEOUT) -> ApiResult:
    """
    دریافت متن تصادفی ورودی احراز ویدئویی

    این سرویس با هر بار اجرا متنی تصاوفی جهت خواندن در احراز ویدئویی تولید می کند

    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع str است
    """
    return request(URL, {}, timeout=timeout)
