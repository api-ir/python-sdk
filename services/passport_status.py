"""
API.IR Python SDK — استعلام وضعیت پاسپورت

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PassportStatus"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def passport_status(
    national_code: str,
    mobile: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام وضعیت پاسپورت

    اگر در زمینه گردشگری فعالیت می کنید و می خواهید اعتبار پاسپورت فرد را چک کنید ، با این سرویس می توانید اعتبار یک پاسپورت را استعلام کنید

    :param national_code: کد ملی
    :param mobile: موبایل با فرمت 09120001111
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - hasRequest (bool): آیا درخواست گذرنامه ثبت شده است؟
        - requestStatus (str): وضعیت درخواست گذرنامه
        - requestDate (str): تاریخ ثبت درخواست
        - postalTrackingCode (str): کد رهگیری پستی
        - hasPassport (bool): آیا گذرنامه صادر شده است؟
        - passportNumber (str): شماره گذرنامه
        - issueDate (str): تاریخ صدور گذرنامه
        - expirationDate (str): تاریخ انقضای گذرنامه
        - passportStatus (str): وضعیت فعلی گذرنامه
        - personFound (bool): آیا فرد در سیستم یافت شد؟
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout=timeout)
