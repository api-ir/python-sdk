"""
API.IR Python SDK — استعلام مشخصات چک صیادی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChequeInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def cheque_info(
    cheque_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام مشخصات چک صیادی

    با وب‌سرویس «استعلام شناسه چک صیادی»، می‌توانید اطلاعات کامل و دقیق چک‌ها را در عرض چند ثانیه دریافت کنید. کافی است شناسه چک را وارد کنید تا جزئیاتی مانند نام دارنده، شماره شبا، شماره سریال، تاریخ صدور و نوع چک به‌صورت امن و قابل اعتماد در اختیار شما قرار گیرد. این سرویس به کسب‌وکارها و افراد امکان می‌دهد تصمیمات مالی و تجاری خود را با سرعت، دقت و شفافیت کامل اتخاذ کنند و فرآیندهای مالی روزانه خود را سیستمی نمایند.

    :param cheque_id: شناسه چک صیاد
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - iban (str): شماره شبا دارنده چک
        - issuedDate (str): تاریخ صدور دسته چک
        - expirationDate (str): تاریخ انقضای دسته چک
        - serialNumber (str): شماره سریال
        - seriesNumber (str): شماره سری
        - chequeType (str): نوع چک (BANS: عادی، CHD: الکترونیک، CHS: موردی، CHT: بانکی)
        - branchCode (str): کد شعبه
        - name (str): نام و نام خانوادگی دارنده دسته چک
    """
    return request(URL, {
        "chequeID": cheque_id,
    }, timeout=timeout)
