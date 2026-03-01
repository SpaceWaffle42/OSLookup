from modules.iplookup import IPLookup
from modules.numberlookup import PhoneLookup
import argparse

parser = argparse.ArgumentParser(
    description="IP & phone number lookup tool",
)

lookup_type = parser.add_mutually_exclusive_group(required=True)
lookup_type.add_argument("-p", "--phone", help="Phone number lookup")
lookup_type.add_argument("-i", "--ip", help="IP address lookup")

parser.add_argument(
    "-a", "--access_token",
    help="Add your Access Token"
)
args = parser.parse_args()
if args.phone:
    lookup_phone = PhoneLookup(phone_number=args.phone)
    print(lookup_phone.search())

if args.ip:

    lookup_ip = IPLookup(ip=args.ip,  ACCESS_TOKEN=args.access_token)
    print(lookup_ip.search())