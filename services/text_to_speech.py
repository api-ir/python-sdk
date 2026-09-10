"""
API.IR Python SDK — تبدیل متن به صوت با هوش مصنوعی بومی

https://api.ir
"""

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TextToSpeech"

# مهلت پیش‌فرض این سرویس به ثانیه — تولید فایل صوتی با هوش مصنوعی، پردازش زمان‌بر
TIMEOUT = 120


def text_to_speech(
    text: str,
    male: bool,
    tts_engine: int,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تبدیل متن به صوت با هوش مصنوعی بومی

    این وب سرویس تبدیل متن های کوتاه به صوت با هوش مصنوعی کاربرد دارد نکته مهم اینکه این هوش مصنوعی بومی بوده در اینترنت ملی هم کار می کند و ارتباط بین المللی وابسته نیست

    :param text: متن پیام
    :param male: صدای گوینده آقا باشد یا خیر؟
    :param tts_engine: موتور هوشمند=1 موتور با هوش مصنوعی بومی=2 هوش مصنوعی خارجی=3
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — تولید فایل صوتی با هوش مصنوعی، پردازش زمان‌بر
    :return: مقدار data از نوع str است
    """
    return request(URL, {
        "text": text,
        "male": male,
        "ttsEngine": tts_engine,
    }, timeout=timeout)
