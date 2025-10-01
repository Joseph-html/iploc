import requests
from colorama import Fore, init
from pyfiglet import figlet_format

init(autoreset=True)

def get_ip_info(ip):
    url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,zip,lat,lon,timezone,isp,org,asname,query,continent"
    try:
        response = requests.get(url, timeout=5)
        return response.json()
    except requests.RequestException:
        return {"status": "fail", "message": "Connection error."}

def print_info(data):
    if data["status"] != "success":
        print(Fore.RED + f"\n[!] Error: {data.get('message', 'Unknown error')}")
        return

    print(Fore.LIGHTGREEN_EX + f"\n[IP INFORMATION]")
    print(Fore.LIGHTCYAN_EX + f"  IP Address  : {data['query']}")
    print(Fore.LIGHTCYAN_EX + f"  Continent   : {data['continent']}")
    print(Fore.LIGHTCYAN_EX + f"  Country     : {data['country']}")
    print(Fore.LIGHTCYAN_EX + f"  Region      : {data['regionName']}")
    print(Fore.LIGHTCYAN_EX + f"  City        : {data['city']}")
    print(Fore.LIGHTCYAN_EX + f"  ZIP Code    : {data['zip']}")
    print(Fore.LIGHTCYAN_EX + f"  ISP         : {data['isp']}")
    print(Fore.LIGHTCYAN_EX + f"  Organization: {data['org']}")
    print(Fore.LIGHTCYAN_EX + f"  ASN         : {data['asname']}")
    print(Fore.LIGHTCYAN_EX + f"  Latitude    : {data['lat']}")
    print(Fore.LIGHTCYAN_EX + f"  Longitude   : {data['lon']}")

    map_link = f"https://www.google.com/maps/place/{data['lat']},{data['lon']}"
    print(Fore.LIGHTGREEN_EX + f"\n[ MAP LINK ]\n{map_link}")

# Main
print(Fore.CYAN + figlet_format("IP Locator", font="slant"))

ip = input(Fore.CYAN + "\n[?] Enter IP Address: ")
data = get_ip_info(ip)
print_info(data)