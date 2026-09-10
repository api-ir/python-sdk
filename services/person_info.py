"""
API.IR Python SDK — استعلام مشخصات هویتی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PersonInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def person_info(
    national_code: str,
    birth_date: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام مشخصات هویتی

    این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین طور زنده بودن یک فرد را از ثبت احوال استعلام می نماید. (نیاز سطح مجوز trust level)

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد به فرمت : 1370/1/1
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - nationalCode (str): کد ملی استعلام شده
        - firstName (str): نام
        - lastName (str): نام خانوادگی
        - fatherName (str): نام پدر
        - gender (int): جنسیت (زن/مرد)
        - alive (bool): وضعیت حیات (زنده/مرده)
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
    }, timeout=timeout)
