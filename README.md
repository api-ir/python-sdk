<div dir="rtl">

# کیت توسعه‌ی رسمی Python برای api.ir

با این SDK وب‌سرویس‌های api.ir را در هر پروژه‌ی سمت سرور Python، مثل Django، Flask یا FastAPI، فراخوانی کنید.

نسخه‌ی `1.0.0`

**فهرست مطالب**

1. [معرفی api.ir](#۱-معرفی-apiir)
2. [ثبت‌نام و دریافت کلید](#۲-ثبتنام-و-دریافت-کلید)
3. [شروع سریع](#۳-شروع-سریع)
4. [قرارداد خروجی](#۴-قرارداد-خروجی)
5. [فهرست کامل وب‌سرویس‌ها](#۵-فهرست-کامل-وبسرویسها)
6. [راهنمای هر سرویس](#۶-راهنمای-هر-سرویس)
7. [سناریوهای پرکاربرد](#۷-سناریوهای-پرکاربرد)
8. [بررسی اتصال و کلید](#۸-بررسی-اتصال-و-کلید)
9. [مدیریت خطا](#۹-مدیریت-خطا)
10. [نکات امنیتی و عملیاتی](#۱۰-نکات-امنیتی-و-عملیاتی)
11. [پشتیبانی و منابع](#۱۱-پشتیبانی-و-منابع)

---

## ۱. معرفی api.ir

پلتفرم ابری **api.ir** وب‌سرویس‌های **احراز هویت، استعلام هویتی و بانکی، کد تایید (OTP) و پیامک** را یکجا و با **یک کلید یکپارچه** در اختیار کسب‌وکار شما می‌گذارد. همه‌ی سرویس‌ها **ساختار RESTful یکسان** دارند؛ یک بار متصل می‌شوید و هر قابلیت تازه را با چند خط کد به نرم‌افزارتان اضافه می‌کنید. با **پایداری بالای ۹۹.۹٪**، زیرساختی مطمئن برای رشد کسب‌وکارتان دارید. همین امروز بدون هزینه‌ی اولیه شروع کنید و فقط به اندازه‌ی مصرف بپردازید.

### ویژگی‌های کلیدی

- **پرداخت به‌ازای مصرف (PayAsYouGo)** که به‌ازای هر فراخوانی کسر می‌شود، و **نداشتن هزینه‌ی اولیه**
- **فعال‌سازی آنی و لحظه‌ای** پس از ساخت کلید در `https://p.api.ir`
- **سرویس‌های مدیریت‌شده با مدیریت لاگ** همه‌ی فراخوانی‌ها در پنل کاربری
- سرویس **Sandbox Echo** روی `https://s.api.ir/api/sandbox/echo` برای تست و پیاده‌سازی آسان
- **نمونه‌کدهای آماده برای تمامی زبان‌های برنامه‌نویسی و اکثر کتابخانه‌ها** از طریق `https://s.api.ir/code`
- ارائه‌ی **پروتکل OpenAPI به‌روز** به آدرس `https://s.api.ir/json` (همان ورودی ساخت این SDK)
- **مستندات تخصصی و حرفه‌ای** و **مستندات Postman** به آدرس `https://documenter.getpostman.com/view/40733477/2sAYJ7gJsi`
- ساخت **۵ کلید برای هر حساب کاربری به‌صورت رایگان** و اتصال **۵ نرم‌افزار یا پلتفرم**
- امکان **مدیریت IP و محدودیت برای هر کلید**
- استاندارد **Bearer Token** و ویژگی‌های بسیار دیگر که پیاده‌سازی و توسعه‌ی برنامه‌هایتان را جلو می‌اندازد
- **استاندارد پایداری بالای ۹۹.۹٪** با شفافیت — اطمینان از استفاده از یک **پلتفرم رده‌اول ایران**؛ در هر لحظه می‌توانید اپتایم سرویس‌ها را در `https://status.api.ir/status/api-ir` مشاهده نمایید

---

## ۲. ثبت‌نام و دریافت کلید

1. **ثبت‌نام:** در پنل کاربری `https://p.api.ir` حساب رایگان بسازید؛ هزینه‌ی اولیه ندارد.
2. **ساخت کلید:** در همان پنل یک کلید API بسازید. هر حساب **۵ کلید رایگان** دارد، کلید **آنی** فعال می‌شود و برای هر کلید می‌توانید **محدودیت IP** تعیین کنید.
3. **قرار دادن کلید در SDK:** کلید را کپی کنید و در متغیر محیطی `APIIR_TOKEN` قرار دهید، سپس به بخش ۳ بروید. اعتبار حساب و لاگ همه‌ی فراخوانی‌ها در همان پنل دیده می‌شود.

> برای هر نرم‌افزار یک کلید مجزا بسازید و پس از تحویل پروژه کلید را حذف کنید.

---

## ۳. شروع سریع

**پیش‌نیاز:** Python نسخه‌ی 3.10 به بالا

1. پوشه‌ی `apiir` را از مخزن یا فایل Release دریافت و نصب کنید:

</div>

```bash
git clone https://github.com/api-ir/python-sdk.git apiir
pip install ./apiir
```

<div dir="rtl">

2. کلید را در متغیر محیطی `APIIR_TOKEN` قرار دهید. هر سه تنظیم پیش از فراخوانی از کد هم قابل تغییرند:

</div>

```python
from apiir import config

config.TOKEN = "YOUR_API_TOKEN"
config.TIMEOUT = 90
config.SSL_VERIFY = True
```

<div dir="rtl">

3. نمونه‌ی زیر را اجرا کنید.

### نمونه کد شروع سریع

این نمونه بررسی می‌کند که کد ملی و شماره موبایل متعلق به یک نفر باشند:

</div>

```python
from apiir import shahkar

result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

### احراز هویت

کلید را در پنل `https://p.api.ir` بسازید و در متغیر محیطی `APIIR_TOKEN` یا متغیر `TOKEN` فایل `config.py` قرار دهید. SDK آن را در هدر `Authorization` همه‌ی درخواست‌ها می‌فرستد و هیچ سرویسی پارامتر کلید ندارد. کلید تنظیم‌نشده یا نامعتبر، خروجی ناموفق با کد `401` می‌دهد. کلید را فقط سمت سرور نگه دارید.

### تنظیم Timeout

مقدار سراسری **۹۰ ثانیه** است و با متغیر `TIMEOUT` در `config.py` تغییر می‌کند. برای تغییر آن در یک فراخوانی، آرگومان `timeout` را بر حسب ثانیه بدهید:

</div>

```python
result = shahkar("0010007700", "09120000000", False, timeout=20)
```

<div dir="rtl">

با پایان این زمان، خروجی ناموفق است و دلیل آن در `message` می‌آید؛ هیچ استثنایی پرتاب نمی‌شود.

### اعتبارسنجی SSL

مقدار `SSL_VERIFY` در `config.py` پیش‌فرض فعال است و برای همه‌ی سرویس‌ها یکسان اعمال می‌شود. راه‌حل درست خطای گواهی، به‌روزرسانی بسته‌ی `certifi` است.

> **هشدار:** خاموش کردن اعتبارسنجی SSL کلید و داده‌های شما را در معرض شنود قرار می‌دهد. فقط به‌صورت موقت و برای عیب‌یابی از آن استفاده کنید.

---

## ۴. قرارداد خروجی

همه‌ی سرویس‌ها در هر شرایطی یک `dict` با این چهار عضو برمی‌گردانند:

| عضو | نوع | معنا |
|---|---|---|
| `success` | `bool` | فقط وقتی `true` است که سرویس موفق اعلام کرده باشد |
| `code` | `int` | کد سرویس؛ پیش از دریافت پاسخ `0` |
| `message` | `str` یا `None` | پیام سرویس یا دلیل خطا؛ اگر سرویس پیامی نفرستد خالی است |
| `data` | هر نوع یا `None` | نتیجه‌ی سرویس؛ در حالت خطا معمولاً خالی |

> **همیشه اول `success` را بررسی کنید، سپس در صورت `None` نبودن `data`، مقدار آن را بخوانید.**

الگوی استاندارد استفاده:

</div>

```python
result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

data = result["data"]
```

<div dir="rtl">

موفق بودن یعنی درخواست پردازش شده است، نه مثبت بودن نتیجه. در سرویس‌های تطبیق، `success` برابر `true` و `data` برابر `false` یعنی «تطابق ندارد».

---

## ۵. فهرست کامل وب‌سرویس‌ها

همه‌ی ۷۲ سرویس به ترتیب مستندات رسمی:

| سرویس | نام فارسی | شرح مختصر | پیاده‌سازی |
|---|---|---|---|
| `Echo` | Echo | تست و پیاده‌سازی رایگان با ساختاری یکسان با سایر وب‌سرویس‌ها | [echo.py](services/echo.py) |
| `Shahkar` | احراز هویت شاهکار | تطبیق کد ملی با شماره موبایل؛ استعلام رمزشده، پشتیبانی از اشخاص حقوقی | [shahkar.py](services/shahkar.py) |
| `ShahkarLite` | احراز هویت شاهکار Lite | نسخه Lite شاهکار؛ تطبیق کد ملی با موبایل، مناسب کسب‌وکارهای کوچک | [shahkar_lite.py](services/shahkar_lite.py) |
| `ShahkarPro` | احراز هویت شاهکار Pro | نسخه Pro شاهکار با پایداری بالاتر، مناسب سازمان‌ها و کسب‌وکارهای بزرگ | [shahkar_pro.py](services/shahkar_pro.py) |
| `PersonInfo` | استعلام مشخصات هویتی | استعلام مشخصات هویتی و زنده بودن فرد با کد ملی و تاریخ تولد | [person_info.py](services/person_info.py) |
| `PersonData` | استعلام مشخصات هویتی 2 | استعلام مشخصات هویتی و زنده بودن به‌همراه عکس کارت ملی | [person_data.py](services/person_data.py) |
| `CardMatch` | تطبیق کد ملی با کارت بانکی | اطمینان از تعلق کارت بانکی به کد ملی مشتری | [card_match.py](services/card_match.py) |
| `CardMobileMatch` | تطبیق کارت بانکی با موبایل | اطمینان از تعلق کارت بانکی به شماره موبایل مشتری | [card_mobile_match.py](services/card_mobile_match.py) |
| `IbanMatch` | تطبیق کد ملی با شبا | اطمینان از تعلق شماره شبا به کد ملی مشتری | [iban_match.py](services/iban_match.py) |
| `IbanMatchPro` | تطبیق کد ملی با شبا پرو (سیاح) | تطبیق شبا با کد ملی بدون تاریخ تولد (سیاح) | [iban_match_pro.py](services/iban_match_pro.py) |
| `Call` | وب سرویس تماس تلفنی | برقراری تماس تلفنی و پخش پیام صوتی برای فهرستی از شماره‌ها | [call.py](services/call.py) |
| `CallOTP` | وب سرویس OTP تلفنی | اعلام کد یک‌بارمصرف از طریق تماس تلفنی، پشتیبان پیامک | [call_otp.py](services/call_otp.py) |
| `CallOTPalt` | وب سرویس OTP تلفنی alt | اعلام کد یک‌بارمصرف با تماس تلفنی روی شبکه‌ی مجزا، پشتیبان CallOTP | [call_otp_alt.py](services/call_otp_alt.py) |
| `SmsOTP` | وب سرویس OTP پیامکی | ارسال کد یا رمز یک‌بارمصرف پیامکی به تمامی شماره‌ها | [sms_otp.py](services/sms_otp.py) |
| `SendSms` | ارسال پیامک خدماتی | ارسال انواع پیامک با خط اختصاصی و خدماتی به فهرستی از شماره‌ها | [send_sms.py](services/send_sms.py) |
| `VideoVerify` | احراز ویدئویی بایومتریک | احراز هویت بایومتریک ویدئویی با تطبیق چهره، زنده‌سنجی و گفتار | [video_verify.py](services/video_verify.py) |
| `Enamad` | استعلام دارنده اینماد | استعلام وضعیت نماد اعتماد الکترونیکی یک وب‌سایت | [enamad.py](services/enamad.py) |
| `EducationalExemption` | استعلام معافیت تحصیلی | استعلام وضعیت معافیت تحصیلی و تاریخ شروع و پایان آن | [educational_exemption.py](services/educational_exemption.py) |
| `IsHoliday` | استعلام تعطیلی امروز | تعیین تعطیل بودن امروز برای اجرا یا توقف سرویس‌ها | [is_holiday.py](services/is_holiday.py) |
| `VehicleInfoOtp` | سرویس رمز OTP دریافت مشخصات و مدل خودرو | ارسال کد یک‌بارمصرف به مالک خودرو، پیش‌نیاز `VehicleInfo` | [vehicle_info_otp.py](services/vehicle_info_otp.py) |
| `VehicleInfo` | احراز مالکیت و مشخصات و مدل خودرو | استعلام مدل، سیستم، کاربری و رنگ خودرو با کد یک‌بارمصرف مالک | [vehicle_info.py](services/vehicle_info.py) |
| `Wallpaper` | وب سرویس بگراند پویا برنامه | دریافت روزانه‌ی تصویر پس‌زمینه‌ی جدید برای نرم‌افزار یا سایت | [wallpaper.py](services/wallpaper.py) |
| `IPLocation` | وب سرویس تشخیص موقعیت IP | دریافت موقعیت جغرافیایی یک IP | [ip_location.py](services/ip_location.py) |
| `CheckEmail` | اعتبار سنجی ایمیل | استعلام صحت آدرس و فعال بودن یک ایمیل | [check_email.py](services/check_email.py) |
| `IPIsIran` | وب سرویس تشخیص IP ایرانی | تشخیص ایرانی بودن IP کاربر | [ip_is_iran.py](services/ip_is_iran.py) |
| `MyIP` | وب سرویس دریافت IP برنامه (کلاینت) | دریافت IP برنامه برای بررسی اتصال و تنظیم محدودیت IP کلیدها | [my_ip.py](services/my_ip.py) |
| `BankAccountInfo` | استعلام شبا با شماره حساب | استعلام شماره شبای متعلق به یک شماره حساب بانکی | [bank_account_info.py](services/bank_account_info.py) |
| `BankCardInfo` | استعلام مشخصات کارت بانکی | استعلام نام دارنده، شماره شبا و شماره حساب از شماره کارت | [bank_card_info.py](services/bank_card_info.py) |
| `CardInfo` | استعلام نام مالک کارت بانکی | استعلام نام صاحب یک کارت بانکی | [card_info.py](services/card_info.py) |
| `CardToIban` | سرویس تبدیل کارت به شبا | دریافت مشخصات شبای یک کارت بانکی | [card_to_iban.py](services/card_to_iban.py) |
| `IbanInfo` | استعلام نام دارنده شبا | استعلام نام شخص، نام بانک و فعال بودن شبا | [iban_info.py](services/iban_info.py) |
| `CompanyInfo` | استعلام شخص حقوقی | استعلام اطلاعات ثبتی شخص حقوقی با شناسه ملی | [company_info.py](services/company_info.py) |
| `CompanyMembers` | استعلام اعضای هیئت مدیره | فهرست اعضای هیئت مدیره و سهامداران شرکت با سمت‌ها | [company_members.py](services/company_members.py) |
| `CompanyNewspapers` | استعلام اگهی های روزنامه رسمی | استعلام آگهی‌های منتشرشده‌ی شرکت در روزنامه‌های رسمی | [company_newspapers.py](services/company_newspapers.py) |
| `CompanySignatories` | استعلام صاحبین حق امضا شرکت‌ها | فهرست صاحبان حق امضای شرکت طبق روزنامه رسمی | [company_signatories.py](services/company_signatories.py) |
| `TaxRecords` | استعلام پرونده ها مالیاتی | استعلام پرونده‌های مالیاتی و وضعیت ثبت‌نام اشخاص حقیقی و حقوقی | [tax_records.py](services/tax_records.py) |
| `GeoToAddress` | تبدیل لوکیشن به آدرس | تبدیل مختصات جغرافیایی به استان، شهر و آدرس | [geo_to_address.py](services/geo_to_address.py) |
| `PostalCodeInfo` | سرویس استعلام کدپستی | استعلام آدرس دقیق یک کد پستی از پست | [postal_code_info.py](services/postal_code_info.py) |
| `PostalCodePro` | سرویس استعلام کدپستی نسخه Pro | استعلام آدرس دقیق کد پستی به‌همراه موقعیت جغرافیایی | [postal_code_pro.py](services/postal_code_pro.py) |
| `PostalTracking` | سرویس رهیگیری بسته پستی | پیگیری وضعیت و رویدادهای مرسوله‌ی پستی با کد رهگیری | [postal_tracking.py](services/postal_tracking.py) |
| `PostalCodeLocation` | سرویس دریافت لوکیشن با کدپستی | دریافت موقعیت جغرافیایی یک کد پستی | [postal_code_location.py](services/postal_code_location.py) |
| `ChatGPT` | وب سرویس Chat GPT | دسترسی به GPT نسخه ۴ برای پردازش متن | [chat_gpt.py](services/chat_gpt.py) |
| `TextToSpeech` | تبدیل متن به صوت با هوش مصنوعی بومی | تبدیل متن کوتاه به صوت با هوش مصنوعی بومی | [text_to_speech.py](services/text_to_speech.py) |
| `Sana` | استعلام سامانه ثنا | استعلام داشتن یا نداشتن شماره ثنا برای شخص حقیقی یا حقوقی | [sana.py](services/sana.py) |
| `UnpaidCheque` | استعلام تعداد چک برگشتی | استعلام تعداد و مبلغ چک‌های برگشتی (سطح ۲) | [unpaid_cheque.py](services/unpaid_cheque.py) |
| `UnpaidChequeLite` | استعلام تعداد چک برگشتی Lite | استعلام فقط تعداد چک‌های برگشتی فرد | [unpaid_cheque_lite.py](services/unpaid_cheque_lite.py) |
| `UnpaidChequePro` | استعلام تعداد چک برگشتی پرو | استعلام تعداد، مبلغ و فهرست چک‌های برگشتی با شعبه | [unpaid_cheque_pro.py](services/unpaid_cheque_pro.py) |
| `ChequeColor` | استعلام رنگ چک صیادی | استعلام رنگ چک صیادی برای سنجش ریسک معامله | [cheque_color.py](services/cheque_color.py) |
| `ChequeInfo` | استعلام مشخصات چک صیادی | استعلام مشخصات کامل چک صیادی با شناسه چک | [cheque_info.py](services/cheque_info.py) |
| `License` | استعلام اعتبار مجوز شغلی | استعلام اعتبار مجوز شغلی (پروانه کسب) با کد پیگیری | [license.py](services/license.py) |
| `MedicalLicense` | استعلام اعتبار پروانه پزشکی | استعلام اعتبار پروانه پزشکی | [medical_license.py](services/medical_license.py) |
| `ActiveLoans` | استعلام تسهیلات فعال بانکی | استعلام تسهیلات و وام‌های فعال، مانده بدهی و معوقات | [active_loans.py](services/active_loans.py) |
| `PassportStatus` | استعلام وضعیت پاسپورت | استعلام اعتبار و وضعیت گذرنامه‌ی فرد | [passport_status.py](services/passport_status.py) |
| `DrivingScore` | استعلام نمره منفی گواهینامه | استعلام نمره منفی گواهینامه و اجازه‌ی رانندگی | [driving_score.py](services/driving_score.py) |
| `DrivingLicense` | استعلام گواهینامه رانندگی جدید | استعلام اعتبار گواهینامه رانندگی (نسخه جدید) | [driving_license.py](services/driving_license.py) |
| `MilitaryStatus` | استعلام خدمت سربازی | استعلام وضعیت نظام وظیفه با کد ملی و تاریخ تولد | [military_status.py](services/military_status.py) |
| `ActivePlatesPro` | استعلام پلاک های فعال پرو | فهرست پلاک‌های فعال فرد فقط با کد ملی، همراه با محل شماره‌گذاری | [active_plates_pro.py](services/active_plates_pro.py) |
| `ActivePlates` | استعلام پلاک های فعال | فهرست پلاک‌های فعال فرد با وضعیت فک و تاریخ | [active_plates.py](services/active_plates.py) |
| `PlateHistory` | استعلام تاریخچه پلاک | تاریخچه‌ی پلاک، مدل خودرو و تاریخ نصب و فک | [plate_history.py](services/plate_history.py) |
| `VehicleDocument` | استعلام کارت و سند خودرو | استعلام وضعیت کارت خودرو و سند مالکیت | [vehicle_document.py](services/vehicle_document.py) |
| `TechnicalInspection` | وب سرویس معاینه فنی خودرو | استعلام معاینه فنی خودرو یا موتورسیکلت و تاریخ انقضای آن | [technical_inspection.py](services/technical_inspection.py) |
| `VehicleViolationSummary` | وب سرویس استعلام جمعی خلافی خودرو | استعلام جمع خلافی‌های خودرو با شناسه قبض و پرداخت | [vehicle_violation_summary.py](services/vehicle_violation_summary.py) |
| `VehicleViolation` | وب سرویس استعلام خلافی خودرو | استعلام خلافی‌های خودرو با جزئیات هر تخلف | [vehicle_violation.py](services/vehicle_violation.py) |
| `NationalityStatus` | استعلام وضعیت اتباع | استعلام اعتبار کارت اتباع از مراجع انتظامی | [nationality_status.py](services/nationality_status.py) |
| `WatterBill` | وب سرویس قبض آب | بررسی وضعیت پرداخت و بدهی قبض آب | [watter_bill.py](services/watter_bill.py) |
| `WatterBillInfo` | وب سرویس قبض آب با جزئیات | وضعیت پرداخت قبض آب به‌همراه مشخصات مشترک | [watter_bill_info.py](services/watter_bill_info.py) |
| `GasBill` | وب سرویس قبض گاز | بررسی وضعیت پرداخت و بدهی قبض گاز | [gas_bill.py](services/gas_bill.py) |
| `GasBillInfo` | وب سرویس قبض گاز با جزئیات | وضعیت پرداخت قبض گاز به‌همراه مشخصات اشتراک | [gas_bill_info.py](services/gas_bill_info.py) |
| `PowerBill` | وب سرویس قبض برق | بررسی وضعیت پرداخت و بدهی قبض برق | [power_bill.py](services/power_bill.py) |
| `PowerBillInfo` | وب سرویس قبض برق با جزئیات | وضعیت پرداخت قبض برق به‌همراه مشخصات مشترک | [power_bill_info.py](services/power_bill_info.py) |
| `MobileBill` | وب سرویس قبض موبایل | بررسی وضعیت پرداخت و بدهی قبض موبایل | [mobile_bill.py](services/mobile_bill.py) |
| `TelBill` | وب سرویس قبض تلفن ثابت | بررسی وضعیت پرداخت و بدهی قبض تلفن ثابت | [tel_bill.py](services/tel_bill.py) |

---

## ۶. راهنمای هر سرویس

همه‌ی سرویس‌ها به‌جز `Echo` از اعتبار حساب مصرف می‌کنند. همه‌ی توابع مستقیم از بسته‌ی `apiir` وارد می‌شوند.

### Echo — Echo

تست و پیاده‌سازی رایگان با ساختاری یکسان با سایر وب‌سرویس‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `name` | رشته | بله | نام شما | `علی` |

</div>

```python
from apiir import echo

result = echo("علی")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["greeting"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "greeting": "سلام علی",
  "job": "Developer",
  "quirks": [
    "..."
  ],
  "tokenStatus": false
}
```

<div dir="rtl">

**نکته:** این سرویس رایگان است و برای بررسی اتصال و کلید پیش از پیاده‌سازی مناسب است (بخش ۸).

### احراز هویت شاهکار — Shahkar

تطبیق کد ملی با شماره موبایل؛ استعلام رمزشده، پشتیبانی از اشخاص حقوقی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |
| `is_company` | بولی | بله | شخص حقوقی `true` و شخص حقیقی `false` | `false` |

</div>

```python
from apiir import shahkar

result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** برای شخص حقوقی، شناسه ملی را در `nationalCode` و `true` را در `isCompany` بدهید.

### احراز هویت شاهکار Lite — ShahkarLite

نسخه Lite شاهکار؛ تطبیق کد ملی با موبایل، مناسب کسب‌وکارهای کوچک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |

</div>

```python
from apiir import shahkar_lite

result = shahkar_lite("0010007700", "09120000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### احراز هویت شاهکار Pro — ShahkarPro

نسخه Pro شاهکار با پایداری بالاتر، مناسب سازمان‌ها و کسب‌وکارهای بزرگ.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |
| `is_company` | بولی | بله | شخص حقوقی `true` و شخص حقیقی `false` | `false` |

</div>

```python
from apiir import shahkar_pro

result = shahkar_pro("0010007700", "09120000000", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** برای شخص حقوقی، شناسه ملی را در `nationalCode` و `true` را در `isCompany` بدهید.

### استعلام مشخصات هویتی — PersonInfo

استعلام مشخصات هویتی و زنده بودن فرد با کد ملی و تاریخ تولد.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/1/1 | `1371/1/1` |

</div>

```python
from apiir import person_info

result = person_info("0010007700", "1371/1/1")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["firstName"], result["data"]["lastName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "nationalCode": "0010007700",
  "firstName": "محسن",
  "lastName": "اکبری",
  "fatherName": "علی",
  "gender": 1,
  "alive": true
}
```

<div dir="rtl">

**نکته:** استفاده از این سرویس به سطح مجوز trust level نیاز دارد.

### استعلام مشخصات هویتی 2 — PersonData

استعلام مشخصات هویتی و زنده بودن به‌همراه عکس کارت ملی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/1/1 | `1371/1/1` |

</div>

```python
from apiir import person_data

result = person_data("0010007700", "1371/1/1")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["firstName"], result["data"]["lastName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "nationalCode": "0010007700",
  "firstName": "علی",
  "lastName": "رضایی",
  "fatherName": "محمد",
  "gender": 1,
  "alive": true,
  "imageBase64": "iVBORw0KGgoAAAANSUhEUgAA..."
}
```

<div dir="rtl">

**نکته:** این سرویس با مجوز به سازمان‌ها و شرکت‌ها ارائه می‌شود. فیلد `imageBase64` فقط در صورت وجود تصویر مقدار دارد.

### تطبیق کد ملی با کارت بانکی — CardMatch

اطمینان از تعلق کارت بانکی به کد ملی مشتری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/1/1 | `1371/1/1` |
| `card_number` | رشته | بله | شماره کارت بانکی ۱۶ رقمی | `6037990000000000` |

</div>

```python
from apiir import card_match

result = card_match("0010007700", "1371/1/1", "6037990000000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** شماره کارت را بدون فاصله بفرستید.

### تطبیق کارت بانکی با موبایل — CardMobileMatch

اطمینان از تعلق کارت بانکی به شماره موبایل مشتری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |
| `card_number` | رشته | بله | شماره کارت بانکی ۱۶ رقمی | `6037990000000000` |

</div>

```python
from apiir import card_mobile_match

result = card_mobile_match("09120000000", "6037990000000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** شماره کارت را بدون فاصله بفرستید.

### تطبیق کد ملی با شبا — IbanMatch

اطمینان از تعلق شماره شبا به کد ملی مشتری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/1/1 | `1371/1/1` |
| `iban` | رشته | بله | شماره شبا ۲۶ نویسه‌ای با پیشوند IR | `IR820540102680020817909002` |

</div>

```python
from apiir import iban_match

result = iban_match("0010007700", "1371/1/1", "IR820540102680020817909002")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### تطبیق کد ملی با شبا پرو (سیاح) — IbanMatchPro

تطبیق شبا با کد ملی بدون تاریخ تولد (سیاح).

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `iban` | رشته | بله | شماره شبا ۲۶ نویسه‌ای با پیشوند IR | `IR820540102680020817909002` |

</div>

```python
from apiir import iban_match_pro

result = iban_match_pro("0010007700", "IR820540102680020817909002")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تطابق دارد" if result["data"] else "تطابق ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### وب سرویس تماس تلفنی — Call

برقراری تماس تلفنی و پخش پیام صوتی برای فهرستی از شماره‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | رشته | بله | شناسه فایل صوتی | `397FB7F7-38A5-4748-A72B-352FF36B0D71` |
| `numbers` | فهرست رشته‌ها | بله | فهرست شماره‌های موبایل یا تلفن ثابت | <code dir="ltr">["09120000000", "02112345678"]</code> |

</div>

```python
from apiir import call

result = call("397FB7F7-38A5-4748-A72B-352FF36B0D71", ["09120000000", "02112345678"])

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تماس ثبت شد" if result["data"] else "تماس ثبت نشد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** این سرویس تماس واقعی برقرار می‌کند.

### وب سرویس OTP تلفنی — CallOTP

اعلام کد یک‌بارمصرف از طریق تماس تلفنی، پشتیبان پیامک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | رشته | بله | کد یک‌بارمصرف | `12345` |
| `number` | رشته | بله | شماره موبایل یا تلفن ثابت | `09121112222` |

</div>

```python
from apiir import call_otp

result = call_otp("12345", "09121112222")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تماس ثبت شد" if result["data"] else "تماس ثبت نشد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** این سرویس تماس واقعی برقرار می‌کند. قالب شماره: موبایل `09121112222` یا تلفن ثابت `02122228888`.

### وب سرویس OTP تلفنی alt — CallOTPalt

اعلام کد یک‌بارمصرف با تماس تلفنی روی شبکه‌ی مجزا، پشتیبان CallOTP.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | رشته | بله | کد یک‌بارمصرف | `1234` |
| `number` | رشته | بله | شماره موبایل یا تلفن ثابت | `09121112222` |

</div>

```python
from apiir import call_otp_alt

result = call_otp_alt("1234", "09121112222")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("تماس ثبت شد" if result["data"] else "تماس ثبت نشد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** این سرویس تماس واقعی برقرار می‌کند. شبکه‌ی آن از `CallOTP` مجزا است.

### وب سرویس OTP پیامکی — SmsOTP

ارسال کد یا رمز یک‌بارمصرف پیامکی به تمامی شماره‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | رشته | بله | کد یا رمز | `123456` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |
| `template` | عدد صحیح | خیر | قالب پیامک؛ مقدارها در نکته آمده است | `1` |

</div>

```python
from apiir import sms_otp

result = sms_otp("123456", "09120000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("ارسال شد" if result["data"] else "ارسال نشد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** این سرویس پیامک واقعی ارسال می‌کند. مقدارهای `template`: کد = ۰، کد ورود = ۱، کد تایید = ۲، رمز = ۳ و رمز ورود = ۴. برای افزودن خودکار نام کسب‌وکار به پایان پیامک، احراز سطح ۱ را با اینماد انجام دهید یا تیکت پشتیبانی ثبت کنید.

### ارسال پیامک خدماتی — SendSms

ارسال انواع پیامک با خط اختصاصی و خدماتی به فهرستی از شماره‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `message` | رشته | بله | متن پیامک | `بسته شما ارسال شد` |
| `mobiles` | فهرست رشته‌ها | بله | فهرست شماره‌های موبایل | <code dir="ltr">["09120001111", "09120002222"]</code> |

</div>

```python
from apiir import send_sms

result = send_sms("بسته شما ارسال شد", ["09120001111", "09120002222"])

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
1
```

<div dir="rtl">

**نکته:** این سرویس پیامک واقعی ارسال می‌کند. متن فارسی بدون تغییر ارسال می‌شود.

### احراز ویدئویی بایومتریک — VideoVerify

احراز هویت بایومتریک ویدئویی با تطبیق چهره، زنده‌سنجی و گفتار.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/1/1 | `1371/1/1` |
| `serial_number` | رشته | بله | سریال پشت کارت ملی یا کد رهگیری رسید آن؛ دست‌کم ۵ نویسه | `i1R8389398` |
| `video_base64` | رشته | بله | ویدئوی سلفی با قالب Base64، حداکثر ۵ مگابایت | `Base64` |
| `speech_text` | رشته | بله | متنی که کاربر هنگام ضبط ویدئو می‌خواند؛ دست‌کم ۱۰ نویسه | `بهار فصل شگوفه هاست` |
| `matching_threshold` | عدد صحیح | خیر | حد آستانه‌ی تطبیق چهره | `80` |
| `liveness_threshold` | عدد صحیح | خیر | حد آستانه‌ی زنده‌سنجی | `80` |
| `speech_threshold` | عدد صحیح | خیر | حد آستانه‌ی تطبیق گفتار | `50` |

</div>

```python
import base64
from pathlib import Path
from apiir import video_verify

video = base64.b64encode(Path("selfie.mp4").read_bytes()).decode()
result = video_verify("0010007700", "1371/1/1", "i1R8389398", video, "بهار فصل شگوفه هاست")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["isPassed"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "matchingScore": 95,
  "isMatch": true,
  "livenessScore": 85,
  "isLiveness": true,
  "speechScore": 55,
  "isSpeechMatched": true,
  "isPassed": true
}
```

<div dir="rtl">

**نکته:** سه حد آستانه اختیاری‌اند و بدون مقدار ارسال نمی‌شوند.

### استعلام دارنده اینماد — Enamad

استعلام وضعیت نماد اعتماد الکترونیکی یک وب‌سایت.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `domain` | رشته | بله | نام دامنه | `mci.ir` |

</div>

```python
from apiir import enamad

result = enamad("mci.ir")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["title"], result["data"]["expDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "domain": "...",
  "title": "...",
  "province": "...",
  "city": "...",
  "star": 0,
  "addDate": "...",
  "expDate": "..."
}
```

<div dir="rtl">

**نکته:** نام دامنه را بدون <code dir="ltr">http://</code> و `www` بنویسید.

### استعلام معافیت تحصیلی — EducationalExemption

استعلام وضعیت معافیت تحصیلی و تاریخ شروع و پایان آن.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |

</div>

```python
from apiir import educational_exemption

result = educational_exemption("0010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["requestStatusDescription"], result["data"]["exemptionEndDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "requestStatusCode": "1",
  "requestStatusDescription": "دارای معافیت تحصیلی",
  "educationStartDate": "1400/07/01",
  "exemptionEndDate": "1404/06/31",
  "graduationEndDate": "1404/04/31"
}
```

<div dir="rtl">

### استعلام تعطیلی امروز — IsHoliday

تعیین تعطیل بودن امروز برای اجرا یا توقف سرویس‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `weekend` | بولی | خیر | تعطیلات آخر هفته هم در نظر گرفته شود | `true` |

</div>

```python
from apiir import is_holiday

result = is_holiday()

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("امروز تعطیل است" if result["data"] else "امروز تعطیل نیست")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### سرویس رمز OTP دریافت مشخصات و مدل خودرو — VehicleInfoOtp

ارسال کد یک‌بارمصرف به مالک خودرو، پیش‌نیاز `VehicleInfo`.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی مالک خودرو | `0012345678` |
| `card_number` | رشته | بله | شماره بارکد پشت کارت خودرو | `123456789` |
| `document_number` | رشته | بله | شماره سند خودرو | `متن خالی` |

</div>

```python
from apiir import vehicle_info_otp

result = vehicle_info_otp("0012345678", "123456789", "")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("کد برای مالک خودرو ارسال شد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{}
```

<div dir="rtl">

**نکته:** کد یک‌بارمصرف واقعی برای مالک خودرو ارسال می‌شود. یکی از دو مقدار شماره کارت یا شماره سند کافی است؛ برای دیگری متن خالی بفرستید. سپس کد را در `VehicleInfo` به کار ببرید.

### احراز مالکیت و مشخصات و مدل خودرو — VehicleInfo

استعلام مدل، سیستم، کاربری و رنگ خودرو با کد یک‌بارمصرف مالک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `otp_code` | رشته | بله | کد یک‌بارمصرفی که `VehicleInfoOtp` برای مالک فرستاده است | `12345` |

</div>

```python
from apiir import vehicle_info

result = vehicle_info("0010007700", "12345")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["model"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "model": "1400",
  "tip": {
    "code": "101",
    "description": "TU5"
  },
  "system": {
    "code": "12",
    "description": "پژو"
  },
  "usage": {
    "code": "1",
    "description": "شخصی"
  },
  "subUsage": {
    "code": "1",
    "description": "سواری"
  },
  "color": {
    "code": "1",
    "description": "سفید"
  }
}
```

<div dir="rtl">

**نکته:** ابتدا `VehicleInfoOtp` را فراخوانی کنید تا کد برای مالک خودرو ارسال شود.

### وب سرویس بگراند پویا برنامه — Wallpaper

دریافت روزانه‌ی تصویر پس‌زمینه‌ی جدید برای نرم‌افزار یا سایت.

این سرویس ورودی ندارد.

</div>

```python
from apiir import wallpaper

result = wallpaper()

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
"..."
```

<div dir="rtl">

### وب سرویس تشخیص موقعیت IP — IPLocation

دریافت موقعیت جغرافیایی یک IP.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `ip` | رشته | بله | نشانی IP نسخه‌ی ۴ | `5.212.154.19` |

</div>

```python
from apiir import ip_location

result = ip_location("5.212.154.19")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["country"], result["data"]["city"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "query": "5.212.154.19",
  "status": "success",
  "country": "Iran",
  "countryCode": "IR",
  "region": "30",
  "regionName": "Tehran Province",
  "city": "Tehran",
  "zip": "13243676865",
  "lat": 35.1327,
  "lon": 50.2916,
  "timezone": "Asia/Tehran",
  "isp": "Mobile Communication Company of Iran",
  "org": "Mobile Communication Company",
  "as": "AS197207 Mobile Communication Company of Iran PLC"
}
```

<div dir="rtl">

### اعتبار سنجی ایمیل — CheckEmail

استعلام صحت آدرس و فعال بودن یک ایمیل.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `email` | رشته | بله | نشانی ایمیل | `info@api.ir` |

</div>

```python
from apiir import check_email

result = check_email("info@api.ir")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("ایمیل معتبر است" if result["data"] else "ایمیل معتبر نیست")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### وب سرویس تشخیص IP ایرانی — IPIsIran

تشخیص ایرانی بودن IP کاربر.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `ip` | رشته | بله | نشانی IP نسخه‌ی ۴ | `192.168.1.1` |

</div>

```python
from apiir import ip_is_iran

result = ip_is_iran("192.168.1.1")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("آی‌پی ایرانی است" if result["data"] else "آی‌پی ایرانی نیست")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

### وب سرویس دریافت IP برنامه (کلاینت) — MyIP

دریافت IP برنامه برای بررسی اتصال و تنظیم محدودیت IP کلیدها.

این سرویس ورودی ندارد.

</div>

```python
from apiir import my_ip

result = my_ip()

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
"5.212.154.19"
```

<div dir="rtl">

**نکته:** از این مقدار برای تنظیم «محدودیت IP» کلید در پنل استفاده کنید.

### استعلام شبا با شماره حساب — BankAccountInfo

استعلام شماره شبای متعلق به یک شماره حساب بانکی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `account_number` | رشته | بله | شماره حساب بانکی | `3022.100.18878774.1` |
| `bank_code` | رشته | خیر | کد سه‌رقمی بانک؛ فهرست کدها در نکته آمده است | `012` |

</div>

```python
from apiir import bank_account_info

result = bank_account_info("3022.100.18878774.1")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["iban"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "iban": "IR820540102680020817909002",
  "active": true,
  "owners": [
    "..."
  ]
}
```

<div dir="rtl">

**نکته:** کد بانک‌ها: مرکزی 010، صنعت و معدن 011، ملت 012، رفاه 013، مسکن 014، سپه 015، کشاورزی 016، ملی 017، تجارت 018، صادرات 019، توسعه صادرات 020، پست بانک 021، توسعه تعاون 022، کارآفرین 053، پارسیان 054، اقتصاد نوین 055، سامان 056، پاسارگاد 057، سرمایه 058، سینا 059، مهر ایران 060، شهر 061، آینده 062، گردشگری 064، دی 066، ایران زمین 069، رسالت 070، ملل 075 و خاورمیانه 080.

### استعلام مشخصات کارت بانکی — BankCardInfo

استعلام نام دارنده، شماره شبا و شماره حساب از شماره کارت.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | رشته | بله | شماره کارت بانکی ۱۶ رقمی | `6037990000000000` |

</div>

```python
from apiir import bank_card_info

result = bank_card_info("6037990000000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["name"], result["data"]["iban"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "name": "امیر تبریزی",
  "iban": "IR820540102680020817909002",
  "accountNumber": "122.344.1234567890.1"
}
```

<div dir="rtl">

**نکته:** شماره کارت را بدون فاصله بفرستید.

### استعلام نام مالک کارت بانکی — CardInfo

استعلام نام صاحب یک کارت بانکی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | رشته | بله | شماره کارت بانکی ۱۶ رقمی | `6037990000000000` |

</div>

```python
from apiir import card_info

result = card_info("6037990000000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["name"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "name": "بانک ملت"
}
```

<div dir="rtl">

**نکته:** شماره کارت را بدون فاصله بفرستید.

### سرویس تبدیل کارت به شبا — CardToIban

دریافت مشخصات شبای یک کارت بانکی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | رشته | بله | شماره کارت بانکی ۱۶ رقمی | `6037990000000000` |

</div>

```python
from apiir import card_to_iban

result = card_to_iban("6037990000000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["iban"], result["data"]["bankName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "name": "علی رضایی",
  "iban": "IR820540102680020817909002",
  "bankName": "بانک ملت"
}
```

<div dir="rtl">

**نکته:** شماره کارت را بدون فاصله بفرستید.

### استعلام نام دارنده شبا — IbanInfo

استعلام نام شخص، نام بانک و فعال بودن شبا.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `iban` | رشته | بله | شماره شبا ۲۶ نویسه‌ای با پیشوند IR | `IR820540102680020817909002` |

</div>

```python
from apiir import iban_info

result = iban_info("IR820540102680020817909002")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["name"], result["data"]["bankName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "name": "علی رضایی",
  "bankName": "بانک ملت",
  "active": true
}
```

<div dir="rtl">

### استعلام شخص حقوقی — CompanyInfo

استعلام اطلاعات ثبتی شخص حقوقی با شناسه ملی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | رشته | بله | شناسه ملی شرکت | `14007650912` |

</div>

```python
from apiir import company_info

result = company_info("14007650912")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["name"], result["data"]["registerDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "companyType": "شرکت سهامی خاص",
  "name": "شرکت نمونه",
  "nationalID": 14000567890,
  "registerNumber": 12345,
  "registerDate": "1400/01/01",
  "active": true,
  "address": "تهران، خیابان انقلاب، پلاک 12",
  "postalCode": "1234567890",
  "province": "تهران",
  "city": "تهران",
  "endDate": "..."
}
```

<div dir="rtl">

### استعلام اعضای هیئت مدیره — CompanyMembers

فهرست اعضای هیئت مدیره و سهامداران شرکت با سمت‌ها.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | رشته | بله | شناسه ملی شرکت | `14007650912` |

</div>

```python
from apiir import company_members

result = company_members("14007650912")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["boardMembers"] or []:
    print(item["roleName"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "boardMembers": [
    {
      "nationalID": "0010007700",
      "firstName": "علی",
      "lastName": "رضایی",
      "roleCode": 1,
      "roleName": "مدیرعامل"
    }
  ],
  "shareHolders": [
    {
      "nationalID": "0010007700",
      "firstName": "علی",
      "lastName": "رضایی",
      "percentage": 0.1
    }
  ]
}
```

<div dir="rtl">

### استعلام اگهی های روزنامه رسمی — CompanyNewspapers

استعلام آگهی‌های منتشرشده‌ی شرکت در روزنامه‌های رسمی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | رشته | بله | شناسه ملی شرکت | `14007650912` |

</div>

```python
from apiir import company_newspapers

result = company_newspapers("14007650912")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"] or []:
    print(item["title"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
[
  {
    "newsID": 127530479,
    "title": "14007650912",
    "nationalID": "14007650912",
    "description": "به استناد صورتجلسه هییت مدیره مورخ 1400/9/9 تصمیمات ذیل اتخاذ شد...",
    "capital": 500000000,
    "publicationDate": "1404/01/01",
    "number": "12345",
    "city": "تهران",
    "page": 24,
    "letterDate": "1404/01/02",
    "letterNumber": "140330919101129712"
  }
]
```

<div dir="rtl">

**نکته:** فهرست ممکن است خالی باشد.

### استعلام صاحبین حق امضا شرکت‌ها — CompanySignatories

فهرست صاحبان حق امضای شرکت طبق روزنامه رسمی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | رشته | بله | شناسه ملی شرکت | `14000567890` |

</div>

```python
from apiir import company_signatories

result = company_signatories("14000567890")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["title"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "allowedTopics": "کلیه اوراق اسناد بهادار تعهد آور شرکت ...",
  "signholders": {
    "obligatorySignature": [
      {
        "name": "علی رضایی",
        "title": "مدیرعامل",
        "obligatoryStatus": true,
        "personID": "0010007700"
      }
    ],
    "normalSignature": [
      {
        "name": "مریم حسینی",
        "title": "مدیر مالی",
        "normalStatus": true,
        "personID": "0010007701"
      }
    ],
    "obligatoryAndNormalSignature": [
      {
        "name": "حسن کاظمی",
        "title": "عضو هیئت مدیره",
        "personID": "0010007702"
      }
    ]
  },
  "signatureFullText": "کلیه اوراق اسناد بهادار تعهد آور شرکت از قبیل چک سفته بروات قراردادها عقود اسلامی همچنین کلیه نامه‌های عادی اداری با امضا ...",
  "newspaperDate": "2025-01-01T00:00:00",
  "newsletterDate": "2025-01-02T00:00:00",
  "title": "دیجی یکالا",
  "boardMembers": [
    {
      "startDate": "2025-01-01T00:00:00",
      "endDate": "2025-12-31T00:00:00",
      "byNewsID": 3001,
      "person": {
        "title": "علی رضایی",
        "nationalCode": "0055454333"
      },
      "position": {
        "title": "مدیر عامل و عضو هییت مدیره",
        "firstRole": "عضو هیئت مدیره",
        "secondRole": "مدیرعامل"
      }
    }
  ]
}
```

<div dir="rtl">

### استعلام پرونده ها مالیاتی — TaxRecords

استعلام پرونده‌های مالیاتی و وضعیت ثبت‌نام اشخاص حقیقی و حقوقی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `inquiry_code` | رشته | بله | شماره ملی، شناسه ملی، شماره فراگیر، شماره رهگیری یا شماره اقتصادی | `14007650912` |

</div>

```python
from apiir import tax_records

result = tax_records("14007650912")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["records"] or []:
    print(item["name"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "records": [
    {
      "name": "شرکت سهامی پتروپارس",
      "economicCode": "14000567890",
      "registrationStatus": "فعال",
      "registrationStep": "گام 4"
    }
  ]
}
```

<div dir="rtl">

### تبدیل لوکیشن به آدرس — GeoToAddress

تبدیل مختصات جغرافیایی به استان، شهر و آدرس.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `latitude` | عدد اعشاری | بله | مختصات Latitude | `35.6892` |
| `longitude` | عدد اعشاری | بله | مختصات Longitude | `51.389` |

</div>

```python
from apiir import geo_to_address

result = geo_to_address(35.6892, 51.389)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["city"], result["data"]["address"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "province": "تهران",
  "city": "تهران",
  "address": "تهران، خیابان انقلاب، پلاک 12"
}
```

<div dir="rtl">

### سرویس استعلام کدپستی — PostalCodeInfo

استعلام آدرس دقیق یک کد پستی از پست.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | رشته | بله | کد پستی ۱۰ رقمی | `1234567890` |

</div>

```python
from apiir import postal_code_info

result = postal_code_info("1234567890")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["address"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "province": "تهران",
  "city": "تهران",
  "town": "مرکز",
  "district": "1",
  "street": "انقلاب",
  "street2": "12",
  "number": "10",
  "floor": "1",
  "sideFloor": "شرقی",
  "buildingName": "ساختمان نمونه",
  "description": "بدون توضیح",
  "address": "تهران تهران خیابان استاد مطهری ..."
}
```

<div dir="rtl">

### سرویس استعلام کدپستی نسخه Pro — PostalCodePro

استعلام آدرس دقیق کد پستی به‌همراه موقعیت جغرافیایی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | رشته | بله | کد پستی ۱۰ رقمی | `1234567890` |

</div>

```python
from apiir import postal_code_pro

result = postal_code_pro("1234567890")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["address"], result["data"]["mapUrl"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "province": "تهران",
  "city": "تهران",
  "town": "مرکز",
  "district": "1",
  "street": "انقلاب",
  "street2": "12",
  "number": "10",
  "floor": "1",
  "sideFloor": "شرقی",
  "buildingName": "ساختمان نمونه",
  "description": "بدون توضیح",
  "address": "تهران تهران خیابان استاد مطهری ...",
  "mapUrl": "https://maps.google.com/?q==34.6892,55.3890",
  "lat": 35.6892,
  "long": 51.389
}
```

<div dir="rtl">

### سرویس رهیگیری بسته پستی — PostalTracking

پیگیری وضعیت و رویدادهای مرسوله‌ی پستی با کد رهگیری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `tracking_code` | رشته | بله | کد رهگیری مرسوله | `1234567890` |

</div>

```python
from apiir import postal_tracking

result = postal_tracking("1234567890")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["details"] or []:
    print(item["event"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "postType": "سفارشی",
  "sourcePostOffice": "دفتر پست مرکزی تهران",
  "source": "تهران",
  "destination": "مشهد",
  "senderName": "علی رضایی",
  "receiverName": "سارا احمدی",
  "sourcePostalCode": "1234567890",
  "destinationPostalCode": "0987654321",
  "weight": "500 گرم",
  "totalAmount": "150000 ریال",
  "details": [
    {
      "date": "1403/01/15",
      "event": "تحویل در مرکز پستی",
      "id": "123456",
      "postalNode": "تهران، مرکز پستی شمال",
      "time": "14:30"
    }
  ]
}
```

<div dir="rtl">

**نکته:** فیلد `details` فهرست رویدادهای مسیر مرسوله است.

### سرویس دریافت لوکیشن با کدپستی — PostalCodeLocation

دریافت موقعیت جغرافیایی یک کد پستی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | رشته | بله | کد پستی ۱۰ رقمی | `1234567890` |

</div>

```python
from apiir import postal_code_location

result = postal_code_location("1234567890")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["mapUrl"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "mapUrl": "https://maps.google.com/?q=34.6892,55.3890",
  "lat": 35.6892,
  "long": 51.389
}
```

<div dir="rtl">

### وب سرویس Chat GPT — ChatGPT

دسترسی به GPT نسخه ۴ برای پردازش متن.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `command` | رشته | بله | نام دستور | `GenerateSummary` |
| `data` | رشته | بله | متن ورودی | `متن نمونه برای پردازش` |
| `temperature` | عدد اعشاری | خیر | مقدار temperature مدل، عدد اعشاری | `1` |

</div>

```python
from apiir import chat_gpt

result = chat_gpt("GenerateSummary", "متن نمونه برای پردازش")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
"..."
```

<div dir="rtl">

**نکته:** در `command` نام دستور (مانند `GenerateSummary`) و در `data` متن ورودی را بفرستید.

### تبدیل متن به صوت با هوش مصنوعی بومی — TextToSpeech

تبدیل متن کوتاه به صوت با هوش مصنوعی بومی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `text` | رشته | بله | متن کوتاه برای تبدیل به صوت | `سلام، خوش آمدید` |
| `male` | بولی | بله | صدای گوینده‌ی آقا `true` و خانم `false` | `true` |
| `tts_engine` | عدد صحیح | بله | موتور تبدیل؛ مقدارها در نکته آمده است | `1` |

</div>

```python
from apiir import text_to_speech

result = text_to_speech("سلام، خوش آمدید", True, 1)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
"..."
```

<div dir="rtl">

**نکته:** مقدارهای `ttsEngine`: موتور هوشمند = ۱، موتور با هوش مصنوعی بومی = ۲ و هوش مصنوعی خارجی = ۳.

### استعلام سامانه ثنا — Sana

استعلام داشتن یا نداشتن شماره ثنا برای شخص حقیقی یا حقوقی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |
| `is_company` | بولی | بله | شخص حقوقی `true` و شخص حقیقی `false` | `false` |

</div>

```python
from apiir import sana

result = sana("0010007700", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("ثبت‌نام ثنا دارد" if result["data"] else "ثبت‌نام ثنا ندارد")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
true
```

<div dir="rtl">

**نکته:** برای شخص حقوقی، `true` را در `isCompany` بدهید.

### استعلام تعداد چک برگشتی — UnpaidCheque

استعلام تعداد و مبلغ چک‌های برگشتی (سطح ۲).

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |

</div>

```python
from apiir import unpaid_cheque

result = unpaid_cheque("0010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["count"], result["data"]["sumAmount"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "count": 0,
  "sumAmount": 250000000,
  "sumBouncedAmount": 250000000
}
```

<div dir="rtl">

**نکته:** این سرویس به کسب‌وکارهای سطح ۲ ارائه می‌شود.

### استعلام تعداد چک برگشتی Lite — UnpaidChequeLite

استعلام فقط تعداد چک‌های برگشتی فرد.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |

</div>

```python
from apiir import unpaid_cheque_lite

result = unpaid_cheque_lite("0010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["count"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "count": 0
}
```

<div dir="rtl">

### استعلام تعداد چک برگشتی پرو — UnpaidChequePro

استعلام تعداد، مبلغ و فهرست چک‌های برگشتی با شعبه.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |

</div>

```python
from apiir import unpaid_cheque_pro

result = unpaid_cheque_pro("0010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["chequeList"] or []:
    print(item["amount"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "nationalCode": "0012345678",
  "legalId": "10101234567",
  "name": "رضا محمدی",
  "count": 0,
  "chequeList": [
    {
      "accountNumber": "IR120180000000123456789012",
      "amount": "250000000",
      "bouncedAmount": "250000000",
      "bankCode": "18",
      "branchCode": "00125",
      "branchDescription": "بانک تجارت - شعبه مرکزی",
      "dishonoringBranchName": "بانک تجارت - شعبه ولیعصر",
      "dishonorReason": "حساب دارای کسری موجودی است.",
      "branchCodeBounced": "00151",
      "chequeDate": "14030120",
      "backDate": "14030122",
      "chequeID": "1234567890123456",
      "chequeNumber": "0001234567"
    }
  ]
}
```

<div dir="rtl">

**نکته:** این سرویس به شرکت‌ها و سازمان‌ها ارائه می‌شود.

### استعلام رنگ چک صیادی — ChequeColor

استعلام رنگ چک صیادی برای سنجش ریسک معامله.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |
| `is_company` | بولی | بله | شخص حقوقی `true` و شخص حقیقی `false` | `false` |

</div>

```python
from apiir import cheque_color

result = cheque_color("0010007700", False)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["chequeColor"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "chequeColor": "سفید",
  "chequeColorCode": 1
}
```

<div dir="rtl">

**نکته:** مقدارهای `chequeColorCode`: سفید = ۱، زرد = ۲، نارنجی = ۳، قهوه‌ای = ۴ و قرمز = ۵.

### استعلام مشخصات چک صیادی — ChequeInfo

استعلام مشخصات کامل چک صیادی با شناسه چک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `cheque_id` | رشته | بله | شناسه چک صیادی | `111110010007700` |

</div>

```python
from apiir import cheque_info

result = cheque_info("111110010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["name"], result["data"]["iban"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "iban": "IR820540102680020817909002",
  "issuedDate": "1403/01/15",
  "expirationDate": "1406/01/15",
  "serialNumber": "12345678",
  "seriesNumber": "987654",
  "chequeType": "BANS",
  "branchCode": "1026",
  "name": "علی محمدی"
}
```

<div dir="rtl">

**نکته:** مقدارهای `chequeType`: عادی `BANS`، الکترونیک `CHD`، موردی `CHS` و بانکی `CHT`.

### استعلام اعتبار مجوز شغلی — License

استعلام اعتبار مجوز شغلی (پروانه کسب) با کد پیگیری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `tracking_code` | رشته | بله | کد پیگیری مجوز | `BL123456` |

</div>

```python
from apiir import license

result = license("BL123456")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["title"], result["data"]["expireDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "title": "خدمات نرم افزاری",
  "trackingCode": "BL123456",
  "isuuer": "اتاق اصناف",
  "fullName": "علی رضایی",
  "fatherName": "محمد",
  "nationalCode": "0010007700",
  "phone": "09120000000",
  "issueDate": "1402/01/01",
  "expireDate": "1402/01/01",
  "province": "تهران",
  "city": "تهران",
  "address": "",
  "postalCode": ""
}
```

<div dir="rtl">

### استعلام اعتبار پروانه پزشکی — MedicalLicense

استعلام اعتبار پروانه پزشکی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `medical_code` | رشته | بله | کد پیگیری مجوز | `BL123456` |

</div>

```python
from apiir import medical_license

result = medical_license("BL123456")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["firstName"], result["data"]["lastName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "firstName": "علی",
  "lastName": "محمدی",
  "medicalCode": "123456",
  "degree": "پزشک عمومی",
  "city": "تهران",
  "membershipType": "عضو اصلی",
  "licenses": [
    {
      "licenseType": "مجوز فعالیت",
      "licenseCity": "تهران",
      "relatedDegree": "پزشک عمومی",
      "expireDate": "1404/12/29",
      "qrCodeBase64": "iVBORw0KGgoAAAANSUhEUgAAAAUA...",
      "isActive": false
    }
  ]
}
```

<div dir="rtl">

### استعلام تسهیلات فعال بانکی — ActiveLoans

استعلام تسهیلات و وام‌های فعال، مانده بدهی و معوقات.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |

</div>

```python
from apiir import active_loans

result = active_loans("0010007700")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["count"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "count": 3,
  "info": {
    "nationalCode": "0012345678",
    "name": "علی طهرانی",
    "totalAmount": 2500000000,
    "debtTotalAmount": 1450000000,
    "pastExpiredTotalAmount": 320000000,
    "deferredTotalAmount": 180000000,
    "suspiciousTotalAmount": 95000000,
    "dishonored": 120000000
  }
}
```

<div dir="rtl">

### استعلام وضعیت پاسپورت — PassportStatus

استعلام اعتبار و وضعیت گذرنامه‌ی فرد.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |

</div>

```python
from apiir import passport_status

result = passport_status("0010007700", "09120000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["passportStatus"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "hasRequest": false,
  "requestStatus": "ثبت نشده",
  "requestDate": "1404/01/01",
  "postalTrackingCode": "PT123456789",
  "hasPassport": false,
  "passportNumber": "A12345678",
  "issueDate": "1404/01/15",
  "expirationDate": "1414/01/15",
  "passportStatus": "فعال",
  "personFound": true
}
```

<div dir="rtl">

### استعلام نمره منفی گواهینامه — DrivingScore

استعلام نمره منفی گواهینامه و اجازه‌ی رانندگی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |
| `license_number` | رشته | بله | شماره گواهینامه | `20983905093` |

</div>

```python
from apiir import driving_score

result = driving_score("0010007700", "09120000000", "20983905093")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["licenseNumber"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "licenseNumber": "20983905093",
  "negativeScore": 3,
  "drivePermission": true
}
```

<div dir="rtl">

### استعلام گواهینامه رانندگی جدید — DrivingLicense

استعلام اعتبار گواهینامه رانندگی (نسخه جدید).

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی یا شناسه ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120000000` |

</div>

```python
from apiir import driving_license

result = driving_license("0010007700", "09120000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["licenses"] or []:
    print(item["licenseType"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "licenses": [
    {
      "nationalCode": "0012345678",
      "firstName": "علی",
      "lastName": "رضایی",
      "licenseNumber": "9901234567",
      "licenseStatus": "تحویل به پست",
      "licenseType": "پایه سوم",
      "requestDate": "1404/01/01",
      "confirmDate": "1404/01/02",
      "issueDate": "1404/01/03",
      "printDate": "1404/01/03",
      "validityYears": "10",
      "postalBarcode": "12345678901234567890"
    }
  ]
}
```

<div dir="rtl">

### استعلام خدمت سربازی — MilitaryStatus

استعلام وضعیت نظام وظیفه با کد ملی و تاریخ تولد.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0012345678` |
| `birth_date` | رشته | بله | تاریخ تولد شمسی با قالب 1370/05/20 | `1370/05/20` |

</div>

```python
from apiir import military_status

result = military_status("0012345678", "1370/05/20")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["isAllowed"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "isAllowed": false
}
```

<div dir="rtl">

### استعلام پلاک های فعال پرو — ActivePlatesPro

فهرست پلاک‌های فعال فرد فقط با کد ملی، همراه با محل شماره‌گذاری.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0057684356` |

</div>

```python
from apiir import active_plates_pro

result = active_plates_pro("0057684356")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"] or []:
    print(item["plateNumber"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
[
  {
    "plateID": "123456",
    "plateStatus": {
      "id": 1,
      "description": "فعال"
    },
    "detachDate": null,
    "plateCode": "110121111",
    "plateNumber": "ایران 11 – 1111 ب 11",
    "numberingPlaceCode": "10",
    "numberingPlaceDescription": "تهران"
  }
]
```

<div dir="rtl">

**نکته:** فهرست ممکن است خالی باشد.

### استعلام پلاک های فعال — ActivePlates

فهرست پلاک‌های فعال فرد با وضعیت فک و تاریخ.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0057684356` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09121119999` |

</div>

```python
from apiir import active_plates

result = active_plates("0057684356", "09121119999")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"] or []:
    print(item["plateNumber"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
[
  {
    "nationalCode": "0057684356",
    "plateNumber": "ایران 68 - 245 ج 12",
    "revoked": false,
    "revokedDate": "1401/1/1 13:23:40",
    "revokedDescription": "شماره گذاری تهران - دارای مالک - پلاک آزاد",
    "serialNumber": "10100448779921"
  }
]
```

<div dir="rtl">

**نکته:** فهرست ممکن است خالی باشد.

### استعلام تاریخچه پلاک — PlateHistory

تاریخچه‌ی پلاک، مدل خودرو و تاریخ نصب و فک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `plate_number` | رشته | بله | پلاک خودرو | `ایران 11 – 1111 ب 11` |

</div>

```python
from apiir import plate_history

result = plate_history("0010007700", "ایران 11 – 1111 ب 11")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["plateHistory"] or []:
    print(item["installDate"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "plateHistory": [
    {
      "vehicleSystem": "پژو",
      "vehicleType": "206 تیپ 5",
      "installDate": "1402/01/01",
      "detachDate": "1403/01/01",
      "vehicleModel": "1400"
    }
  ],
  "description": "دارای مالک - نصب برروی وسیله",
  "serialNumber": "123456789"
}
```

<div dir="rtl">

**نکته:** قالب پلاک: `ایران 11 – 1111 ب 11`.

### استعلام کارت و سند خودرو — VehicleDocument

استعلام وضعیت کارت خودرو و سند مالکیت.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `plate_number` | رشته | بله | پلاک خودرو | `ایران 11 – 1111 ب 11` |

</div>

```python
from apiir import vehicle_document

result = vehicle_document("0010007700", "ایران 11 – 1111 ب 11")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["cardIssuanceDate"], result["data"]["documentIssuanceDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "cardStatus": {
    "code": "1",
    "description": "صادر شده"
  },
  "cardIssuanceDate": "1401/02/10",
  "cardPrintDate": "1401/02/12",
  "isSmartCard": true,
  "cardType": {
    "code": "1",
    "description": "کارت هوشمند"
  },
  "cardPostalBarcode": "123456789012345678901234",
  "documentStatus": 1,
  "documentIssuanceDate": "1401/02/10",
  "documentPrintDate": "1401/02/12",
  "documentType": {
    "code": "1",
    "description": "سند تک‌برگ"
  },
  "documentPostalBarcode": "123456789012345678901234"
}
```

<div dir="rtl">

**نکته:** قالب پلاک: `ایران 11 – 1111 ب 11`.

### وب سرویس معاینه فنی خودرو — TechnicalInspection

استعلام معاینه فنی خودرو یا موتورسیکلت و تاریخ انقضای آن.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `plate_number` | رشته | بله | پلاک خودرو یا موتورسیکلت | `ایران 11 - 1111 ب 11` |

</div>

```python
from apiir import technical_inspection

result = technical_inspection("ایران 11 - 1111 ب 11")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["statusDescription"], result["data"]["expirationDate"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "vehicle": "سواری",
  "model": "1400",
  "statusDescription": "معتبر",
  "testType": "ادواری",
  "expirationDate": "1404/05/01"
}
```

<div dir="rtl">

**نکته:** پلاک خودرو ۹ رقمی و پلاک موتورسیکلت ۱۳ رقمی است.

### وب سرویس استعلام جمعی خلافی خودرو — VehicleViolationSummary

استعلام جمع خلافی‌های خودرو با شناسه قبض و پرداخت.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120001111` |
| `plate_number` | رشته | بله | پلاک خودرو | `ایران 11 – 1111 ب 11` |

</div>

```python
from apiir import vehicle_violation_summary

result = vehicle_violation_summary("0010007700", "09120001111", "ایران 11 – 1111 ب 11")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["warningPrice"], result["data"]["billID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "plateChar": "ایران 11 – 1111 ب 11",
  "priceStatus": "دارای بدهی",
  "pageCount": 1,
  "billID": "1100151403410",
  "payID": "12500134",
  "warningPrice": "2500000",
  "inquiryPrice": "2500000",
  "enforcementInquiryNumber": "98765"
}
```

<div dir="rtl">

**نکته:** قالب پلاک: `ایران 11 – 1111 ب 11`. مبلغ‌ها به ریال است.

### وب سرویس استعلام خلافی خودرو — VehicleViolation

استعلام خلافی‌های خودرو با جزئیات هر تخلف.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | رشته | بله | کد ملی | `0010007700` |
| `mobile` | رشته | بله | شماره موبایل با قالب 09120001111 | `09120001111` |
| `plate_number` | رشته | بله | پلاک خودرو | `ایران 11 – 1111 ب 11` |

</div>

```python
from apiir import vehicle_violation

result = vehicle_violation("0010007700", "09120001111", "ایران 11 – 1111 ب 11")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

for item in result["data"]["warnings"] or []:
    print(item["finalPrice"])
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "warnings": [
    {
      "serialNumber": "987654321",
      "violationOccureDate": "1403/07/15",
      "violationOccureTime": "08:45",
      "violationDeliveryType": {
        "description": "دوربین"
      },
      "violationAddress": "تهران، بزرگراه همت",
      "violationType": {
        "code": "2008",
        "description": "سرعت غیرمجاز"
      },
      "finalPrice": "2500000",
      "billID": "1100151403410",
      "payID": "12500134",
      "hasImage": "1",
      "warningID": "1234",
      "investigationAbility": "0",
      "warningDetailID": "5678"
    }
  ],
  "plateDictation": "یازده ب یک‌صد و یازده ایران یازده",
  "plateChar": "ایران 11 – 1111 ب 11",
  "complaintStatus": "0",
  "complaintDescription": null,
  "updateDate": "1403/08/01",
  "inquiryDate": "1403/08/02",
  "inquiryTime": "10:30",
  "priceStatus": "دارای بدهی",
  "pageCount": 1,
  "trackingCode": "123456",
  "billID": "1100151403410",
  "payID": "12500134",
  "warningPrice": "2500000",
  "inquiryPrice": "2500000",
  "enforcementInquiryNumber": "98765",
  "warningId": "1234",
  "inquiryPriceDictation": "دو میلیون و پانصد هزار ریال"
}
```

<div dir="rtl">

**نکته:** قالب پلاک: `ایران 11 – 1111 ب 11`. مبلغ‌ها به ریال است.

### استعلام وضعیت اتباع — NationalityStatus

استعلام اعتبار کارت اتباع از مراجع انتظامی.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | رشته | بله | کد تبعه، متناسب با `codeType` | `121302310622` |
| `code_type` | عدد صحیح | بله | نوع کد؛ مقدارها در نکته آمده است | `2` |

</div>

```python
from apiir import nationality_status

result = nationality_status("121302310622", 2)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["firstName"], result["data"]["lastName"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "id": 1,
  "uniqeCode": 12345678901234,
  "fidaCode": 987654321,
  "birthDate": "2025-12-31T00:00:00",
  "birthDatePersian": "1370/01/01",
  "firstName": "علی",
  "lastName": "رضایی",
  "fatherName": "محمد",
  "grandFatherName": "حسین",
  "gender": 1,
  "provinceID": 10,
  "province": "تهران",
  "nationalityID": 1,
  "nationalityName": "افغانستان",
  "status": 1,
  "familyID": 1234567890,
  "exit": true,
  "identityCode": 1234567890,
  "relative": 0,
  "education": 0,
  "isActive": true,
  "deleteAt": ""
}
```

<div dir="rtl">

**نکته:** مقدارهای `codeType`: کد شناسایی تبعه = ۱، فیدا = ۲، شناسه فراگیر ناجا = ۳ و کد یکتا = ۴.

### وب سرویس قبض آب — WatterBill

بررسی وضعیت پرداخت و بدهی قبض آب.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه قبض | `1100151403410` |

</div>

```python
from apiir import watter_bill

result = watter_bill("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

**نکته:** املای نام سرویس همان املای رسمی OpenAPI است.

### وب سرویس قبض آب با جزئیات — WatterBillInfo

وضعیت پرداخت قبض آب به‌همراه مشخصات مشترک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه قبض | `1100151403410` |

</div>

```python
from apiir import watter_bill_info

result = watter_bill_info("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "info": {
    "ownerName": "نسیم مطهری",
    "address": "تهران تهران خیایان مطهری",
    "postalCode": "1234567890",
    "usageType": "خانگی",
    "meterNumber": "987654",
    "fileNumber": "101",
    "city": "تهران",
    "capacity": 25,
    "previousReadDate": "1402/1/1",
    "currentReadDate": "1402/1/1",
    "currentConsumption": 150,
    "previousNumber": 1050,
    "currentNumber": 1150
  },
  "print": "...",
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

**نکته:** املای نام سرویس همان املای رسمی OpenAPI است.

### وب سرویس قبض گاز — GasBill

بررسی وضعیت پرداخت و بدهی قبض گاز.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه قبض | `1100151403410` |

</div>

```python
from apiir import gas_bill

result = gas_bill("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

### وب سرویس قبض گاز با جزئیات — GasBillInfo

وضعیت پرداخت قبض گاز به‌همراه مشخصات اشتراک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه اشتراک | `1100151403410` |

</div>

```python
from apiir import gas_bill_info

result = gas_bill_info("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "info": {
    "ownerName": "نسیم مطهری",
    "address": "تهران تهران خیایان مطهری",
    "postalCode": "1234567890",
    "usageType": "خانگی",
    "meterNumber": "987654",
    "fileNumber": "101",
    "city": "تهران",
    "capacity": 25,
    "previousReadDate": "1402/1/1",
    "currentReadDate": "1402/1/1",
    "currentConsumption": 150,
    "previousNumber": 1050,
    "currentNumber": 1150
  },
  "print": "...",
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

**نکته:** در این سرویس، `billID` شناسه اشتراک است.

### وب سرویس قبض برق — PowerBill

بررسی وضعیت پرداخت و بدهی قبض برق.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه قبض | `1100151403410` |

</div>

```python
from apiir import power_bill

result = power_bill("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

### وب سرویس قبض برق با جزئیات — PowerBillInfo

وضعیت پرداخت قبض برق به‌همراه مشخصات مشترک.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | رشته | بله | شناسه قبض | `1100151403410` |

</div>

```python
from apiir import power_bill_info

result = power_bill_info("1100151403410")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "info": {
    "ownerName": "نسیم مطهری",
    "address": "تهران تهران خیایان مطهری",
    "postalCode": "1234567890",
    "usageType": "خانگی",
    "meterNumber": "987654",
    "fileNumber": "101",
    "city": "تهران",
    "capacity": 25,
    "previousReadDate": "1402/1/1",
    "currentReadDate": "1402/1/1",
    "currentConsumption": 150,
    "previousNumber": 1050,
    "currentNumber": 1150
  },
  "print": "...",
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

<div dir="rtl">

### وب سرویس قبض موبایل — MobileBill

بررسی وضعیت پرداخت و بدهی قبض موبایل.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `mobile` | رشته | بله | شماره موبایل | `09120000000` |

</div>

```python
from apiir import mobile_bill

result = mobile_bill("09120000000")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "amount": 125000,
  "billID": "1100151403410",
  "payID": "12500134",
  "date": "1403/08/01"
}
```

<div dir="rtl">

### وب سرویس قبض تلفن ثابت — TelBill

بررسی وضعیت پرداخت و بدهی قبض تلفن ثابت.

| پارامتر | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `tel` | رشته | بله | شماره تلفن ثابت همراه با کد شهر | `02188001111` |

</div>

```python
from apiir import tel_bill

result = tel_bill("02188001111")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print(result["data"]["amount"], result["data"]["payID"], sep=" | ")
```

<div dir="rtl">

نمونه‌ی `data`:

</div>

```json
{
  "amount": 125000,
  "billID": "1100151403410",
  "payID": "12500134",
  "date": "1403/08/01"
}
```

<div dir="rtl">

---

## ۷. سناریوهای پرکاربرد

الگوی هر سناریو یکی است: بررسی ورودی، یک فراخوانی، بررسی `success` و سپس استفاده از `data`. اگر نتیجه ناموفق بود، برنامه پیام را نشان می‌دهد و متوقف می‌شود.

### ارسال کد تایید پیامکی — SmsOTP

کد با `secrets` ساخته و با زمان انقضا نگه‌داری می‌شود. متغیر `store` فقط برای تست است؛ در محیط اصلی از Redis یا session استفاده کنید.

</div>

```python
import re
import secrets
import time

from apiir import sms_otp

store = {}

def send_code(mobile):
    if not re.fullmatch(r"09\d{9}", mobile):
        return "شماره موبایل درست نیست."
    if time.time() - store.get(mobile, {}).get("sent_at", 0) < 120:
        return "کمی بعد دوباره درخواست دهید."
    code = str(secrets.randbelow(900000) + 100000)
    result = sms_otp(code, mobile)
    if not result["success"] or not result["data"]:
        return result["message"] or "کد ارسال نشد."
    store[mobile] = {"code": code, "sent_at": time.time(), "expires_at": time.time() + 180}
    return "کد تایید ارسال شد."

print(send_code("09120000000"))
```

<div dir="rtl">

هنگام بررسی کد، زمان انقضا را کنترل کنید و کد را پس از اولین استفاده‌ی موفق حذف کنید. کد را هرگز در پاسخ HTTP یا لاگ نیاورید.

### ارسال پیامک خدماتی — SendSms

شماره‌ها پیش از ارسال بررسی می‌شوند تا برای درخواست نادرست هزینه‌ای پرداخت نشود.

</div>

```python
import re

from apiir import send_sms

mobiles = ["09120001111", "09120002222"]
if not all(re.fullmatch(r"09\d{9}", mobile) for mobile in mobiles):
    raise SystemExit("یکی از شماره‌ها درست نیست.")

result = send_sms("بسته شما ارسال شد", mobiles)

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("پیامک ثبت شد. مقدار نتیجه:", result["data"])
```

<div dir="rtl">

### نمایش نام دارنده‌ی شبا — IbanInfo

پیش از واریز وجه، نام دارنده و بانک شبا را به کاربر نشان دهید.

</div>

```python
import re

from apiir import iban_info

iban = "IR820540102680020817909002"
if not re.fullmatch(r"IR\d{24}", iban):
    raise SystemExit("شماره شبا درست نیست.")

result = iban_info(iban)

if not result["success"] or result["data"] is None:
    raise SystemExit(result["message"] or "اطلاعاتی پیدا نشد.")

info = result["data"]
print("دارنده:", info["name"])
print("بانک:", info["bankName"])
print("شبا فعال است." if info["active"] else "شبا فعال نیست.")
```

<div dir="rtl">

---

## ۸. بررسی اتصال و کلید

سرویس `Echo` رایگان است و ساختار پاسخ آن با بقیه یکسان است:

</div>

```python
from apiir import echo

result = echo("علی")

if not result["success"]:
    raise SystemExit(result["message"] or "درخواست ناموفق بود.")

print("اتصال و کلید درست است." if result["data"]["tokenStatus"] else "کلید را در APIIR_TOKEN تنظیم کنید.")
```

<div dir="rtl">

- **اتصال:** اگر `success` برابر `true` بود، ارتباط با سرور برقرار است.
- **کلید:** درستی کلید فقط از `data.tokenStatus` معلوم می‌شود، چون `Echo` با کلید نامعتبر هم پاسخ موفق می‌دهد.

---

## ۹. مدیریت خطا

فقط `success` را بررسی کنید. دلیل ناموفق بودن در `message` و معادل عددی آن در `code` است. از مقدار `code` نمی‌توان فهمید که درخواست به سرور رسیده است یا نه.

| نشانه | علت احتمالی | راه‌حل |
|---|---|---|
| کد `401` | کلید تنظیم نشده، نامعتبر یا محدود به IP دیگر است | کلید را از `https://p.api.ir` دوباره کپی و محدودیت IP آن را بررسی کنید |
| پیام خطای اتصال یا DNS | مسیر خروجی سرور شما به `s.api.ir` بسته است | فایروال یا پروکسی سرور را بررسی کنید |
| پیام خطای گواهی SSL | گواهی‌های سرور شما قدیمی است | به‌روزرسانی بسته‌ی `certifi` |
| پایان زمان انتظار | پاسخ در زمان تعیین‌شده نرسیده است | مقدار Timeout همان فراخوانی را بیشتر کنید |
| پیام `No module named apiir` | بسته در همان محیط مجازی نصب نشده است | محیط مجازی را فعال و دستور نصب را دوباره اجرا کنید |

> پس از پاسخ ناموفق، درخواست را خودکار تکرار نکنید؛ هر فراخوانی ممکن است از اعتبار حساب کم کند. پیام را به کاربر نشان دهید و منتظر تصمیم او بمانید.

---

## ۱۰. نکات امنیتی و عملیاتی

- **سمت سرور:** کلید را در برنامه‌ی دسکتاپ، خروجی PyInstaller یا نوت‌بوک عمومی قرار ندهید.
- **نگه‌داری کلید:** فایل دارای کلید واقعی را در گیت قرار ندهید و از متغیر محیطی استفاده کنید.
- **کد async:** توابع SDK مسدودکننده‌اند؛ در FastAPI و کد async آن‌ها را با `asyncio.to_thread` اجرا کنید.
- **ورودی کاربر:** پیش از ارسال، قالب کد ملی، موبایل، شبا و کد پستی را بررسی کنید.
- **ارسال دوباره‌ی فرم:** پس از کلیک، دکمه را غیرفعال کنید تا یک کاربر چند درخواست هم‌زمان نفرستد.
- **محدودیت IP:** برای کلیدهای سرور، محدودیت IP را در پنل فعال کنید.
- **مالکیت کلید:** پس از تحویل پروژه، کلید خود را حذف کنید تا مالک پروژه کلید خودش را بسازد.

---

## ۱۱. پشتیبانی و منابع

- وب‌سایت `https://api.ir`
- پنل کاربری `https://p.api.ir`
- نمونه‌کد زبان‌ها `https://s.api.ir/code`
- نسخه‌ی به‌روز OpenAPI در `https://s.api.ir/json`
- مستندات Postman در `https://documenter.getpostman.com/view/40733477/2sAYJ7gJsi`
- وضعیت سرویس‌ها `https://status.api.ir/status/api-ir`
- ایمیل `info@api.ir`
- تلفن `90002244`
- مخزن `https://github.com/api-ir/python-sdk`

</div>
