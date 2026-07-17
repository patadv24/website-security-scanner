import json
import requests

# ==============================
# Constants
# ==============================

DATABASE_FILE = "server_database.json"
SECURITY_HEADERS_FILE = "security_headers.json"


# ==============================
# Functions
# ==============================

def get_target():
    target = input("Enter Website: ")
    return target


def normalize_url(target):
    if not target.startswith(("https://", "http://")):
        target = "https://" + target
    return target


def fetch_website(normalized_url):

    try:
        response = requests.get(
            normalized_url,
            timeout=5,
            allow_redirects=True,
            headers={
                "User-Agent": "WebsiteScanner/1.0"
            }
        )

        return response

    except requests.exceptions.RequestException:
        return None


def load_server_database():
    with open(DATABASE_FILE, "r") as file:
        database = json.load(file)

    return database


def load_security_headers():
    with open(SECURITY_HEADERS_FILE, "r") as file:
        headers = json.load(file)

    return headers


def analyze_server(server_header, database):

    server_header = server_header.lower()

    for server in database:

        if server in server_header:
            return database[server]

    return {
        "name": "Unknown Server",
        "developer": "Unknown",
        "category": "Unknown",
        "analysis": "No information available in the local database.",
        "disclosure": "Unknown"
    }


def analyze_security_headers(response, security_headers):

    header_report = {}

    for header in security_headers:

        header_report[header] = header in response.headers

    return header_report

    


def display_report(
        normalized_url,
        response,
        response_time,
        https_enabled,
        
        server_header,
        server_info,
        security_headers,
        header_report):

    print("\n==========================================")
    print("         WEBSITE SECURITY REPORT")
    print("==========================================")

    

    print(f"\nTarget          : {normalized_url}")
    print(f"Final URL       : {response.url}")

    if https_enabled:
        print("HTTPS           : Enabled ✅")
    else:
        print("HTTPS           : Disabled ❌")

    print(f"Status Code     : {response.status_code}")
    print(f"Response Time   : {response_time} sec")

    print("\n----------- SERVER INFORMATION -----------")

    if server_header:
        print(f"Server Header   : {server_header}")
    else:
        print("Server Header   : Hidden / Not Disclosed")

    print(f"Server Name     : {server_info['name']}")
    print(f"Developer       : {server_info['developer']}")
    print(f"Category        : {server_info['category']}")
    print(f"Analysis        : {server_info['analysis']}")
    print(f"Disclosure      : {server_info['disclosure']}")

    headers_present = sum(header_report.values())
    headers_missing = len(header_report) - headers_present

    print(f"\nHeaders Present      : {headers_present}")
    print(f"Headers Not Observed by Scanner: {headers_missing}")

    print("\n----------- SECURITY HEADER ANALYSIS -----------")

    for header in security_headers:

        short_name = security_headers[header]["short_name"]

        risk = security_headers[header]["risk"]

        if header_report[header]:
            print(f"{short_name:<22} : Present ✅")
        else:
            print(f"{short_name:<22} : Not Observed ⚠")

        print(f"Purpose            : {security_headers[header]['purpose']}")
        print(f"Risk if Missing    : {risk}")

        print("------------------------------------------")

    print(""" ==========================================

SCANNER NOTES

• Missing headers do not automatically
  indicate an insecure website.

• Large organizations often use
  reverse proxies, CDNs and
  custom server architectures.

• This scanner only reports publicly
  observable HTTP response headers.

==========================================""")

    print("\n==========================================")


# ==============================
# Main
# ==============================

def main():

    target = get_target()

    normalized_url = normalize_url(target)

    response = fetch_website(normalized_url)

    if response is None:
        print("\n[-] Could not connect to the website.")
        return

    database = load_server_database()

    security_headers = load_security_headers()

    response_time = round(response.elapsed.total_seconds(), 3)

    https_enabled = response.url.startswith("https://")

    server_header = response.headers.get("Server", "")

    server_info = analyze_server(server_header, database)

    header_report = analyze_security_headers(
        response,
        security_headers
    )

    
    display_report(
        normalized_url,
        response,
        response_time,
        https_enabled,
        
        server_header,
        server_info,
        security_headers,
        header_report
    )



if __name__ == "__main__":
    main()