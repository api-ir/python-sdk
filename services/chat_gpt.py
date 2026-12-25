"""
API.IR Python SDK
وب سرویس Chat GPT
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChatGPT"


def chat_gpt(
    command: str,
    data: str,
    temperature: Optional[float] = None,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    دسترسی به GPT نسخه ۴ برای پردازش متن

    :param command: نام دستور
    :param data: متن ورودی
    :param temperature: مقدار temperature مدل، عدد اعشاری
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]
    """
    return request(URL, {
        "command": command,
        "data": data,
        "temperature": temperature,
    }, timeout)
