"""
API.IR Python SDK — سرویس رهیگیری بسته پستی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PostalTracking"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def postal_tracking(
    tracking_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    سرویس رهیگیری بسته پستی

    با سرویس استعلام مرسولات پستی می‌توانید وضعیت بسته‌های پستی خود را به‌سادگی و در هر لحظه مشاهده کنید. تنها کافی است کد پیگیری مرسوله را وارد کنید تا اطلاعات کامل شامل نوع ارسال، دفتر پست مبدا، مبدا و مقصد، فرستنده و گیرنده، وزن، هزینه و تمامی رویدادهای مسیر بسته از تولید بارکد تا تحویل نهایی برای شما نمایش داده شود. این سرویس با امنیت بالا و استفاده آسان، همه جزئیات حرکت بسته را در قالب یک پاسخ واضح و قابل فهم ارائه می‌دهد و مناسب افرادی است که می‌خواهند بدون پیچیدگی‌های فنی، بسته‌های خود را پیگیری کنند.

    :param tracking_code: کد رهیگیری مرسوله
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - postType (str): نوع ارسال
        - sourcePostOffice (str): دفتر پست مبدا
        - source (str): مبدا
        - destination (str): مقصد
        - senderName (str): فرستنده
        - receiverName (str): گیرنده
        - sourcePostalCode (str): کدپستی مبدا
        - destinationPostalCode (str): کدپستی مقصد
        - weight (str): وزن
        - totalAmount (str): هزینه
        - details (list[dict] با کلیدهای date، event، id، postalNode، time): جزئیات
    """
    return request(URL, {
        "trackingCode": tracking_code,
    }, timeout=timeout)
