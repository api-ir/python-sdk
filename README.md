# SDK رسمی Python — api.ir

> رابط رسمی پایتون برای وب‌سرویس‌های **api.ir** — ساده، خوانا، با تنها یک وابستگی (`requests`).
> Python 3.9+ · توابع ساده با type hint · بدون کلاس و بدون async · فقط سمت سرور

**فهرست مطالب**

1. [معرفی api.ir](#۱-معرفی-apiir)
2. [ثبت‌نام و دریافت کلید](#۲-ثبت‌نام-و-دریافت-کلید)
3. [شروع سریع](#۳-شروع-سریع)
4. [قرارداد خروجی](#۴-قرارداد-خروجی)
5. [فهرست کامل وب‌سرویس‌ها](#۵-فهرست-کامل-وب‌سرویس‌ها)
6. [راهنمای هر سرویس](#۶-راهنمای-هر-سرویس)
7. [سناریوهای پرکاربرد](#۷-سناریوهای-پرکاربرد)
8. [تست بدون هزینه](#۸-تست-بدون-هزینه)
9. [مدیریت خطا](#۹-مدیریت-خطا)
10. [نکات امنیتی و عملیاتی](#۱۰-نکات-امنیتی-و-عملیاتی)
11. [پشتیبانی و منابع](#۱۱-پشتیبانی-و-منابع)

---

## ۱. معرفی api.ir

**api.ir** یک **پلتفرم جامع ارائه وب‌سرویس** است که احراز هویت، استعلام‌های هویتی و بانکی، OTP پیامکی و صوتی و پیامک را با **استاندارد واحد** و **پایداری بالا** از طریق **یک کلید یکپارچه** در اختیار شما می‌گذارد.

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

1. **ثبت‌نام**: ساخت حساب کاربری در `https://p.api.ir` — رایگان و **بدون هزینه‌ی اولیه**.
2. **ساخت کلید**: ورود به پنل `https://p.api.ir` و ساخت کلید API؛ هر حساب **۵ کلید رایگان** و اتصال **۵ نرم‌افزار یا پلتفرم** دارد؛ کلید **آنی و لحظه‌ای** فعال می‌شود؛ **مدیریت IP و محدودیت برای هر کلید** از همان پنل انجام می‌شود.
3. **قرار دادن کلید در SDK**: کلید را کپی کنید و در متغیر محیطی `APIIR_TOKEN` (یا `TOKEN` در `config.py`) قرار دهید، سپس به بخش ۳ «شروع سریع» بروید. اعتبار حساب و **لاگ همه‌ی فراخوانی‌ها** نیز در همان پنل دیده می‌شود (**پرداخت به‌ازای مصرف**).

> برای هر نرم‌افزار یک کلید مجزا بسازید و پس از تحویل پروژه کلید را حذف کنید.

---

## ۳. شروع سریع

**پیش‌نیاز:** Python 3.9 یا بالاتر.

1. در `https://p.api.ir` ثبت‌نام کنید و یک کلید بسازید (بخش ۲).
2. وابستگی را نصب کنید:

   ```bash
   pip install -r requirements.txt
   ```

3. کلید را به‌صورت متغیر محیطی تنظیم کنید:

   ```bash
   # Linux / macOS
   export APIIR_TOKEN="کلید-شما"

   # Windows (PowerShell)
   $env:APIIR_TOKEN = "کلید-شما"
   ```

4. نمونه کد زیر را اجرا کنید.

سه تنظیم SDK — `TOKEN`، `TIMEOUT` و `SSL_VERIFY` — کنار هم در فایل `config.py` قرار دارند و در چهار زیربخش زیر توضیح داده شده‌اند. `timeout` علاوه بر تنظیم سراسری، در هر فراخوانی نیز قابل تغییر است.

### نمونه کد شروع سریع

```python
from apiir import shahkar

result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print("✅ تطابق تایید شد." if result["data"] is True else "❌ تطابق ندارد.")
```

### احراز هویت

احراز هویت با استاندارد **Bearer Token** انجام می‌شود. کلید از پنل کاربری `https://p.api.ir` ساخته می‌شود (۵ کلید رایگان برای هر حساب). شما فقط متغیر محیطی `APIIR_TOKEN` (یا `config.TOKEN`) را تنظیم می‌کنید و SDK آن را به‌صورت خودکار در هدر `Authorization: Bearer {token}` همه‌ی درخواست‌ها قرار می‌دهد. هیچ تابع سرویسی پارامتر توکن ندارد.

کلید نامعتبر یا تنظیم‌نشده با `success = False` و `code = 401` برمی‌گردد (بخش ۹). محدودیت IP برای هر کلید از همان پنل قابل تنظیم است و توکن فقط سمت سرور نگه‌داری می‌شود.

```python
# config.py
TOKEN = os.getenv("APIIR_TOKEN", "YOUR_API_TOKEN")
TIMEOUT = 30
SSL_VERIFY = True
```

### مهلت پاسخ (timeout)

`config.TIMEOUT` (ثانیه) مهلت سراسری سرویس‌های سبک است و پیش‌فرض آن ۳۰ ثانیه است. هر سرویس ثابت `TIMEOUT` مخصوص خودش را در فایل خودش دارد؛ سرویس‌های حجیم (ویدئو، تصویر Base64، پردازش هوش مصنوعی، ارسال گروهی) مهلت بزرگ‌تری (۱۲۰ ثانیه) دارند و تغییر `config.TIMEOUT` روی آن‌ها اثر ندارد. مهلت هر سرویس در بخش ۶ آمده است.

در هر فراخوانی می‌توانید مهلت را با آرگومان `timeout=` تغییر دهید:

```python
result = shahkar("0010007700", "09120000000", False, timeout=10)
```

وقتی مهلت تمام شود، خروجی همان dict استاندارد با `success = False` و متن خطا در `message` است و هیچ استثنایی پرتاب نمی‌شود.

### اعتبارسنجی SSL

`config.SSL_VERIFY` پیش‌فرض `True` است و گواهی سرور `s.api.ir` را از طریق `verify=` در `requests` بررسی می‌کند. این تنظیم **سراسری** است، برای همه‌ی توابع یکسان اعمال می‌شود و به‌ازای هر فراخوانی قابل تغییر نیست.

فقط اگر محیط داخلی شما خطای گواهی می‌دهد و **فقط به‌صورت موقت** آن را `False` کنید. راه‌حل درست به‌روزرسانی بسته‌ی `certifi` است:

```bash
pip install --upgrade certifi
```

> **هشدار:** خاموش کردن `SSL_VERIFY` امنیت ارتباط را از بین می‌برد و کلید و داده‌های هویتی شما را در معرض شنود قرار می‌دهد.

---

## ۴. قرارداد خروجی

هر تابع سرویس **همیشه** یک `dict` با همین چهار کلید برمی‌گرداند:

| کلید | نوع | توضیح |
|---|---|---|
| `success` | `bool` | فقط وقتی `True` است که سرویس هم `True` برگردانده باشد |
| `code` | `int` | فیلد `code` سرویس؛ معادل عددی `message` |
| `message` | `Optional[str]` | پیام قابل نمایش به کاربر؛ در حالت خطا هرگز `None` نیست |
| `data` | `Any` | فیلد `data` سرویس؛ نوع آن برای هر سرویس در بخش ۶ آمده است |

> همیشه اول `success` را بررسی کنید، سپس در صورت `None` نبودن `data`، مقدار آن را بخوانید.

**الگوی استاندارد مدیریت خطا:**

```python
from apiir import person_info

result = person_info("0010007700", "1370/1/1")

if not result["success"]:
    # ناموفق: پیام را نمایش دهید و متوقف شوید
    print(f"❌ {result['message']} (code: {result['code']})")
elif result["data"] is not None:
    print(result["data"]["firstName"], result["data"]["lastName"])
```

هیچ تابعی استثنا پرتاب نمی‌کند. در هر شرایطی — خطای شبکه، پایان مهلت، خطای SSL، پاسخ غیر ۲۰۰، پاسخ غیرقابل تبدیل — همین dict برمی‌گردد. اگر استثنایی رخ داده باشد، متن آن در `message` است و `code` برابر `0` می‌ماند. کد HTTP در خروجی SDK وجود ندارد.

---

## ۵. فهرست کامل وب‌سرویس‌ها

۶۷ وب‌سرویس، به همان ترتیب OpenAPI (`https://s.api.ir/json`):

| سرویس | نام فارسی | شرح مختصر | پیاده‌سازی |
|---|---|---|---|
| `Echo` | Echo | این وب سرویس برای تمرین، تست، دیباگ و پیاده سازی صحیح و رایگان وب سرویس … | [echo.py](services/echo.py) |
| `Shahkar` | احراز هویت شاهکار | وب سرویس شاهکار تطبیق کد ملی با شماره موبایل را استعلام می نماید | [shahkar.py](services/shahkar.py) |
| `ShahkarLite` | احراز هویت شاهکار Lite | این وب سرویس نسخه Lite وب سرویس شاهکار است | [shahkar_lite.py](services/shahkar_lite.py) |
| `ShahkarPro` | احراز هویت شاهکار Pro | وب سرویس شاهکار پرو تطبیق کد ملی با شماره موبایل را استعلام می نماید | [shahkar_pro.py](services/shahkar_pro.py) |
| `PersonInfo` | استعلام مشخصات هویتی | این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین … | [person_info.py](services/person_info.py) |
| `PersonData` | استعلام مشخصات هویتی 2 | این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین … | [person_data.py](services/person_data.py) |
| `CardMatch` | تطبیق کد ملی با کارت بانکی | با وب سرویس تطبیق کد ملی با کارت بانکی می توانید از دریافت صحیح کارت … | [card_match.py](services/card_match.py) |
| `CardMobileMatch` | تطبیق کارت بانکی با موبایل | با وب سرویس تطبیق موبایل با کارت بانکی می توانید از دریافت صحیح کارت ملی … | [card_mobile_match.py](services/card_mobile_match.py) |
| `IbanMatch` | تطبیق کد ملی با شبا | با وب سرویس استعلام تطبیق کد ملی با شبا می توانید مطمئن شوید که شبا … | [iban_match.py](services/iban_match.py) |
| `IbanMatchPro` | تطبیق کد ملی با شبا پرو (سیاح) | سرویس تطبیق شماره شبا و کد ملی **بدون تاریخ تولد** امکان اعتبارسنجی مالک حساب بانکی … | [iban_match_pro.py](services/iban_match_pro.py) |
| `Call` | وب سرویس تماس تلفنی | این وب سرویس برای برقراری تماس با مشتری است با این وب سرویس می توانید … | [call.py](services/call.py) |
| `CallOTP` | وب سرویس OTP تلفنی | نرخ ارسال پیامک با خط خدماتی از بهترین شبکه پیامکی کمتر 95%است برای همین شرکت … | [call_otp.py](services/call_otp.py) |
| `CallOTPalt` | وب سرویس OTP تلفنی alt | تماس با قابلیت هایی که دارد به عنوان گزینه پشتیبان برای پیامک نیز می باشد | [call_otp_alt.py](services/call_otp_alt.py) |
| `SmsOTP` | وب سرویس OTP پیامکی | برای ارسال کد یا رمز پیامکی به تمامی شماره ها دیگه به خط خدماتی یا … | [sms_otp.py](services/sms_otp.py) |
| `SendSms` | ارسال پیامک خدماتی | این وب سرویس برای ارسال انواع پیامک به تمامی شماره ها با خط اختصاصی و … | [send_sms.py](services/send_sms.py) |
| `VideoVerifySpeechText` | دریافت متن تصادفی ورودی احراز ویدئویی | این سرویس با هر بار اجرا متنی تصاوفی جهت خواندن در احراز ویدئویی تولید می … | [video_verify_speech_text.py](services/video_verify_speech_text.py) |
| `VideoVerify` | احراز ویدئویی بایومتریک | احراز هویت بایومتریک +Live، نوعی احراز بایومتریک ویدئویی است که فیلم کوتاه از چهره فرد … | [video_verify.py](services/video_verify.py) |
| `Enamad` | استعلام دارنده اینماد | با این وب سرویس می توانید وضعیت نماد اعتماد یک وب سایت را استعلام کنید | [enamad.py](services/enamad.py) |
| `IsHoliday` | استعلام تعطیلی امروز | این وب سرویس وضعیت تعطیل بودن امروز را تعیین می کند و برای اجرا یا … | [is_holiday.py](services/is_holiday.py) |
| `Wallpaper` | وب سرویس بگراند پویا برنامه | این وب سرویس به صورت روزانه تصاویر بک گراند جدیدی از سراسر جهان به شما … | [wallpaper.py](services/wallpaper.py) |
| `IPLocation` | وب سرویس تشخیص موقعیت IP | لوکیشن یک IP را بر می گرداند | [ip_location.py](services/ip_location.py) |
| `CheckEmail` | اعتبار سنجی ایمیل | این وب سرویس صحت آدرس و فعال بودن یک ایمیل را استعلام می نماید | [check_email.py](services/check_email.py) |
| `IPIsIran` | وب سرویس تشخیص IP ایرانی | ایرانی بودن IP کاربر را مشخص می کند | [ip_is_iran.py](services/ip_is_iran.py) |
| `MyIP` | وب سرویس دریافت IP برنامه (کلاینت) | شناسه IP شما را بر می گرداند و برای بررسی اتصال به اینترنت و تنظیمات … | [my_ip.py](services/my_ip.py) |
| `BankAccountInfo` | استعلام شبا با شماره حساب | این وب سرویس شماره حساب بانکی را استعلام کرده و شماره شبا را متعلق به … | [bank_account_info.py](services/bank_account_info.py) |
| `BankCardInfo` | استعلام مشخصات کارت بانکی | با این وب سرویس می توانید از طریق شماره کارت، نام دارنده کارت + شماره … | [bank_card_info.py](services/bank_card_info.py) |
| `CardInfo` | استعلام نام مالک کارت بانکی | با این وب سرویس می توانید نام صاحب یک کارت بانکی را استعلام نمایید | [card_info.py](services/card_info.py) |
| `CardToIban` | سرویس تبدیل کارت به شبا | با این وب سرویس می توانید مشخصات شبا یک کارت بانکی را دریافت نمایید | [card_to_iban.py](services/card_to_iban.py) |
| `IbanInfo` | استعلام نام دارنده شبا | با این وب سرویس می توانید نام شخص و نام بانک و وضعیت فعال بودن … | [iban_info.py](services/iban_info.py) |
| `CompanyInfo` | استعلام شخص حقوقی | این وب سرویس با دریافت شناسه ملی، اطلاعات ثبتی آن شخص حقوقی ( شرکت یا … | [company_info.py](services/company_info.py) |
| `CompanyMembers` | استعلام اعضای هیئت مدیره | فهرست اعضای هیئت مدیره یک شرکت یا سازمان را همراه با اطلاعات مربوط به سمت‌ها … | [company_members.py](services/company_members.py) |
| `CompanyNewspapers` | استعلام اگهی های روزنامه رسمی | این وب سرویس اطلاعات آگهی‌های منتشر شده در روزنامه‌های رسمی و محلی شرکت ها استعلام … | [company_newspapers.py](services/company_newspapers.py) |
| `CompanySignatories` | استعلام صاحبین حق امضا شرکت‌ها | تایید قرارداد ها و امضاء اسناد تنها توسط امضاء دار معتبر است | [company_signatories.py](services/company_signatories.py) |
| `TaxRecords` | استعلام پرونده ها مالیاتی | با استفاده از این سرویس می توانید پرونده یا پرونده های مالیاتی و وضعیت ثبت … | [tax_records.py](services/tax_records.py) |
| `GeoToAddress` | تبدیل لوکیشن به آدرس | این وب سرویس با دریافت مختصات نقطه Latitude و Longitude آدرس را بر می گرداند | [geo_to_address.py](services/geo_to_address.py) |
| `PostalCodeInfo` | سرویس استعلام کدپستی | با این وب سرویس می توانید با داشتن کد پستی آدرس دقیق آن را از … | [postal_code_info.py](services/postal_code_info.py) |
| `PostalCodePro` | سرویس استعلام کدپستی نسخه Pro | با این وب سرویس می توانید با داشتن کد پستی آدرس دقیق آن را از … | [postal_code_pro.py](services/postal_code_pro.py) |
| `PostalTracking` | سرویس رهیگیری بسته پستی | با سرویس استعلام مرسولات پستی می‌توانید وضعیت بسته‌های پستی خود را به‌سادگی و در هر … | [postal_tracking.py](services/postal_tracking.py) |
| `PostalCodeLocation` | سرویس دریافت لوکیشن با کدپستی | وب سرویس استعلام و دریافت لوکیشن با کد پستی، این وب سرویس نقش مهمی در … | [postal_code_location.py](services/postal_code_location.py) |
| `ChatGPT` | وب سرویس Chat GPT | این وب سرویس gpt ورژن 4 است که دسترسی ان برای ایرانیان با محدودیت هایی … | [chat_gpt.py](services/chat_gpt.py) |
| `TextToSpeech` | تبدیل متن به صوت با هوش مصنوعی بومی | این وب سرویس تبدیل متن های کوتاه به صوت با هوش مصنوعی کاربرد دارد نکته … | [text_to_speech.py](services/text_to_speech.py) |
| `Sana` | استعلام سامانه ثنا | این وب سرویس با دریافت شماره شناسه ملی، وضعیت داشتن یا نداشتن شماره ثنا را … | [sana.py](services/sana.py) |
| `UnpaidCheque` | استعلام تعداد چک برگشتی | در این نسخه علاوه بر تعداد چک ، مبلغ چک های برگشت خورده نیز استعلام … | [unpaid_cheque.py](services/unpaid_cheque.py) |
| `UnpaidChequeLite` | استعلام تعداد چک برگشتی Lite | این سرویس به بانک ها و کسب وکارها کمک می کند تا ریسک اعتباری مشتریان … | [unpaid_cheque_lite.py](services/unpaid_cheque_lite.py) |
| `UnpaidChequePro` | استعلام تعداد چک برگشتی پرو | در نسخه پرو علاوه بر تعداد چک و مبلغ چک برگشتی، لیست چک ها به … | [unpaid_cheque_pro.py](services/unpaid_cheque_pro.py) |
| `ChequeColor` | استعلام رنگ چک صیادی | سرویس «استعلام رنگ چک» به شما کمک می‌کند قبل از دریافت چک، از اعتبار مالی … | [cheque_color.py](services/cheque_color.py) |
| `ChequeInfo` | استعلام مشخصات چک صیادی | با وب‌سرویس «استعلام شناسه چک صیادی»، می‌توانید اطلاعات کامل و دقیق چک‌ها را در عرض … | [cheque_info.py](services/cheque_info.py) |
| `License` | استعلام اعتبار مجوز شغلی | با این وب سرویس می توانید اعتبار مجوز شغلی (پروانه کسب) شخصی یا شرکتی را … | [license.py](services/license.py) |
| `MedicalLicense` | استعلام اعتبار پروانه پزشکی | با این وب سرویس می توانید اعتبار پروانه پزشکی را استعلام بگیرید | [medical_license.py](services/medical_license.py) |
| `ActiveLoans` | استعلام تسهیلات فعال بانکی | وب‌سرویس استعلام تسهیلات فعال روشی آسان برای مشاهده تسهیلات و وام‌های فعال مشتری است | [active_loans.py](services/active_loans.py) |
| `PassportStatus` | استعلام وضعیت پاسپورت | اگر در زمینه گردشگری فعالیت می کنید و می خواهید اعتبار پاسپورت فرد را چک … | [passport_status.py](services/passport_status.py) |
| `DrivingScore` | استعلام نمره منفی گواهینامه | اطلاعات مربوط به نمرات منفی ثبت‌شده روی گواهینامه رانندگی را ارائه می‌دهد | [driving_score.py](services/driving_score.py) |
| `DrivingLisense` | استعلام گواهینامه رانندگی قدیم | وب سرویس استعلام گواهینامه رانندگی، این امکان را به شما می دهد که اعتبار گواهینامه … | [driving_lisense.py](services/driving_lisense.py) |
| `DrivingLicense` | استعلام گواهینامه رانندگی جدید | وب سرویس استعلام گواهینامه رانندگی، این امکان را به شما می دهد که اعتبار گواهینامه … | [driving_license.py](services/driving_license.py) |
| `MilitaryStatus` | استعلام خدمت سربازی | این وب سرویس با دریافت کد ملی، کد وضعیت نظام وظیفه، توضیحات مرتبط با وضعیت … | [military_status.py](services/military_status.py) |
| `ActivePlates` | استعلام پلاک های فعال | سرویس «لیست پلاک‌های فعال» امکان دسترسی ساده و امن به تمام پلاک‌های فعال متعلق به … | [active_plates.py](services/active_plates.py) |
| `PlateHistory` | استعلام تاریخچه پلاک | با سرویس «تاریخچه پلاک» می توانید با وارد کردن شماره پلاک و کد ملی مالک، … | [plate_history.py](services/plate_history.py) |
| `VehicleCard` | استعلام کارت و سند خودرو | اطلاعات مربوط به کارت خودرو و سند مالکیت را ارائه می‌دهد تا صحت و اعتبار … | [vehicle_card.py](services/vehicle_card.py) |
| `VehicleInfo` | استعلام مشخصات و مدل خودرو | این سرویس با دریافت کد ملی و شماره پلاک شماره موتور ، شماره شاسی، شماره … | [vehicle_info.py](services/vehicle_info.py) |
| `VehicleViolation` | وب سرویس استعلام خلافی خودرو | از طریق این وب سرویس می تواند میزان خلافی های خودرو را استعلام نمود | [vehicle_violation.py](services/vehicle_violation.py) |
| `NationalityStatus` | استعلام وضعیت اتباع | این وب سرویس اطلاعات کارت اتباع را از مراجع انتظامی استعلام می نماید و اعتبار … | [nationality_status.py](services/nationality_status.py) |
| `WatterBill` | وب سرویس قبض آب | وضعیت پرداخت قبوض آب مشترکین را بررسی و اطلاعات دقیق از بدهی‌ها و پرداخت‌های انجام‌شده … | [watter_bill.py](services/watter_bill.py) |
| `WatterBillInfo` | وب سرویس قبض آب با جزئیات | وضعیت پرداخت قبوض آب مشترکین به همراه مشخصات استعلام می نماید | [watter_bill_info.py](services/watter_bill_info.py) |
| `GasBill` | وب سرویس قبض گاز | وضعیت پرداخت و بدهی‌های قبوض گاز مشترکین را به‌صورت دقیق ارائه می‌کند | [gas_bill.py](services/gas_bill.py) |
| `GasBillInfo` | وب سرویس قبض گاز با جزئیات | وضعیت پرداخت و بدهی های قبوض گاز مشترکین به همراه مشخصات اشتراک را استعلام می … | [gas_bill_info.py](services/gas_bill_info.py) |
| `PowerBill` | وب سرویس قبض برق | اطلاعات مربوط به وضعیت پرداخت قبوض برق و بدهی‌های مشترک را ارائه می‌دهد | [power_bill.py](services/power_bill.py) |
| `PowerBillInfo` | وب سرویس قبض برق با جزئیات | اطلاعات مربوط به وضعیت پرداخت قبوض برق + مشخصات مشترک را استعلام می نماید | [power_bill_info.py](services/power_bill_info.py) |

---

## ۶. راهنمای هر سرویس

نام پارامترها در پایتون snake_case است و SDK آن‌ها را به کلیدهای JSON سرویس (camelCase) نگاشت می‌کند. هر تابع علاوه بر پارامترهای زیر، آرگومان اختیاری `timeout` را نیز می‌پذیرد (بخش ۳ — «مهلت پاسخ»).

### `Echo` — Echo

**کاربرد:** این وب سرویس برای تمرین، تست، دیباگ و پیاده سازی صحیح و رایگان وب سرویس ها قبل از پیاده سازی عملیاتی می باشد و ساختار آن با دیگر وب سرویس ها یکسان در نظر گرفته شده که بتوانید به آسانی …

**فایل:** [echo.py](services/echo.py) — **تابع:** `echo()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `name` | `str` | بله | نام شما؟ | `"علی"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import echo

result = echo("علی")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `greeting` | `str` | دیتا نمونه رشته ای : پیام  خوش‌آمدگویی |
| `job` | `str` | دیتا نمونه رشته ای : شغل |
| `quirks` | `list[str]` | دیتا نمونه لیست : خصوصیات |
| `tokenStatus` | `bool` | دیتا نمونه بولین : وضعیت توکن/کلید |

### `Shahkar` — احراز هویت شاهکار

**کاربرد:** وب سرویس شاهکار تطبیق کد ملی با شماره موبایل را استعلام می نماید

**فایل:** [shahkar.py](services/shahkar.py) — **تابع:** `shahkar()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |
| `is_company` | `bool` | بله | حقوقی یا حقیقی | `false` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import shahkar

result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `ShahkarLite` — احراز هویت شاهکار Lite

**کاربرد:** این وب سرویس نسخه Lite وب سرویس شاهکار است

**فایل:** [shahkar_lite.py](services/shahkar_lite.py) — **تابع:** `shahkar_lite()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import shahkar_lite

result = shahkar_lite("0010007700", "09120000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `ShahkarPro` — احراز هویت شاهکار Pro

**کاربرد:** وب سرویس شاهکار پرو تطبیق کد ملی با شماره موبایل را استعلام می نماید

**فایل:** [shahkar_pro.py](services/shahkar_pro.py) — **تابع:** `shahkar_pro()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |
| `is_company` | `bool` | بله | حقوقی یا حقیقی | `false` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import shahkar_pro

result = shahkar_pro("0010007700", "09120000000", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `PersonInfo` — استعلام مشخصات هویتی

**کاربرد:** این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین طور زنده بودن یک فرد را از ثبت احوال استعلام می نماید

**فایل:** [person_info.py](services/person_info.py) — **تابع:** `person_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `birth_date` | `str` | بله | تاریخ تولد به فرمت : 1370/1/1 | `"1371/1/1"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import person_info

result = person_info("0010007700", "1371/1/1")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `nationalCode` | `str` | کد ملی استعلام شده |
| `firstName` | `str` | نام |
| `lastName` | `str` | نام خانوادگی |
| `fatherName` | `str` | نام پدر |
| `gender` | `int` | جنسیت (زن/مرد) |
| `alive` | `bool` | وضعیت حیات (زنده/مرده) |

### `PersonData` — استعلام مشخصات هویتی 2

**کاربرد:** این وب سرویس با دریافت کد ملی و تاریخ تولد صحیح مشخصات هویتی و همین طور زنده بودن یک فرد را همراه با عکس کارت ملی از ثبت احوال استعلام می نماید

**فایل:** [person_data.py](services/person_data.py) — **تابع:** `person_data()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `birth_date` | `str` | بله | تاریخ تولد به فرمت : 1370/1/1 | `"1371/1/1"` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — پاسخ شامل تصویر کارت ملی به‌صورت Base64 است

**نمونه کد:**

```python
from apiir import person_data

result = person_data("0010007700", "1371/1/1")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `nationalCode` | `str` | کد ملی |
| `firstName` | `str` | نام |
| `lastName` | `str` | نام خانوادگی |
| `fatherName` | `str` | نام پدر |
| `gender` | `int` | جنسیت آقا=1 خانم=2 |
| `alive` | `bool` | زنده بودن |
| `imageBase64` | `str` | تصویر به فرمت base64 در صورت وجود |

**نکته:**

- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `person_data(..., timeout=180)`.

### `CardMatch` — تطبیق کد ملی با کارت بانکی

**کاربرد:** با وب سرویس تطبیق کد ملی با کارت بانکی می توانید از دریافت صحیح کارت ملی متعلق به مشتری مطمئن شوید

**فایل:** [card_match.py](services/card_match.py) — **تابع:** `card_match()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `birth_date` | `str` | بله | تاریخ تولد به فرمت : 1370/1/1 | `"1371/1/1"` |
| `card_number` | `str` | بله | شماره کارت بانکی | `"6037990000000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import card_match

result = card_match("0010007700", "1371/1/1", "6037990000000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `CardMobileMatch` — تطبیق کارت بانکی با موبایل

**کاربرد:** با وب سرویس تطبیق موبایل با کارت بانکی می توانید از دریافت صحیح کارت ملی متعلق به مشتری مطمئن شوید

**فایل:** [card_mobile_match.py](services/card_mobile_match.py) — **تابع:** `card_mobile_match()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |
| `card_number` | `str` | بله | شماره کارت بانکی | `"6037990000000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import card_mobile_match

result = card_mobile_match("09120000000", "6037990000000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `IbanMatch` — تطبیق کد ملی با شبا

**کاربرد:** با وب سرویس استعلام تطبیق کد ملی با شبا می توانید مطمئن شوید که شبا دریافتی متعلق به کد ملی مشتری باشد

**فایل:** [iban_match.py](services/iban_match.py) — **تابع:** `iban_match()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `birth_date` | `str` | بله | تاریخ تولد به فرمت : 1370/1/1 | `"1371/1/1"` |
| `iban` | `str` | بله | شماره شبا 26 رقمی به فرمت IR000000000000000000000000 | `"IR820540102680020817909002"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import iban_match

result = iban_match("0010007700", "1371/1/1", "IR820540102680020817909002")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `IbanMatchPro` — تطبیق کد ملی با شبا پرو (سیاح)

**کاربرد:** سرویس تطبیق شماره شبا و کد ملی **بدون تاریخ تولد** امکان اعتبارسنجی مالک حساب بانکی را به‌صورت سریع و امن برای کسب‌وکارها فراهم می‌کند

**فایل:** [iban_match_pro.py](services/iban_match_pro.py) — **تابع:** `iban_match_pro()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `iban` | `str` | بله | شماره شبا 26 رقمی به فرمت IR000000000000000000000000 | `"IR820540102680020817909002"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import iban_match_pro

result = iban_match_pro("0010007700", "IR820540102680020817909002")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `Call` — وب سرویس تماس تلفنی

**کاربرد:** این وب سرویس برای برقراری تماس با مشتری است با این وب سرویس می توانید پیام های طولانی را از طریق تماس به مشتری اعلام کنید

**فایل:** [call.py](services/call.py) — **تابع:** `call()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `voice_id` | `str` | بله | شناسه فایل صوتی | `"397FB7F7-38A5-4748-A72B-352FF36B0D71"` |
| `numbers` | `list[str]` | بله | لیستی از شماره موبایل ها یا تلفن های ثابت | `["09120000000", "02112345678"]` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — ارسال گروهی تماس به فهرستی از شماره‌ها

**نمونه کد:**

```python
from apiir import call

result = call("397FB7F7-38A5-4748-A72B-352FF36B0D71", ["09120000000", "02112345678"])

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

**نکته:**

- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `call(..., timeout=180)`.

### `CallOTP` — وب سرویس OTP تلفنی

**کاربرد:** نرخ ارسال پیامک با خط خدماتی از بهترین شبکه پیامکی کمتر 95%است برای همین شرکت هایی مثل دیجیکالا و بانی مد ارسال کد تلفنی را به عنوان پشتیبان پیامک پیاده سازی کردند

**فایل:** [call_otp.py](services/call_otp.py) — **تابع:** `call_otp()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | `str` | بله | کد یکبار مصرف یا OTP | `"12345"` |
| `number` | `str` | بله | شماره موبایل 09121112222 یا تلفن ثابت به فرمت 02122228888 | `"09121112222"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import call_otp

result = call_otp("12345", "09121112222")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `CallOTPalt` — وب سرویس OTP تلفنی alt

**کاربرد:** تماس با قابلیت هایی که دارد به عنوان گزینه پشتیبان برای پیامک نیز می باشد

**فایل:** [call_otp_alt.py](services/call_otp_alt.py) — **تابع:** `call_otp_alt()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | `str` | بله | کد یکبار مصرف یا OTP | `"1234"` |
| `number` | `str` | بله | شماره موبایل 09121112222 یا تلفن ثابت به فرمت 02122228888 | `"09121112222"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import call_otp_alt

result = call_otp_alt("1234", "09121112222")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `SmsOTP` — وب سرویس OTP پیامکی

**کاربرد:** برای ارسال کد یا رمز پیامکی به تمامی شماره ها دیگه به خط خدماتی یا خرید پنل پیامکی نیازی ندارید

**فایل:** [sms_otp.py](services/sms_otp.py) — **تابع:** `sms_otp()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | `str` | بله | کد یا OTP | `"123456"` |
| `mobile` | `str` | بله | موبایل به فرمت 09121112222 | `"09120000000"` |
| `template` | `int` | خیر | کد=0 کد ورود=1 کد تایید=2 رمز=3 رمز ورود=4  و برای افزودن نام به انتها پیامک به پشتیبانی پیام دهید | `1` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import sms_otp

result = sms_otp("123456", "09120000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

**نکته:**

- پارامتر `template` اختیاری است و پیش‌فرض آن `1` است؛ فقط در صورت نیاز مقدار دهید.

### `SendSms` — ارسال پیامک خدماتی

**کاربرد:** این وب سرویس برای ارسال انواع پیامک به تمامی شماره ها با خط اختصاصی و خدماتی می باشد

**فایل:** [send_sms.py](services/send_sms.py) — **تابع:** `send_sms()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `message` | `str` | بله | متن پیامک | `"کاربر گرامی بسته شما با شماره 1828772 به پست ارسال شد"` |
| `mobiles` | `list[str]` | بله | موبابل ها به صورت لیست | `["09120001111", "09120002222"]` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — ارسال گروهی پیامک به فهرستی از شماره‌ها

**نمونه کد:**

```python
from apiir import send_sms

result = send_sms("کاربر گرامی بسته شما با شماره 1828772 به پست ارسال شد", ["09120001111", "09120002222"])

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `int`):

```json
0
```

**نکته:**

- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `send_sms(..., timeout=180)`.

### `VideoVerifySpeechText` — دریافت متن تصادفی ورودی احراز ویدئویی

**کاربرد:** این سرویس با هر بار اجرا متنی تصاوفی جهت خواندن در احراز ویدئویی تولید می کند

**فایل:** [video_verify_speech_text.py](services/video_verify_speech_text.py) — **تابع:** `video_verify_speech_text()`

**پارامترها:** این سرویس ورودی ندارد.

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import video_verify_speech_text

result = video_verify_speech_text()

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `str`):

```json
"..."
```

**نکته:**

- این سرویس ورودی ندارد؛ تابع بدون آرگومان فراخوانی می‌شود و بدنه‌ی `{}` ارسال می‌گردد.

### `VideoVerify` — احراز ویدئویی بایومتریک

**کاربرد:** احراز هویت بایومتریک +Live، نوعی احراز بایومتریک ویدئویی است که فیلم کوتاه از چهره فرد گرفته شده و با اطلاعات هویتی و تصویر کارت ملی وی مقایسه می گردد و در نهایت تطبیق انها اعلام می شود و زنده سنجی …

**فایل:** [video_verify.py](services/video_verify.py) — **تابع:** `video_verify()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `birth_date` | `str` | بله | تاریخ تولد به فرمت : 1370/1/1 | `"1371/1/1"` |
| `serial_number` | `str` | بله | سریال پشت کارت ملی یا رهیگیری رسید کارت ملی | `"i1R8389398"` |
| `video_base64` | `str` | بله | ویدئوی سلفی کاربر به صورت بیس64 و حداکثر 5مگابایت | `"iVBORw0KGgoAAAANSUhEUgAA..."` |
| `speech_text` | `str` | بله | متنی تصادفی که فرد در زمان ضبط می خواند و از متد VideoSpeechText دریافت کنید | `"بهار فصل شگوفه هاست"` |
| `matching_threshold` | `int` | خیر | حد آستانه تطبیق چهره | `80` |
| `liveness_threshold` | `int` | خیر | حد آستانه زنده سنجی | `80` |
| `speech_threshold` | `int` | خیر | حد آستانه تطبیق گفتار | `50` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — ارسال ویدئوی Base64 تا ۵ مگابایت و پردازش بایومتریک زمان‌بر

**نمونه کد:**

```python
from apiir import video_verify

result = video_verify("0010007700", "1371/1/1", "i1R8389398", "iVBORw0KGgoAAAANSUhEUgAA...", "بهار فصل شگوفه هاست")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `matchingScore` | `int` | میزان تطبیق چهره |
| `isMatch` | `bool` | تطبیق |
| `livenessScore` | `int` | میزان تطبیق زنده سنجی |
| `isLiveness` | `bool` | زنده بودن |
| `speechScore` | `int` | میزان تطبیق گفتار |
| `isSpeechMatched` | `bool` | تطبیق گفتار |
| `isPassed` | `bool` | نتیجه نهایی |

**نکته:**

- پارامتر `matching_threshold` اختیاری است و پیش‌فرض آن `80` است؛ فقط در صورت نیاز مقدار دهید.
- پارامتر `liveness_threshold` اختیاری است و پیش‌فرض آن `80` است؛ فقط در صورت نیاز مقدار دهید.
- پارامتر `speech_threshold` اختیاری است و پیش‌فرض آن `50` است؛ فقط در صورت نیاز مقدار دهید.
- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `video_verify(..., timeout=180)`.
- برای تبدیل فایل ویدئو به Base64 از کتابخانه‌ی استاندارد استفاده کنید:

```python
import base64

with open("selfie.mp4", "rb") as f:
    video_base64 = base64.b64encode(f.read()).decode("ascii")
```

### `Enamad` — استعلام دارنده اینماد

**کاربرد:** با این وب سرویس می توانید وضعیت نماد اعتماد یک وب سایت را استعلام کنید

**فایل:** [enamad.py](services/enamad.py) — **تابع:** `enamad()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `domain` | `str` | بله | نام دامنه | `"mci.ir"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import enamad

result = enamad("mci.ir")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `domain` | `str` | — |
| `title` | `str` | — |
| `province` | `str` | — |
| `city` | `str` | — |
| `star` | `int` | — |
| `addDate` | `str` | — |
| `expDate` | `str` | — |

### `IsHoliday` — استعلام تعطیلی امروز

**کاربرد:** این وب سرویس وضعیت تعطیل بودن امروز را تعیین می کند و برای اجرا یا توقف برخی سرویس ها در روز های تعطیل کاربرد دارد

**فایل:** [is_holiday.py](services/is_holiday.py) — **تابع:** `is_holiday()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `weekend` | `bool` | خیر | تعطیلات آخر هفته هم لحاظ شود؟ | `true` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import is_holiday

result = is_holiday()

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

**نکته:**

- پارامتر `weekend` اختیاری است و پیش‌فرض آن `True` است؛ فقط در صورت نیاز مقدار دهید.

### `Wallpaper` — وب سرویس بگراند پویا برنامه

**کاربرد:** این وب سرویس به صورت روزانه تصاویر بک گراند جدیدی از سراسر جهان به شما نمایش می دهد که می تواند محیط نرم افزار و سایت شما را جذاب کند

**فایل:** [wallpaper.py](services/wallpaper.py) — **تابع:** `wallpaper()`

**پارامترها:** این سرویس ورودی ندارد.

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import wallpaper

result = wallpaper()

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `str`):

```json
"..."
```

**نکته:**

- این سرویس ورودی ندارد؛ تابع بدون آرگومان فراخوانی می‌شود و بدنه‌ی `{}` ارسال می‌گردد.

### `IPLocation` — وب سرویس تشخیص موقعیت IP

**کاربرد:** لوکیشن یک IP را بر می گرداند

**فایل:** [ip_location.py](services/ip_location.py) — **تابع:** `ip_location()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `ip` | `str` | بله | آی پی ورژن 4 | `"5.212.154.19"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import ip_location

result = ip_location("5.212.154.19")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `query` | `str` | آی پی استعلام شده |
| `status` | `str` | وضعیت |
| `country` | `str` | کشور |
| `countryCode` | `str` | کد کشور |
| `region` | `str` | کد منطقه |
| `regionName` | `str` | نام منطقه |
| `city` | `str` | شهر |
| `zip` | `str` | کد پستی |
| `lat` | `float` | طول جغرافیایی |
| `lon` | `float` | عرض جغرافیایی |
| `timezone` | `str` | منطقه |
| `isp` | `str` | آی اس پی |
| `org` | `str` | سازمان |
| `as` | `str` | شناسه بین‌المللی سیستم شبکه |

### `CheckEmail` — اعتبار سنجی ایمیل

**کاربرد:** این وب سرویس صحت آدرس و فعال بودن یک ایمیل را استعلام می نماید

**فایل:** [check_email.py](services/check_email.py) — **تابع:** `check_email()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `email` | `str` | بله | ایمیل | `"info@api.ir"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import check_email

result = check_email("info@api.ir")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `IPIsIran` — وب سرویس تشخیص IP ایرانی

**کاربرد:** ایرانی بودن IP کاربر را مشخص می کند

**فایل:** [ip_is_iran.py](services/ip_is_iran.py) — **تابع:** `ip_is_iran()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `ip` | `str` | بله | آی پی ورژن 4 | `"192.168.1.1"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import ip_is_iran

result = ip_is_iran("192.168.1.1")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `MyIP` — وب سرویس دریافت IP برنامه (کلاینت)

**کاربرد:** شناسه IP شما را بر می گرداند و برای بررسی اتصال به اینترنت و تنظیمات دیگر کاربرد دارد و یا محدودیت IP روی کلید ها کاربرد دارد

**فایل:** [my_ip.py](services/my_ip.py) — **تابع:** `my_ip()`

**پارامترها:** این سرویس ورودی ندارد.

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import my_ip

result = my_ip()

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `str`):

```json
"..."
```

**نکته:**

- این سرویس ورودی ندارد؛ تابع بدون آرگومان فراخوانی می‌شود و بدنه‌ی `{}` ارسال می‌گردد.

### `BankAccountInfo` — استعلام شبا با شماره حساب

**کاربرد:** این وب سرویس شماره حساب بانکی را استعلام کرده و شماره شبا را متعلق به آن حساب را ارائه می دهد

**فایل:** [bank_account_info.py](services/bank_account_info.py) — **تابع:** `bank_account_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `account_number` | `str` | بله | شماره حساب بانکی | `"3022.100.18878774.1"` |
| `bank_code` | `str` | خیر | مرکزی=010 صنعت‌ومعدن=011 ملت=012 رفاه=013 مسکن=014 سپه=015 کشاورزی=016 ملی=017 تجارت=018 صادرات=019 توسعه‌صادرات=020 پست‌بانک=021 توسعه‌تعاون=022 کارآفرین=053 پارسیان=054 اقتصادنوین=055 سامان=056 پاسارگاد=057 سرمایه=058 سینا=059 مهرایران=060 شهر=061 آینده=062 گردشگری=064 دی=066 ایران‌زمین=069 رسالت=070 ملل=075 خاورمیانه=080 | `"012"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import bank_account_info

result = bank_account_info("3022.100.18878774.1")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "iban": "IR820540102680020817909002",
  "active": true,
  "owners": [
    "مالک ۱",
    "مالک ۲"
  ]
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `iban` | `str` | شماره شبا |
| `active` | `bool` | وضعیت فعال بودن |
| `owners` | `list[str]` | مالک کارت |

**نکته:**

- پارامتر `bank_code` اختیاری است؛ اگر مقدار ندهید در بدنه‌ی درخواست ارسال نمی‌شود.

### `BankCardInfo` — استعلام مشخصات کارت بانکی

**کاربرد:** با این وب سرویس می توانید از طریق شماره کارت، نام دارنده کارت + شماره شبا + شماره حساب را استعلام نمایید

**فایل:** [bank_card_info.py](services/bank_card_info.py) — **تابع:** `bank_card_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | `str` | بله | شماره کارت | `"6037990000000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import bank_card_info

result = bank_card_info("6037990000000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "name": "امیر تبریزی",
  "iban": "IR820540102680020817909002",
  "accountNumber": "122.344.1234567890.1"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `name` | `str` | نام کارت |
| `iban` | `str` | شماره شبا |
| `accountNumber` | `str` | شماره حساب |

### `CardInfo` — استعلام نام مالک کارت بانکی

**کاربرد:** با این وب سرویس می توانید نام صاحب یک کارت بانکی را استعلام نمایید

**فایل:** [card_info.py](services/card_info.py) — **تابع:** `card_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | `str` | بله | شماره کارت بانکی | `"6037990000000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import card_info

result = card_info("6037990000000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "name": "بانک ملت"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `name` | `str` | نام کارت |

### `CardToIban` — سرویس تبدیل کارت به شبا

**کاربرد:** با این وب سرویس می توانید مشخصات شبا یک کارت بانکی را دریافت نمایید

**فایل:** [card_to_iban.py](services/card_to_iban.py) — **تابع:** `card_to_iban()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `card_number` | `str` | بله | — | `"6037990000000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import card_to_iban

result = card_to_iban("6037990000000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "name": "علی رضایی",
  "iban": "IR820540102680020817909002",
  "bankName": "بانک ملت"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `name` | `str` | نام |
| `iban` | `str` | شبا |
| `bankName` | `str` | نام بانک |

### `IbanInfo` — استعلام نام دارنده شبا

**کاربرد:** با این وب سرویس می توانید نام شخص و نام بانک و وضعیت فعال بودن شبا بانکی را استعلام نمایید

**فایل:** [iban_info.py](services/iban_info.py) — **تابع:** `iban_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `iban` | `str` | بله | شماره شبا 26 رقمی به فرمت IR000000000000000000000000 | `"IR820540102680020817909002"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import iban_info

result = iban_info("IR820540102680020817909002")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "name": "علی رضایی",
  "bankName": "بانک ملت",
  "active": true
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `name` | `str` | نام |
| `bankName` | `str` | نام بانک |
| `active` | `bool` | فعال  است؟ |

### `CompanyInfo` — استعلام شخص حقوقی

**کاربرد:** این وب سرویس با دریافت شناسه ملی، اطلاعات ثبتی آن شخص حقوقی ( شرکت یا موسسه یا سازمان) را استعلام می نماید

**فایل:** [company_info.py](services/company_info.py) — **تابع:** `company_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | `str` | بله | شناسه ملی شرکت | `"14007650912"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import company_info

result = company_info("14007650912")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "companyType": "شركت سهامي خاص",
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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `companyType` | `str` | نوع شرکت |
| `name` | `str` | نام شرکت |
| `nationalID` | `int` | شناسه ملی |
| `registerNumber` | `int` | شماره ثبت |
| `registerDate` | `str` | تاریخ ثبت |
| `active` | `bool` | وضعیت فعال بودن |
| `address` | `str` | آدرس ثبتی |
| `postalCode` | `str` | کد پستی |
| `province` | `str` | استان |
| `city` | `str` | شهر |
| `endDate` | `str` | تاریخ انحلال |

### `CompanyMembers` — استعلام اعضای هیئت مدیره

**کاربرد:** فهرست اعضای هیئت مدیره یک شرکت یا سازمان را همراه با اطلاعات مربوط به سمت‌ها و وضعیت آنها ارائه می‌دهد

**فایل:** [company_members.py](services/company_members.py) — **تابع:** `company_members()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | `str` | بله | شناسه ملی شرکت | `"14007650912"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import company_members

result = company_members("14007650912")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `boardMembers` | `list[dict]` | اعضاء شرکت |
| `shareHolders` | `list[dict]` | سهامدار |

### `CompanyNewspapers` — استعلام اگهی های روزنامه رسمی

**کاربرد:** این وب سرویس اطلاعات آگهی‌های منتشر شده در روزنامه‌های رسمی و محلی شرکت ها استعلام می نماید

**فایل:** [company_newspapers.py](services/company_newspapers.py) — **تابع:** `company_newspapers()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | `str` | بله | شناسه ملی شرکت | `"14007650912"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import company_newspapers

result = company_newspapers("14007650912")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `list[dict]`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `newsID` | `int` | شناسه |
| `title` | `str` | عنوان |
| `nationalID` | `str` | شناسه ملی |
| `description` | `str` | متن روزنامه |
| `capital` | `int` | مقدار افزایش/کاهش سرمایه |
| `publicationDate` | `str` | تاریخ انتشار |
| `number` | `str` | شماره روزنامه |
| `city` | `str` | شهر روزنامه |
| `page` | `int` | صفحه روزنامه |
| `letterDate` | `str` | تاریخ نامه |
| `letterNumber` | `str` | شماره نامه |

### `CompanySignatories` — استعلام صاحبین حق امضا شرکت‌ها

**کاربرد:** تایید قرارداد ها و امضاء اسناد تنها توسط امضاء دار معتبر است

**فایل:** [company_signatories.py](services/company_signatories.py) — **تابع:** `company_signatories()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_id` | `str` | بله | شناسه ملی شرکت | `"14000567890"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import company_signatories

result = company_signatories("14000567890")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `allowedTopics` | `str` | موضوعات مجاز |
| `signholders` | `dict` | صاحبان امضای مجاز اجباری و معمولی |
| `signatureFullText` | `str` | متن کامل اگهی |
| `newspaperDate` | `str` | تاریخ روزنامه |
| `newsletterDate` | `str` | تاریخ نامه |
| `title` | `str` | نام شرکت |
| `boardMembers` | `list[dict]` | لیست اعضا سهام داران |

### `TaxRecords` — استعلام پرونده ها مالیاتی

**کاربرد:** با استفاده از این سرویس می توانید پرونده یا پرونده های مالیاتی و وضعیت ثبت نام اشخاص حقیقی یا حقوقی را استعلام بگیرید

**فایل:** [tax_records.py](services/tax_records.py) — **تابع:** `tax_records()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `inquiry_code` | `str` | بله | شماره ملی حقیقی/ شناسه ملی حقوقی/ شماره فراگیر/ شماره رهگیری/ شماره اقتصادی | `"14007650912"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import tax_records

result = tax_records("14007650912")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `records` | `list[dict]` | لیست پرونده ها |

### `GeoToAddress` — تبدیل لوکیشن به آدرس

**کاربرد:** این وب سرویس با دریافت مختصات نقطه Latitude و Longitude آدرس را بر می گرداند

**فایل:** [geo_to_address.py](services/geo_to_address.py) — **تابع:** `geo_to_address()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `latitude` | `float` | بله | طول جغرافیایی | `35.6892` |
| `longitude` | `float` | بله | عرض جغرافیایی | `51.389` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import geo_to_address

result = geo_to_address(35.6892, 51.389)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "province": "تهران",
  "city": "تهران",
  "address": "تهران، خیابان انقلاب، پلاک 12"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `province` | `str` | استان |
| `city` | `str` | شهر |
| `address` | `str` | آدرس |

### `PostalCodeInfo` — سرویس استعلام کدپستی

**کاربرد:** با این وب سرویس می توانید با داشتن کد پستی آدرس دقیق آن را از پست استعلام کنید

**فایل:** [postal_code_info.py](services/postal_code_info.py) — **تابع:** `postal_code_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | `str` | بله | کد پستی | `"1234567890"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import postal_code_info

result = postal_code_info("1234567890")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `province` | `str` | استان |
| `city` | `str` | شهر |
| `town` | `str` | شهرستان / بخش |
| `district` | `str` | منطقه / ناحیه |
| `street` | `str` | خیابان اصلی |
| `street2` | `str` | خیابان فرعی / کوچه |
| `number` | `str` | پلاک |
| `floor` | `str` | طبقه |
| `sideFloor` | `str` | جهت طبقه (مثلاً شرقی یا غربی) |
| `buildingName` | `str` | نام ساختمان |
| `description` | `str` | توضیحات تکمیلی |
| `address` | `str` | آدرس |

### `PostalCodePro` — سرویس استعلام کدپستی نسخه Pro

**کاربرد:** با این وب سرویس می توانید با داشتن کد پستی آدرس دقیق آن را از پست استعلام کنید

**فایل:** [postal_code_pro.py](services/postal_code_pro.py) — **تابع:** `postal_code_pro()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | `str` | بله | کد پستی | `"1234567890"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import postal_code_pro

result = postal_code_pro("1234567890")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `province` | `str` | استان |
| `city` | `str` | شهر |
| `town` | `str` | شهرستان / بخش |
| `district` | `str` | منطقه / ناحیه |
| `street` | `str` | خیابان اصلی |
| `street2` | `str` | خیابان فرعی / کوچه |
| `number` | `str` | پلاک |
| `floor` | `str` | طبقه |
| `sideFloor` | `str` | جهت طبقه (مثلاً شرقی یا غربی) |
| `buildingName` | `str` | نام ساختمان |
| `description` | `str` | توضیحات تکمیلی |
| `address` | `str` | آدرس |
| `mapUrl` | `str` | لینک نمایش لوکیشن |
| `lat` | `float` | عرض جغرافیایی |
| `long` | `float` | طول جغرافیایی |

### `PostalTracking` — سرویس رهیگیری بسته پستی

**کاربرد:** با سرویس استعلام مرسولات پستی می‌توانید وضعیت بسته‌های پستی خود را به‌سادگی و در هر لحظه مشاهده کنید

**فایل:** [postal_tracking.py](services/postal_tracking.py) — **تابع:** `postal_tracking()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `tracking_code` | `str` | بله | کد رهیگیری مرسوله | `"1234567890"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import postal_tracking

result = postal_tracking("1234567890")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `postType` | `str` | نوع ارسال |
| `sourcePostOffice` | `str` | دفتر پست مبدا |
| `source` | `str` | مبدا |
| `destination` | `str` | مقصد |
| `senderName` | `str` | فرستنده |
| `receiverName` | `str` | گیرنده |
| `sourcePostalCode` | `str` | کدپستی مبدا |
| `destinationPostalCode` | `str` | کدپستی مقصد |
| `weight` | `str` | وزن |
| `totalAmount` | `str` | هزینه |
| `details` | `list[dict]` | جزئیات |

### `PostalCodeLocation` — سرویس دریافت لوکیشن با کدپستی

**کاربرد:** وب سرویس استعلام و دریافت لوکیشن با کد پستی، این وب سرویس نقش مهمی در تحویل و ارسال مرسولات پستی و راهنمایی پستی یا پیک دارد

**فایل:** [postal_code_location.py](services/postal_code_location.py) — **تابع:** `postal_code_location()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `postal_code` | `str` | بله | کد پستی | `"1234567890"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import postal_code_location

result = postal_code_location("1234567890")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "mapUrl": "https://maps.google.com/?q=34.6892,55.3890",
  "lat": 35.6892,
  "long": 51.389
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `mapUrl` | `str` | لینک نمایش لوکیشن |
| `lat` | `float` | عرض جغرافیایی |
| `long` | `float` | طول جغرافیایی |

### `ChatGPT` — وب سرویس Chat GPT

**کاربرد:** این وب سرویس gpt ورژن 4 است که دسترسی ان برای ایرانیان با محدودیت هایی روبرو شده که از این طریق می توانید از ان استفاده کنید

**فایل:** [chat_gpt.py](services/chat_gpt.py) — **تابع:** `chat_gpt()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `command` | `str` | بله | — | `"GenerateSummary"` |
| `data` | `str` | بله | — | `"متن نمونه برای پردازش"` |
| `temperature` | `float` | خیر | — | `1` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — پردازش متن با مدل زبانی، پردازش زمان‌بر

**نمونه کد:**

```python
from apiir import chat_gpt

result = chat_gpt("GenerateSummary", "متن نمونه برای پردازش")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `str`):

```json
"..."
```

**نکته:**

- پارامتر `temperature` اختیاری است و پیش‌فرض آن `1` است؛ فقط در صورت نیاز مقدار دهید.
- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `chat_gpt(..., timeout=180)`.

### `TextToSpeech` — تبدیل متن به صوت با هوش مصنوعی بومی

**کاربرد:** این وب سرویس تبدیل متن های کوتاه به صوت با هوش مصنوعی کاربرد دارد نکته مهم اینکه این هوش مصنوعی بومی بوده در اینترنت ملی هم کار می کند و ارتباط بین المللی وابسته نیست

**فایل:** [text_to_speech.py](services/text_to_speech.py) — **تابع:** `text_to_speech()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `text` | `str` | بله | متن پیام | `"برای حضور در هر باشگاه یا تیم ملی شرایط را به طور کامل خواهد سنجید و به‌نوعی باید اوضاع برای همکاری فراهم باشد."` |
| `male` | `bool` | بله | صدای گوینده آقا باشد یا خیر؟ | `true` |
| `tts_engine` | `int` | بله | موتور هوشمند=1 موتور با هوش مصنوعی بومی=2 هوش مصنوعی خارجی=3 | `1` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — تولید فایل صوتی با هوش مصنوعی، پردازش زمان‌بر

**نمونه کد:**

```python
from apiir import text_to_speech

result = text_to_speech("برای حضور در هر باشگاه یا تیم ملی شرایط را به طور کامل خواهد سنجید و به‌نوعی باید اوضاع برای همکاری فراهم باشد.", True, 1)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `str`):

```json
"..."
```

**نکته:**

- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `text_to_speech(..., timeout=180)`.

### `Sana` — استعلام سامانه ثنا

**کاربرد:** این وب سرویس با دریافت شماره شناسه ملی، وضعیت داشتن یا نداشتن شماره ثنا را استعلام کرده و نتیجه را به‌صورت فوری و دقیق اعلام می‌کند

**فایل:** [sana.py](services/sana.py) — **تابع:** `sana()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `is_company` | `bool` | بله | حقوقی یا حقیقی | `false` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import sana

result = sana("0010007700", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `bool`):

```json
true
```

### `UnpaidCheque` — استعلام تعداد چک برگشتی

**کاربرد:** در این نسخه علاوه بر تعداد چک ، مبلغ چک های برگشت خورده نیز استعلام می گردد

**فایل:** [unpaid_cheque.py](services/unpaid_cheque.py) — **تابع:** `unpaid_cheque()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import unpaid_cheque

result = unpaid_cheque("0010007700")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "count": 0,
  "sumAmount": 250000000,
  "sumBouncedAmount": 250000000
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `count` | `int` | تعداد چک برگشتی |
| `sumAmount` | `int` | جمع مبلغ چک های برگشتی |
| `sumBouncedAmount` | `int` | جمع مبلغ برگشتی چک ها |

### `UnpaidChequeLite` — استعلام تعداد چک برگشتی Lite

**کاربرد:** این سرویس به بانک ها و کسب وکارها کمک می کند تا ریسک اعتباری مشتریان را بهتر ارزیابی و مدیریت کنند

**فایل:** [unpaid_cheque_lite.py](services/unpaid_cheque_lite.py) — **تابع:** `unpaid_cheque_lite()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import unpaid_cheque_lite

result = unpaid_cheque_lite("0010007700")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "count": 0
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `count` | `int` | تعداد چک برگشتی |

### `UnpaidChequePro` — استعلام تعداد چک برگشتی پرو

**کاربرد:** در نسخه پرو علاوه بر تعداد چک و مبلغ چک برگشتی، لیست چک ها به همراهه اطلاع شعبه برگشت دهنده چک نیز برگردانده می شود

**فایل:** [unpaid_cheque_pro.py](services/unpaid_cheque_pro.py) — **تابع:** `unpaid_cheque_pro()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import unpaid_cheque_pro

result = unpaid_cheque_pro("0010007700")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `nationalCode` | `str` | کد ملی کاربر |
| `legalId` | `str` | شناسه ملی شخص حقوقی |
| `name` | `str` | نام و نام خانوادگی کاربر |
| `count` | `int` | تعداد چک برگشتی |
| `chequeList` | `list[dict]` | لیست چک‌های برگشتی کاربر |

### `ChequeColor` — استعلام رنگ چک صیادی

**کاربرد:** سرویس «استعلام رنگ چک» به شما کمک می‌کند قبل از دریافت چک، از اعتبار مالی صادرکننده مطمئن شوید

**فایل:** [cheque_color.py](services/cheque_color.py) — **تابع:** `cheque_color()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `is_company` | `bool` | بله | حقوقی یا حقیقی | `false` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import cheque_color

result = cheque_color("0010007700", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "chequeColor": "سفید",
  "chequeColorCode": 1
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `chequeColor` | `str` | کد رنگ چک |
| `chequeColorCode` | `int` | سفید=1 زرد=2 نارنجی=3 قهوه‌ای=4 قرمز=5 |

### `ChequeInfo` — استعلام مشخصات چک صیادی

**کاربرد:** با وب‌سرویس «استعلام شناسه چک صیادی»، می‌توانید اطلاعات کامل و دقیق چک‌ها را در عرض چند ثانیه دریافت کنید

**فایل:** [cheque_info.py](services/cheque_info.py) — **تابع:** `cheque_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `cheque_id` | `str` | بله | شناسه چک صیاد | `"111110010007700"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import cheque_info

result = cheque_info("111110010007700")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `iban` | `str` | شماره شبا دارنده چک |
| `issuedDate` | `str` | تاریخ صدور دسته چک |
| `expirationDate` | `str` | تاریخ انقضای دسته چک |
| `serialNumber` | `str` | شماره سریال |
| `seriesNumber` | `str` | شماره سری |
| `chequeType` | `str` | نوع چک (BANS: عادی، CHD: الکترونیک، CHS: موردی، CHT: بانکی) |
| `branchCode` | `str` | کد شعبه |
| `name` | `str` | نام و نام خانوادگی دارنده دسته چک |

### `License` — استعلام اعتبار مجوز شغلی

**کاربرد:** با این وب سرویس می توانید اعتبار مجوز شغلی (پروانه کسب) شخصی یا شرکتی را استعلام بگیرید و از معتبر بودن مجوز صنفی اطمینان حاصل نمایید

**فایل:** [license.py](services/license.py) — **تابع:** `license()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `tracking_code` | `str` | بله | کد پیگیری مجوز | `"BL123456"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import license

result = license("BL123456")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `title` | `str` | عنوان مجوز |
| `trackingCode` | `str` | کد پیگیری مجوز |
| `isuuer` | `str` | صادر کننده مجوز |
| `fullName` | `str` | نام کامل |
| `fatherName` | `str` | نام پدر |
| `nationalCode` | `str` | کد ملی |
| `phone` | `str` | تلفن |
| `issueDate` | `str` | تاریخ صدور |
| `expireDate` | `str` | تاریخ انقضاء< |
| `province` | `str` | استان |
| `city` | `str` | شهر |
| `address` | `str` | آدرس |
| `postalCode` | `str` | کد پستی |

### `MedicalLicense` — استعلام اعتبار پروانه پزشکی

**کاربرد:** با این وب سرویس می توانید اعتبار پروانه پزشکی را استعلام بگیرید

**فایل:** [medical_license.py](services/medical_license.py) — **تابع:** `medical_license()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `medical_code` | `str` | بله | کد پیگیری مجوز | `"BL123456"` |

**مهلت پیش‌فرض:** ۱۲۰ ثانیه — پاسخ شامل فهرست تصاویر QR به‌صورت Base64 است

**نمونه کد:**

```python
from apiir import medical_license

result = medical_license("BL123456")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `firstName` | `str` | نام |
| `lastName` | `str` | نام خانوادگی |
| `medicalCode` | `str` | کد نظام پزشکی |
| `degree` | `str` | مدرک تحصیلی |
| `city` | `str` | شهر |
| `membershipType` | `str` | نوع عضویت |
| `licenses` | `list[dict]` | لیست مجوزها |

**نکته:**

- این سرویس زمان‌بر است؛ در صورت نیاز مهلت را در همان فراخوانی تغییر دهید: `medical_license(..., timeout=180)`.

### `ActiveLoans` — استعلام تسهیلات فعال بانکی

**کاربرد:** وب‌سرویس استعلام تسهیلات فعال روشی آسان برای مشاهده تسهیلات و وام‌های فعال مشتری است

**فایل:** [active_loans.py](services/active_loans.py) — **تابع:** `active_loans()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import active_loans

result = active_loans("0010007700")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `count` | `int` | تعداد تسهیلات فعال کاربر |
| `info` | `dict` | — |

### `PassportStatus` — استعلام وضعیت پاسپورت

**کاربرد:** اگر در زمینه گردشگری فعالیت می کنید و می خواهید اعتبار پاسپورت فرد را چک کنید ، با این سرویس می توانید اعتبار یک پاسپورت را استعلام کنید

**فایل:** [passport_status.py](services/passport_status.py) — **تابع:** `passport_status()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import passport_status

result = passport_status("0010007700", "09120000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `hasRequest` | `bool` | آیا درخواست گذرنامه ثبت شده است؟ |
| `requestStatus` | `str` | وضعیت درخواست گذرنامه |
| `requestDate` | `str` | تاریخ ثبت درخواست |
| `postalTrackingCode` | `str` | کد رهگیری پستی |
| `hasPassport` | `bool` | آیا گذرنامه صادر شده است؟ |
| `passportNumber` | `str` | شماره گذرنامه |
| `issueDate` | `str` | تاریخ صدور گذرنامه |
| `expirationDate` | `str` | تاریخ انقضای گذرنامه |
| `passportStatus` | `str` | وضعیت فعلی گذرنامه |
| `personFound` | `bool` | آیا فرد در سیستم یافت شد؟ |

### `DrivingScore` — استعلام نمره منفی گواهینامه

**کاربرد:** اطلاعات مربوط به نمرات منفی ثبت‌شده روی گواهینامه رانندگی را ارائه می‌دهد

**فایل:** [driving_score.py](services/driving_score.py) — **تابع:** `driving_score()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `mobile` | `str` | بله | شماره موبایل | `"09120000000"` |
| `license_number` | `str` | بله | شماره گواهینامه | `"20983905093"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import driving_score

result = driving_score("0010007700", "09120000000", "20983905093")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "licenseNumber": "9380904743",
  "negativeScore": 2,
  "offenseCount": 5,
  "rule": "-"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `licenseNumber` | `str` | شماره گواهینامه |
| `negativeScore` | `int` | امتیاز منفی گواهینامه |
| `offenseCount` | `int` | تعداد خلافی |
| `rule` | `str` | حکم یا قانون مرتبط با وضعیت گواهینامه |

### `DrivingLisense` — استعلام گواهینامه رانندگی قدیم

**کاربرد:** وب سرویس استعلام گواهینامه رانندگی، این امکان را به شما می دهد که اعتبار گواهینامه فرد را بررسی کنید

**فایل:** [driving_lisense.py](services/driving_lisense.py) — **تابع:** `driving_lisense()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import driving_lisense

result = driving_lisense("0010007700", "09120000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "lisenses": [
    {
      "nationalCode": "0010007700",
      "firstName": "علی",
      "lastName": "رضایی",
      "title": "پايه سوم",
      "requestDate": "1404/01/01",
      "confirmDate": "1404/01/02",
      "printDate": "1404/01/03",
      "postalBarcode": "1234567890235907093971s8003",
      "rahvarStatus": "تحويل به پست",
      "lisenseNumber": "17687675",
      "validYears": "10"
    }
  ]
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `lisenses` | `list[dict]` | گواهینامه ها |

### `DrivingLicense` — استعلام گواهینامه رانندگی جدید

**کاربرد:** وب سرویس استعلام گواهینامه رانندگی، این امکان را به شما می دهد که اعتبار گواهینامه فرد را بررسی کنید

**فایل:** [driving_license.py](services/driving_license.py) — **تابع:** `driving_license()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی یا شناسه ملی | `"0010007700"` |
| `mobile` | `str` | بله | موبایل با فرمت 09120001111 | `"09120000000"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import driving_license

result = driving_license("0010007700", "09120000000")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "licenses": [
    {
      "nationalCode": "0012345678",
      "firstName": "علی",
      "lastName": "رضایی",
      "licenseNumber": "9901234567",
      "licenseStatus": "تحويل به پست",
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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `licenses` | `list[dict]` | گواهینامه ها |

### `MilitaryStatus` — استعلام خدمت سربازی

**کاربرد:** این وب سرویس با دریافت کد ملی، کد وضعیت نظام وظیفه، توضیحات مرتبط با وضعیت خدمت و تاریخ اتمام معافیت موقت (در صورت وجود) را ارائه می دهد

**فایل:** [military_status.py](services/military_status.py) — **تابع:** `military_status()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی شخص جهت استعلام وضعیت نظام وظیفه | `"0012345678"` |
| `birth_date` | `str` | بله | تاریخ تولد شخص به فرمت yyyy/mm/dd | `"1370/05/20"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import military_status

result = military_status("0012345678", "1370/05/20")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "isAllowed": false
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `isAllowed` | `bool` | مجاز بودن شخص از نظر وضعیت نظام وظیفه |

### `ActivePlates` — استعلام پلاک های فعال

**کاربرد:** سرویس «لیست پلاک‌های فعال» امکان دسترسی ساده و امن به تمام پلاک‌های فعال متعلق به یک فرد را فراهم می‌کند

**فایل:** [active_plates.py](services/active_plates.py) — **تابع:** `active_plates()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی صاحب خودرو | `"0057684356"` |
| `mobile` | `str` | بله | شماره موبایل صاحب خودرو | `"09123456789"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import active_plates

result = active_plates("0057684356", "09123456789")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `list[dict]`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `nationalCode` | `str` | کد ملی دارنده پلاک |
| `plateNumber` | `str` | شماره پلاک خودرو |
| `revoked` | `bool` | وضعیت فک پلاک |
| `revokedDate` | `str` | تاریخ و زمان فک پلاک |
| `revokedDescription` | `str` | توضیحات فک پلاک |
| `serialNumber` | `str` | شماره سریال پلاک |

### `PlateHistory` — استعلام تاریخچه پلاک

**کاربرد:** با سرویس «تاریخچه پلاک» می توانید با وارد کردن شماره پلاک و کد ملی مالک، می‌توانید تاریخچه کامل پلاک، مدل خودرو، سال ساخت، و تاریخ نصب و جداسازی آن را در یک نگاه مشاهده کنید

**فایل:** [plate_history.py](services/plate_history.py) — **تابع:** `plate_history()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `plate_number` | `str` | بله | پلاک به فرمت : ایران 11 – 1111 ب 11 | `"ایران 11 – 1111 ب 11"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import plate_history

result = plate_history("0010007700", "ایران 11 – 1111 ب 11")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `plateHistory` | `list[dict]` | تاریخچه پلاک |
| `description` | `str` | شرح / وضعیت پلاک |
| `serialNumber` | `str` | شماره سریال پلاک |

### `VehicleCard` — استعلام کارت و سند خودرو

**کاربرد:** اطلاعات مربوط به کارت خودرو و سند مالکیت را ارائه می‌دهد تا صحت و اعتبار مدارک مالکیت وسیله نقلیه را تایید کند

**فایل:** [vehicle_card.py](services/vehicle_card.py) — **تابع:** `vehicle_card()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `plate_number` | `str` | بله | پلاک به فرمت : ایران 11 – 1111 ب 11 | `"ایران 11 – 1111 ب 11"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import vehicle_card

result = vehicle_card("0010007700", "ایران 11 – 1111 ب 11")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "cardPostalBarcode": "1234567890",
  "cardStatus": {
    "id": 1,
    "description": "فعال"
  },
  "cardIssuanceDate": "2025-01-01T00:00:00",
  "cardPrintDate": "2025-01-02T00:00:00",
  "isSmart": true,
  "cardType": {
    "id": 1,
    "description": "نوع A"
  },
  "documentStatus": 1,
  "documentIssuanceDate": "2025-01-03T00:00:00",
  "documentPrintDate": "2025-01-04T00:00:00",
  "documentType": {
    "id": 1,
    "description": "نوع سند A"
  }
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `cardPostalBarcode` | `str` | بارکد پستی کارت |
| `cardStatus` | `dict` | — |
| `cardIssuanceDate` | `str` | تاریخ صدور کارت |
| `cardPrintDate` | `str` | تاریخ چاپ کارت |
| `isSmart` | `bool` | کارت هوشمند هست یا نه |
| `cardType` | `dict` | نوع کارت |
| `documentStatus` | `int` | وضعیت سند |
| `documentIssuanceDate` | `str` | تاریخ صدور سند |
| `documentPrintDate` | `str` | تاریخ چاپ سند |
| `documentType` | `dict` | نوع سند |

### `VehicleInfo` — استعلام مشخصات و مدل خودرو

**کاربرد:** این سرویس با دریافت کد ملی و شماره پلاک شماره موتور ، شماره شاسی، شماره vin و مدل خودرو را بر می گرداند

**فایل:** [vehicle_info.py](services/vehicle_info.py) — **تابع:** `vehicle_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | کد ملی | `"0010007700"` |
| `plate_number` | `str` | بله | پلاک به فرمت : ایران 11 – 1111 ب 11 | `"ایران 11 – 1111 ب 11"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import vehicle_info

result = vehicle_info("0010007700", "ایران 11 – 1111 ب 11")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "name": "پژو 206",
  "engineNumber": "MHA882UJJAJOAQ",
  "chassisNumber": "N9JINJWJ2NXVAI31",
  "vin": "UK3939028JMJ3P202",
  "model": 1403
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `name` | `str` | نام خودرو |
| `engineNumber` | `str` | شماره موتور |
| `chassisNumber` | `str` | شماره شاسی |
| `vin` | `str` | شماره VIN |
| `model` | `int` | مدل |

### `VehicleViolation` — وب سرویس استعلام خلافی خودرو

**کاربرد:** از طریق این وب سرویس می تواند میزان خلافی های خودرو را استعلام نمود

**فایل:** [vehicle_violation.py](services/vehicle_violation.py) — **تابع:** `vehicle_violation()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `national_code` | `str` | بله | — | `"0010007700"` |
| `mobile` | `str` | بله | — | `"09120001111"` |
| `plate_number` | `str` | بله | پلاک به فرمت : ایران 11 – 1111 ب 11 | `"ایران 11 – 1111 ب 11"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import vehicle_violation

result = vehicle_violation("0010007700", "09120001111", "ایران 11 – 1111 ب 11")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "violations": [
    {
      "id": "A9F3C21B",
      "type": "توقف دوبله در معابر",
      "description": "الصاقی",
      "code": "2085",
      "price": 600000,
      "city": "تهران",
      "location": "تهران، ولیعصر، بهرامی",
      "serial": "999999999_99",
      "dataValue": "",
      "barcode": "BC-784512369",
      "license": "552411188",
      "billId": "12345678",
      "paymentId": "987654321",
      "date": "1402/07/15 - 11:30",
      "dateEn": "2023-10-07T11:30:00",
      "isPayable": true,
      "policemanCode": "POL-2215",
      "hasImage": false
    }
  ],
  "totalAmount": 600000,
  "count": 600000
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `violations` | `list[dict]` | لیست خلافی‌های خودرو |
| `totalAmount` | `int` | مبلغ کل جریمه‌ها |
| `count` | `int` | تعداد |

### `NationalityStatus` — استعلام وضعیت اتباع

**کاربرد:** این وب سرویس اطلاعات کارت اتباع را از مراجع انتظامی استعلام می نماید و اعتبار کارت اتباع را مشخص می نماید

**فایل:** [nationality_status.py](services/nationality_status.py) — **تابع:** `nationality_status()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `code` | `str` | بله | کد | `"121302310622"` |
| `code_type` | `int` | بله | کد شناسایی تبعه=1 فیدا=2 شناسه فراگیر ناجا=3  کد یکتا=4 | `2` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import nationality_status

result = nationality_status("121302310622", 2)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `id` | `int` | شناسه |
| `uniqeCode` | `int` | کد یکتا |
| `fidaCode` | `int` | کد فیدا |
| `birthDate` | `str` | تاریخ تولید میلادی |
| `birthDatePersian` | `str` | تاریخ تولد شمسی |
| `firstName` | `str` | نام |
| `lastName` | `str` | نام خانوادگی |
| `fatherName` | `str` | نام پدر |
| `grandFatherName` | `str` | نام پدر بزرگ |
| `gender` | `int` | جنسیت |
| `provinceID` | `int` | شناسه استان |
| `province` | `str` | نام استان |
| `nationalityID` | `int` | شناسه ملیت |
| `nationalityName` | `str` | نام ملیت |
| `status` | `int` | وضعیت |
| `familyID` | `int` | شناسه خانواده |
| `exit` | `bool` | خروج؟ |
| `identityCode` | `int` | کد شناسایی |
| `relative` | `int` | — |
| `education` | `int` | تحصیلات |
| `isActive` | `bool` | فعال |
| `deleteAt` | `str` | حذف شده؟ |

### `WatterBill` — وب سرویس قبض آب

**کاربرد:** وضعیت پرداخت قبوض آب مشترکین را بررسی و اطلاعات دقیق از بدهی‌ها و پرداخت‌های انجام‌شده ارائه می‌دهد

**فایل:** [watter_bill.py](services/watter_bill.py) — **تابع:** `watter_bill()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه قبض | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import watter_bill

result = watter_bill("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

### `WatterBillInfo` — وب سرویس قبض آب با جزئیات

**کاربرد:** وضعیت پرداخت قبوض آب مشترکین به همراه مشخصات استعلام می نماید

**فایل:** [watter_bill_info.py](services/watter_bill_info.py) — **تابع:** `watter_bill_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه قبض | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import watter_bill_info

result = watter_bill_info("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `info` | `dict` | — |
| `print` | `str` | — |
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

### `GasBill` — وب سرویس قبض گاز

**کاربرد:** وضعیت پرداخت و بدهی‌های قبوض گاز مشترکین را به‌صورت دقیق ارائه می‌کند

**فایل:** [gas_bill.py](services/gas_bill.py) — **تابع:** `gas_bill()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه قبض | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import gas_bill

result = gas_bill("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

### `GasBillInfo` — وب سرویس قبض گاز با جزئیات

**کاربرد:** وضعیت پرداخت و بدهی های قبوض گاز مشترکین به همراه مشخصات اشتراک را استعلام می نماید

**فایل:** [gas_bill_info.py](services/gas_bill_info.py) — **تابع:** `gas_bill_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه اشتراک | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import gas_bill_info

result = gas_bill_info("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `info` | `dict` | — |
| `print` | `str` | — |
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

### `PowerBill` — وب سرویس قبض برق

**کاربرد:** اطلاعات مربوط به وضعیت پرداخت قبوض برق و بدهی‌های مشترک را ارائه می‌دهد

**فایل:** [power_bill.py](services/power_bill.py) — **تابع:** `power_bill()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه قبض | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import power_bill

result = power_bill("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

```json
{
  "amount": 150000,
  "billID": "1100151403410",
  "payID": "987654321",
  "date": "1404/01/01"
}
```

| کلید `data` | نوع | توضیح |
|---|---|---|
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

### `PowerBillInfo` — وب سرویس قبض برق با جزئیات

**کاربرد:** اطلاعات مربوط به وضعیت پرداخت قبوض برق + مشخصات مشترک را استعلام می نماید

**فایل:** [power_bill_info.py](services/power_bill_info.py) — **تابع:** `power_bill_info()`

**پارامترها:**

| نام | نوع | اجباری | توضیح | نمونه‌مقدار |
|---|---|---|---|---|
| `bill_id` | `str` | بله | شناسه قبض | `"1100151403410"` |

**مهلت پیش‌فرض:** ۳۰ ثانیه — استعلام سبک، از تنظیم سراسری

**نمونه کد:**

```python
from apiir import power_bill_info

result = power_bill_info("1100151403410")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print(result["data"])
```

**نمونه‌ی `data`** (نوع: `dict`):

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

| کلید `data` | نوع | توضیح |
|---|---|---|
| `info` | `dict` | — |
| `print` | `str` | — |
| `amount` | `int` | مبلغ |
| `billID` | `str` | شناسه قبض |
| `payID` | `str` | شناسه پرداخت |
| `date` | `str` | تاریخ |

---

## ۷. سناریوهای پرکاربرد

الگوی ثابت هر سناریو: **اعتبارسنجی ورودی** قبل از ارسال (تا اعتبار حساب بابت درخواست نامعتبر مصرف نشود) → **یک فراخوانی** → بررسی `success` → تفسیر `data` مطابق نوع آن در OpenAPI → پیام مناسب به کاربر. پس از `success is False` برنامه پیام را نمایش می‌دهد و **متوقف می‌شود**؛ هیچ فراخوانی خودکار دوم، fallback خودکار به سرویس دیگر یا تلاش مجدد وجود ندارد.

### ۷.۱ الگوی پایه با `data` از نوع `bool` — `Shahkar`

```python
import re

from apiir import shahkar


def verify_owner(national_code: str, mobile: str) -> bool:
    # اعتبارسنجی ورودی قبل از ارسال
    if not re.fullmatch(r"\d{10}", national_code) or not re.fullmatch(r"09\d{9}", mobile):
        print("ورودی نامعتبر است.")
        return False

    result = shahkar(national_code, mobile, False)   # یک فراخوانی

    if not result["success"]:                        # شکست یعنی توقف
        print(f"❌ {result['message']} (code: {result['code']})")
        return False

    if result["data"] is True:                       # تفسیر data (bool)
        print("✅ شماره موبایل متعلق به این کد ملی است.")
        return True

    print("❌ شماره موبایل با کد ملی تطابق ندارد.")
    return False
```

### ۷.۲ الگوی پایه با `data` عددی — `SendSms`

```python
from apiir import send_sms


def notify(mobiles: list, text: str) -> None:
    # اعتبارسنجی ورودی قبل از ارسال
    mobiles = [m for m in mobiles if m.startswith("09") and len(m) == 11]
    if not mobiles or not text.strip():
        print("شماره یا متن معتبر نیست.")
        return

    result = send_sms(text, mobiles)                 # یک فراخوانی

    if not result["success"]:                        # شکست یعنی توقف
        print(f"❌ {result['message']} (code: {result['code']})")
        return

    if result["data"] is not None:                   # تفسیر data (int)
        print(f"✅ ارسال انجام شد. مقدار برگشتی سرویس: {result['data']}")
```

### ۷.۳ الگوی پایه با `data` از نوع آبجکت — `PersonInfo`

```python
import re

from apiir import person_info


def fetch_person(national_code: str, birth_date: str) -> dict:
    # اعتبارسنجی ورودی قبل از ارسال
    if not re.fullmatch(r"\d{10}", national_code) or not re.fullmatch(r"\d{4}/\d{1,2}/\d{1,2}", birth_date):
        print("ورودی نامعتبر است.")
        return {}

    result = person_info(national_code, birth_date)  # یک فراخوانی

    if not result["success"]:                        # شکست یعنی توقف
        print(f"❌ {result['message']} (code: {result['code']})")
        return {}

    person = result["data"] or {}                    # تفسیر data (dict)
    print(f"✅ {person.get('firstName')} {person.get('lastName')} — فرزند {person.get('fatherName')}")
    return person
```

### ۷.۴ الگوی مقدار با انقضا — کد یک‌بارمصرف با `SmsOTP`

کد سمت برنامه با `secrets` تولید می‌شود، با زمان انقضا ذخیره می‌شود (در Django یا Flask: session یا Redis؛ dict درون‌حافظه‌ای زیر فقط برای تست است)، بررسی ورودی کاربر شامل مقایسه + انقضا + حذف پس از مصرف است و ارسال مجدد محدودیت زمانی دارد.

> **هشدار:** کد را در پاسخ HTTP یا لاگ برنامه برنگردانید.

```python
import secrets
import time

from apiir import sms_otp

_store = {}  # فقط برای تست؛ در محیط عملیاتی از session یا Redis استفاده کنید
TTL, RESEND_AFTER = 120, 60


def send_code(mobile: str) -> bool:
    if not (mobile.startswith("09") and len(mobile) == 11):
        return False
    prev = _store.get(mobile)
    if prev and time.time() - prev["sent"] < RESEND_AFTER:
        return False                                  # محدودیت ارسال مجدد
    code = f"{secrets.randbelow(10**6):06d}"
    result = sms_otp(code, mobile)                    # یک فراخوانی
    if not result["success"]:                         # شکست یعنی توقف
        print(f"❌ {result['message']} (code: {result['code']})")
        return False
    _store[mobile] = {"code": code, "sent": time.time()}
    return True


def check_code(mobile: str, user_input: str) -> bool:
    item = _store.pop(mobile, None)                   # حذف پس از مصرف
    return bool(item) and time.time() - item["sent"] <= TTL and secrets.compare_digest(item["code"], user_input)
```

---

## ۸. تست بدون هزینه

سرویس `Echo` روی `https://s.api.ir/api/sandbox/echo` **بدون هزینه و بدون نیاز به اعتبار** است و برای بررسی صحت کلید، باز بودن مسیر شبکه و درستی نصب به کار می‌رود. این مسیر در OpenAPI وجود دارد و تابع [echo.py](services/echo.py) برای آن ساخته شده است.

```python
from apiir import echo

result = echo("علی")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")   # مسیر شبکه یا نصب مشکل دارد
elif result["data"]["tokenStatus"] is True:
    print("✅ اتصال برقرار و کلید معتبر است:", result["data"]["greeting"])
else:
    print("⚠️ اتصال برقرار است اما کلید تنظیم نشده یا نامعتبر است.")
```

سه حالت را از هم جدا کنید: `success = False` یعنی مسیر شبکه یا نصب مشکل دارد؛ `success = True` و `data.tokenStatus = False` یعنی اتصال برقرار است اما کلید تنظیم نشده یا نامعتبر است (بخش ۹)؛ `data.tokenStatus = True` یعنی همه چیز آماده‌ی استفاده است.

---

## ۹. مدیریت خطا

**قاعده‌ی تفسیر خروجی:** فقط `success` را بررسی کنید.

- `success = True` یعنی پاسخ پردازش شده و قابل استفاده است و `data` نتیجه‌ی موردنظر را دارد.
- هر چیزی غیر از آن یعنی ناموفق؛ دلیل در `message` و معادل عددی همان دلیل در `code` است.
- مقدار `code` (از جمله `0`) رسیدن یا نرسیدن درخواست به سرور را تعیین نمی‌کند.
- `code = 401` یعنی مشکل کلید (تنظیم‌نشده، نامعتبر یا خارج از IP مجاز).

OpenAPI رسمی جدولی از کدهای خطا تعریف نکرده است؛ بنابراین این SDK هیچ کد خطای دیگری را تفسیر نمی‌کند و متن `message` سرویس را عیناً برمی‌گرداند.

کد HTTP در این SDK وجود ندارد. همه‌ی پاسخ‌ها، حتی ۴۰۱ یا ۵۰۰، با همان قالب `success / code / message / data` برمی‌گردند.

**خطاهای رایج:**

| نشانه | علت | راه‌حل |
|---|---|---|
| `code = 401` | توکن تنظیم‌نشده یا نامعتبر | `APIIR_TOKEN` را تنظیم کنید یا کلید جدید در `https://p.api.ir` بسازید |
| `message` شامل `ConnectionError` یا `Max retries` | مسیر خروجی سرور به `s.api.ir` بسته است | فایروال یا پراکسی سرور را بررسی کنید |
| `message` شامل `SSLError` یا `CERTIFICATE_VERIFY_FAILED` | گواهی‌های ریشه‌ی سیستم قدیمی است | `pip install --upgrade certifi` — نه خاموش کردن `SSL_VERIFY` |
| `message` شامل `timed out` | مهلت پاسخ تمام شده | `timeout=` بزرگ‌تر در همان فراخوانی |

> **پرهیز از حلقه‌ی بی‌نهایت:** هر فراخوانی هزینه دارد. retry خودکار توصیه نمی‌شود؛ پس از `success = False` پیام را نمایش دهید و متوقف شوید.

---

## ۱۰. نکات امنیتی و عملیاتی

- **فقط سمت سرور.** این SDK فقط در Django، Flask، FastAPI یا سرویس پس‌زمینه اجرا شود و هرگز در برنامه‌ی توزیع‌شده به کاربر نهایی (اپ دسکتاپ با Tkinter/PyQt، اسکریپت توزیع‌شده یا فایل PyInstaller) قرار نگیرد؛ توکن از فایل توزیع‌شده قابل استخراج است.
- **توکن را در گیت نگذارید.** از متغیر محیطی یا فایل `.env` خارج از مخزن استفاده کنید.
- **پس از تحویل پروژه کلید را حذف کنید** و مالک پروژه کلید خودش را در `https://p.api.ir` بسازد.
- **قفل ضد ارسال دوباره** روی فرم‌ها بگذارید تا یک درخواست چند بار ارسال نشود.
- **ورودی کاربر را قبل از ارسال اعتبارسنجی کنید** (بخش ۷) تا اعتبار حساب بابت درخواست نامعتبر مصرف نشود.
- **این SDK همگام (sync) است.** در کد async آن را با `asyncio.to_thread` یا `run_in_executor` صدا بزنید:

```python
import asyncio

from apiir import shahkar

result = await asyncio.to_thread(shahkar, "0010007700", "09120000000", False)
```

---

## ۱۱. پشتیبانی و منابع

| منبع | آدرس |
|---|---|
| پنل کاربری | `https://p.api.ir` |
| نمونه‌کد سایر زبان‌ها | `https://s.api.ir/code` |
| OpenAPI به‌روز | `https://s.api.ir/json` |
| مستندات Postman | `https://documenter.getpostman.com/view/40733477/2sAYJ7gJsi` |
| وضعیت و اپتایم سرویس‌ها | `https://status.api.ir/status/api-ir` |
| ایمیل | `info@api.ir` |
| تلفن | `90002244` |
| وب‌سایت | `https://api.ir` |
