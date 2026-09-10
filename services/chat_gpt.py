"""
API.IR Python SDK — وب سرویس Chat GPT

https://api.ir
"""

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChatGPT"

# مهلت پیش‌فرض این سرویس به ثانیه — پردازش متن با مدل زبانی، پردازش زمان‌بر
TIMEOUT = 120


def chat_gpt(
    command: str,
    data: str,
    temperature: float = 1.0,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس Chat GPT

    این وب سرویس gpt ورژن 4 است که دسترسی ان برای ایرانیان با محدودیت هایی روبرو شده که از این طریق می توانید از ان استفاده کنید

    :param command: command
    :param data: data
    :param temperature: temperature (اختیاری؛ پیش‌فرض 1.0)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — پردازش متن با مدل زبانی، پردازش زمان‌بر
    :return: مقدار data از نوع str است
    """
    return request(URL, {
        "command": command,
        "data": data,
        "temperature": temperature,
    }, timeout=timeout)
