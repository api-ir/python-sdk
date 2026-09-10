"""
API.IR Python SDK — استعلام مشخصات و مدل خودرو

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def vehicle_info(
    national_code: str,
    plate_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام مشخصات و مدل خودرو

    این سرویس با دریافت کد ملی و شماره پلاک شماره موتور ، شماره شاسی، شماره vin و مدل خودرو را بر می گرداند. پلاک را از سمت چپ به راست به ترتیب وارد کنید. ابتداد مقدار عددی بعد مقدار حرف بعد عدد 3 رقمی و بعد عدد دو رقمی مربوط به بخش ایران پلاک را وارد کنید. نمونه از چپ بخوانید : 11188ب12

    :param national_code: کد ملی
    :param plate_number: پلاک به فرمت : ایران 11 – 1111 ب 11
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - name (str): نام خودرو
        - engineNumber (str): شماره موتور
        - chassisNumber (str): شماره شاسی
        - vin (str): شماره VIN
        - model (int): مدل
    """
    return request(URL, {
        "nationalCode": national_code,
        "plateNumber": plate_number,
    }, timeout=timeout)
