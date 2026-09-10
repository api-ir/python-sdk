"""
API.IR Python SDK — استعلام وضعیت اتباع

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/NationalityStatus"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def nationality_status(
    code: str,
    code_type: int,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام وضعیت اتباع

    این وب سرویس اطلاعات کارت اتباع را از مراجع انتظامی استعلام می نماید و اعتبار کارت اتباع را مشخص می نماید.

    :param code: کد
    :param code_type: کد شناسایی تبعه=1 فیدا=2 شناسه فراگیر ناجا=3 کد یکتا=4
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - id (int): شناسه
        - uniqeCode (int): کد یکتا
        - fidaCode (int): کد فیدا
        - birthDate (str): تاریخ تولید میلادی
        - birthDatePersian (str): تاریخ تولد شمسی
        - firstName (str): نام
        - lastName (str): نام خانوادگی
        - fatherName (str): نام پدر
        - grandFatherName (str): نام پدر بزرگ
        - gender (int): جنسیت
        - provinceID (int): شناسه استان
        - province (str): نام استان
        - nationalityID (int): شناسه ملیت
        - nationalityName (str): نام ملیت
        - status (int): وضعیت
        - familyID (int): شناسه خانواده
        - exit (bool): خروج؟
        - identityCode (int): کد شناسایی
        - relative (int)
        - education (int): تحصیلات
        - isActive (bool): فعال
        - deleteAt (str): حذف شده؟
    """
    return request(URL, {
        "code": code,
        "codeType": code_type,
    }, timeout=timeout)
