"""
API.IR Python SDK — وب سرویس تماس تلفنی

https://api.ir
"""

from typing import List

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Call"

# مهلت پیش‌فرض این سرویس به ثانیه — ارسال گروهی تماس به فهرستی از شماره‌ها
TIMEOUT = 120


def call(
    voice_id: str,
    numbers: List[str],
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس تماس تلفنی

    این وب سرویس برای برقراری تماس با مشتری است با این وب سرویس می توانید پیام های طولانی را از طریق تماس به مشتری اعلام کنید. تماس تلفنی بلک لیست ندارد. به تمامی شماره های ثابت و همراه قابل ارسال است. امکان سفارشی سازی لهجه و گویش و موزیک پس زمینه را دارد و از اثر بخشی بالایی برخوردار است.

    :param voice_id: شناسه فایل صوتی
    :param numbers: لیستی از شماره موبایل ها یا تلفن های ثابت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — ارسال گروهی تماس به فهرستی از شماره‌ها
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "voiceID": voice_id,
        "numbers": numbers,
    }, timeout=timeout)
