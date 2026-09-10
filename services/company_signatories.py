"""
API.IR Python SDK — استعلام صاحبین حق امضا شرکت‌ها

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanySignatories"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def company_signatories(
    national_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام صاحبین حق امضا شرکت‌ها

    تایید قرارداد ها و امضاء اسناد تنها توسط امضاء دار معتبر است. این سرویس فهرست افرادی که طبق روزنامه رسمی در یک شرکت یا سازمان حق امضا دارند را مشخص می نماید.

    :param national_id: شناسه ملی شرکت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - allowedTopics (str): موضوعات مجاز
        - signholders (dict با کلیدهای obligatorySignature، normalSignature، obligatoryAndNormalSignature)
        - signatureFullText (str): متن کامل اگهی
        - newspaperDate (str): تاریخ روزنامه
        - newsletterDate (str): تاریخ نامه
        - title (str): نام شرکت
        - boardMembers (list[dict] با کلیدهای startDate، endDate، byNewsID، person، position): لیست اعضا سهام داران
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout=timeout)
