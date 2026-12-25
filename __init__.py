"""
API.IR Python SDK
نقطه‌ی ورود؛ همه‌ی توابع سرویس از همین‌جا وارد می‌شوند
https://api.ir
"""
from . import config
from .services.echo import echo
from .services.shahkar import shahkar
from .services.shahkar_lite import shahkar_lite
from .services.shahkar_pro import shahkar_pro
from .services.person_info import person_info
from .services.person_data import person_data
from .services.card_match import card_match
from .services.card_mobile_match import card_mobile_match
from .services.iban_match import iban_match
from .services.iban_match_pro import iban_match_pro
from .services.call import call
from .services.call_otp import call_otp
from .services.call_otp_alt import call_otp_alt
from .services.sms_otp import sms_otp
from .services.send_sms import send_sms
from .services.video_verify import video_verify
from .services.enamad import enamad
from .services.educational_exemption import educational_exemption
from .services.is_holiday import is_holiday
from .services.vehicle_info_otp import vehicle_info_otp
from .services.vehicle_info import vehicle_info
from .services.wallpaper import wallpaper
from .services.ip_location import ip_location
from .services.check_email import check_email
from .services.ip_is_iran import ip_is_iran
from .services.my_ip import my_ip
from .services.bank_account_info import bank_account_info
from .services.bank_card_info import bank_card_info
from .services.card_info import card_info
from .services.card_to_iban import card_to_iban
from .services.iban_info import iban_info
from .services.company_info import company_info
from .services.company_members import company_members
from .services.company_newspapers import company_newspapers
from .services.company_signatories import company_signatories
from .services.tax_records import tax_records
from .services.geo_to_address import geo_to_address
from .services.postal_code_info import postal_code_info
from .services.postal_code_pro import postal_code_pro
from .services.postal_tracking import postal_tracking
from .services.postal_code_location import postal_code_location
from .services.chat_gpt import chat_gpt
from .services.text_to_speech import text_to_speech
from .services.sana import sana
from .services.unpaid_cheque import unpaid_cheque
from .services.unpaid_cheque_lite import unpaid_cheque_lite
from .services.unpaid_cheque_pro import unpaid_cheque_pro
from .services.cheque_color import cheque_color
from .services.cheque_info import cheque_info
from .services.license import license
from .services.medical_license import medical_license
from .services.active_loans import active_loans
from .services.passport_status import passport_status
from .services.driving_score import driving_score
from .services.driving_license import driving_license
from .services.military_status import military_status
from .services.active_plates_pro import active_plates_pro
from .services.active_plates import active_plates
from .services.plate_history import plate_history
from .services.vehicle_document import vehicle_document
from .services.technical_inspection import technical_inspection
from .services.vehicle_violation_summary import vehicle_violation_summary
from .services.vehicle_violation import vehicle_violation
from .services.nationality_status import nationality_status
from .services.watter_bill import watter_bill
from .services.watter_bill_info import watter_bill_info
from .services.gas_bill import gas_bill
from .services.gas_bill_info import gas_bill_info
from .services.power_bill import power_bill
from .services.power_bill_info import power_bill_info
from .services.mobile_bill import mobile_bill
from .services.tel_bill import tel_bill

__version__ = "1.0.0"

__all__ = [
    "config",
    "echo",
    "shahkar",
    "shahkar_lite",
    "shahkar_pro",
    "person_info",
    "person_data",
    "card_match",
    "card_mobile_match",
    "iban_match",
    "iban_match_pro",
    "call",
    "call_otp",
    "call_otp_alt",
    "sms_otp",
    "send_sms",
    "video_verify",
    "enamad",
    "educational_exemption",
    "is_holiday",
    "vehicle_info_otp",
    "vehicle_info",
    "wallpaper",
    "ip_location",
    "check_email",
    "ip_is_iran",
    "my_ip",
    "bank_account_info",
    "bank_card_info",
    "card_info",
    "card_to_iban",
    "iban_info",
    "company_info",
    "company_members",
    "company_newspapers",
    "company_signatories",
    "tax_records",
    "geo_to_address",
    "postal_code_info",
    "postal_code_pro",
    "postal_tracking",
    "postal_code_location",
    "chat_gpt",
    "text_to_speech",
    "sana",
    "unpaid_cheque",
    "unpaid_cheque_lite",
    "unpaid_cheque_pro",
    "cheque_color",
    "cheque_info",
    "license",
    "medical_license",
    "active_loans",
    "passport_status",
    "driving_score",
    "driving_license",
    "military_status",
    "active_plates_pro",
    "active_plates",
    "plate_history",
    "vehicle_document",
    "technical_inspection",
    "vehicle_violation_summary",
    "vehicle_violation",
    "nationality_status",
    "watter_bill",
    "watter_bill_info",
    "gas_bill",
    "gas_bill_info",
    "power_bill",
    "power_bill_info",
    "mobile_bill",
    "tel_bill",
]
