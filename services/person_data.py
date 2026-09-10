"""
API.IR Python SDK — استعلام مشخصات هویتی 2

https://api.ir
"""

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PersonData"

# مهلت پیش‌فرض این سرویس به ثانیه — پاسخ شامل تصویر کارت ملی به‌صورت Base64 است
TIMEOUT = 120


def person_data(
    national_code: str,
    birth_date: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام مشخصات هویتی 2

    این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین طور زنده بودن یک فرد را همراه با عکس کارت ملی از ثبت احوال استعلام می نماید. (ارائه این سرویس به سازمان ها و شرکت ها با ارائه مجوز های لازم مقدور است)

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد به فرمت : 1370/1/1
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — پاسخ شامل تصویر کارت ملی به‌صورت Base64 است
    :return: مقدار data یک dict با کلیدهای زیر است:
        - nationalCode (str): کد ملی
        - firstName (str): نام
        - lastName (str): نام خانوادگی
        - fatherName (str): نام پدر
        - gender (int): جنسیت آقا=1 خانم=2
        - alive (bool): زنده بودن
        - imageBase64 (str): تصویر به فرمت base64 در صورت وجود
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
    }, timeout=timeout)
