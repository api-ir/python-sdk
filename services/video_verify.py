"""
API.IR Python SDK
احراز ویدئویی بایومتریک
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VideoVerify"


def video_verify(
    national_code: str,
    birth_date: str,
    serial_number: str,
    video_base64: str,
    speech_text: str,
    matching_threshold: Optional[int] = None,
    liveness_threshold: Optional[int] = None,
    speech_threshold: Optional[int] = None,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    احراز هویت بایومتریک ویدئویی با تطبیق چهره، زنده‌سنجی و گفتار

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد شمسی با قالب 1370/1/1
    :param serial_number: سریال پشت کارت ملی یا کد رهگیری رسید آن؛ دست‌کم ۵ نویسه
    :param video_base64: ویدئوی سلفی با قالب Base64، حداکثر ۵ مگابایت
    :param speech_text: متنی که کاربر هنگام ضبط ویدئو می‌خواند؛ دست‌کم ۱۰ نویسه
    :param matching_threshold: حد آستانه‌ی تطبیق چهره
    :param liveness_threshold: حد آستانه‌ی زنده‌سنجی
    :param speech_threshold: حد آستانه‌ی تطبیق گفتار
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["isPassed"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
        "serialNumber": serial_number,
        "videoBase64": video_base64,
        "speechText": speech_text,
        "matchingThreshold": matching_threshold,
        "livenessThreshold": liveness_threshold,
        "speechThreshold": speech_threshold,
    }, timeout)
