"""
API.IR Python SDK — احراز ویدئویی بایومتریک

https://api.ir
"""

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VideoVerify"

# مهلت پیش‌فرض این سرویس به ثانیه — ارسال ویدئوی Base64 تا ۵ مگابایت و پردازش بایومتریک زمان‌بر
TIMEOUT = 120


def video_verify(
    national_code: str,
    birth_date: str,
    serial_number: str,
    video_base64: str,
    speech_text: str,
    matching_threshold: int = 80,
    liveness_threshold: int = 80,
    speech_threshold: int = 50,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    احراز ویدئویی بایومتریک

    احراز هویت بایومتریک +Live، نوعی احراز بایومتریک ویدئویی است که فیلم کوتاه از چهره فرد گرفته شده و با اطلاعات هویتی و تصویر کارت ملی وی مقایسه می گردد و در نهایت تطبیق انها اعلام می شود و زنده سنجی کاربر را انجام می دهد + امکان خواندن متنی به جهت آگاهی کاربر و اعلام کاربر را دارد

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد به فرمت : 1370/1/1
    :param serial_number: سریال پشت کارت ملی یا رهیگیری رسید کارت ملی
    :param video_base64: ویدئوی سلفی کاربر به صورت بیس64 و حداکثر 5مگابایت
    :param speech_text: متنی تصادفی که فرد در زمان ضبط می خواند و از متد VideoSpeechText دریافت کنید
    :param matching_threshold: حد آستانه تطبیق چهره (اختیاری؛ پیش‌فرض 80)
    :param liveness_threshold: حد آستانه زنده سنجی (اختیاری؛ پیش‌فرض 80)
    :param speech_threshold: حد آستانه تطبیق گفتار (اختیاری؛ پیش‌فرض 50)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — ارسال ویدئوی Base64 تا ۵ مگابایت و پردازش بایومتریک زمان‌بر
    :return: مقدار data یک dict با کلیدهای زیر است:
        - matchingScore (int): میزان تطبیق چهره
        - isMatch (bool): تطبیق
        - livenessScore (int): میزان تطبیق زنده سنجی
        - isLiveness (bool): زنده بودن
        - speechScore (int): میزان تطبیق گفتار
        - isSpeechMatched (bool): تطبیق گفتار
        - isPassed (bool): نتیجه نهایی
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
    }, timeout=timeout)
