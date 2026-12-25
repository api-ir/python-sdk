"""
API.IR Python SDK
تبدیل متن به صوت با هوش مصنوعی بومی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TextToSpeech"


def text_to_speech(text: str, male: bool, tts_engine: int, timeout: Optional[int] = None) -> ApiResult:
    """
    تبدیل متن کوتاه به صوت با هوش مصنوعی بومی

    :param text: متن کوتاه برای تبدیل به صوت
    :param male: صدای گوینده‌ی آقا True و خانم False
    :param tts_engine: موتور تبدیل؛ مقدارها در نکته آمده است
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]
    """
    return request(URL, {
        "text": text,
        "male": male,
        "ttsEngine": tts_engine,
    }, timeout)
