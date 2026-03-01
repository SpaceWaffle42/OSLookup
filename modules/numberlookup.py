import phonenumbers
from phonenumbers import carrier, geocoder,timezone

class PhoneLookup:
    def __init__(self,phone_number:str = "+40721234567"):
        self.phone_number = phone_number

    def search(self):
        num = phonenumbers.parse(self.phone_number, None)
        return {
                "Phone Number": num,
                "Details":
                    {"is_valid": phonenumbers.is_valid_number(num),
                    "is_possible": phonenumbers.is_possible_number(num),
                    "national_format": phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.NATIONAL),
                    "international_format": phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                    "carrier":carrier.name_for_number(num, "en"),
                    "geo_location": geocoder.description_for_number(num,"en"),
                    "time_zones": timezone.time_zones_for_number(num)
                    }
                }


