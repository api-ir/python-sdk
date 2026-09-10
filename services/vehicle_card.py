"""
API.IR Python SDK — استعلام کارت و سند خودرو

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleCard"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def vehicle_card(
    national_code: str,
    plate_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام کارت و سند خودرو

    اطلاعات مربوط به کارت خودرو و سند مالکیت را ارائه می‌دهد تا صحت و اعتبار مدارک مالکیت وسیله نقلیه را تایید کند. این سرویس برای جلوگیری از جعل مدارک و تضمین اصالت خودرو در معاملات و نقل‌وانتقالات کاربردی است. فرمت صحیح پلاک درج پلاک به صورت 635ب11ایران20 است

    :param national_code: کد ملی
    :param plate_number: پلاک به فرمت : ایران 11 – 1111 ب 11
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - cardPostalBarcode (str): بارکد پستی کارت
        - cardStatus (dict با کلیدهای id، description)
        - cardIssuanceDate (str): تاریخ صدور کارت
        - cardPrintDate (str): تاریخ چاپ کارت
        - isSmart (bool): کارت هوشمند هست یا نه
        - cardType (dict با کلیدهای id، description)
        - documentStatus (int): وضعیت سند
        - documentIssuanceDate (str): تاریخ صدور سند
        - documentPrintDate (str): تاریخ چاپ سند
        - documentType (dict با کلیدهای id، description)
    """
    return request(URL, {
        "nationalCode": national_code,
        "plateNumber": plate_number,
    }, timeout=timeout)
