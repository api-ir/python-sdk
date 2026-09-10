"""
API.IR Python SDK — Echo

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/Sandbox/Echo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def echo(
    name: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    Echo

    این وب سرویس برای تمرین، تست، دیباگ و پیاده سازی صحیح و رایگان وب سرویس ها قبل از پیاده سازی عملیاتی می باشد و ساختار آن با دیگر وب سرویس ها یکسان در نظر گرفته شده که بتوانید به آسانی تست و پیاده سازی اولیه را انجام دهید

    :param name: نام شما؟
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - greeting (str): دیتا نمونه رشته ای : پیام خوش‌آمدگویی
        - job (str): دیتا نمونه رشته ای : شغل
        - quirks (list[str]): دیتا نمونه لیست : خصوصیات
        - tokenStatus (bool): دیتا نمونه بولین : وضعیت توکن/کلید
    """
    return request(URL, {
        "name": name,
    }, timeout=timeout)
