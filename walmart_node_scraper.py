from bs4 import BeautifulSoup
import requests
import json
import math
import csv
import time
import random
from datetime import datetime
import urllib3
urllib3.disable_warnings()


# user-defined zipcode and category url input here
zipcode_input = '56001'
category_url = 'https://www.walmart.com/shop/savings/food?povid=GlobalNav_rWeb_Savings_Grocery'

timestamp = datetime.now().strftime("%H%M%S")
full_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def text_trim(value):
    return str(value).strip()

def random_delay():
    return random.choice([2, 2.5, 3])

user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:141.0) Gecko/20100101 Firefox/141.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:139.0) Gecko/20100101 Firefox/139.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:138.0) Gecko/20100101 Firefox/138.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:142.0) Gecko/20100101 Firefox/142.0",
]

headers = {
    "Host": "www.walmart.com",
    "User-Agent": random.choice(user_agents),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5"
}

proxies = {
    "http": "http://nrvojayi-US:rlucamgzds11@23.95.150.145:6114/",
    "https": "http://nrvojayi-US:rlucamgzds11@23.95.150.145:6114/"
}

# requests session creation for session persistence
s = requests.session()

zipcode_payload = json.dumps({
    "variables": {
        "postalAddress": {
            "postalCode": str(zipcode_input).strip(),
            "zipLocated": False,
            "stateOrProvinceCode": "",
            "stateOrProvinceName": "",
            "countryCode": "",
            "addressType": "",
            "isPoBox": False
        }
    }
})

zipcode_url = 'https://www.walmart.com/orchestra/home/graphql/UpdatePostalCode/0175f7072637b82757e89f50ed35676e89499341cd199d4032350ee9483cfc0e'

zipcode_headers = {
  "Host": "www.walmart.com",
  "User-Agent": random.choice(user_agents),
  "Accept": "application/json",
  "Accept-Language": "en-US",
  "Referer": "https://www.walmart.com/ip/Bar-S-Classic-Fully-Cooked-Franks-8-Count-12oz-Refrigerated/10290749?classType=REGULAR&athbdg=L1300",
  "x-o-segment": "oaoh",
  "x-o-platform-version": "usweb-1.217.0-9b069dee4fa4ede375410d9207c446337b9accd1-8051537r",
  "x-o-correlation-id": "VAkRe_dc7Ys5Jv9ouvrNHNhl2O9SFsRuYkk1",
  "wm_qos.correlation_id": "VAkRe_dc7Ys5Jv9ouvrNHNhl2O9SFsRuYkk1",
  "WM_MP": "true",
  "Content-Type": "application/json",
  "x-o-ccm": "server",
  "x-o-gql-query": "mutation UpdatePostalCode",
  "X-APOLLO-OPERATION-NAME": "UpdatePostalCode",
  "x-latency-trace": "1",
  "x-enable-server-timing": "1",
  "traceparent": "00-1859cd5ab04b545b48e7624827de4461-a823fe27e1b3c9a3-00",
  "WM_PAGE_URL": "https://www.walmart.com/ip/Bar-S-Classic-Fully-Cooked-Franks-8-Count-12oz-Refrigerated/10290749?classType=REGULAR&athbdg=L1300",
  "baggage": "trafficType=customer,deviceType=desktop,renderScope=CSR,webRequestSource=Browser,pageName=itemPage,isomorphicSessionId=7FrUvsgAHw1FsQy_rXIm-,renderViewId=5f85869a-49fb-4ab8-80b8-b43791da00fd",
  "x-o-platform": "rweb",
  "tenant-id": "elh9ie",
  "x-o-bu": "WALMART-US",
  "x-o-mart": "B2C",
  "Origin": "https://www.walmart.com",
  "Cookie": "AID=wmlspartner=0:reflectorid=0000000000000000000000:lastupd=1754641240587; com.wm.reflector=\"reflectorid:0000000000000000000000@lastupd:1754659314000@firstcreate:1754641209769\"; ACID=2b9063c4-eed3-4081-8aa7-f260fbfed877; _m=9; hasACID=true; userAppVersion=usweb-1.218.0-0c39856cc9b5ae35b1139d43df1299d4ef7fac5e-8071529r; sod=torbit1754641209; abqme=true; vtc=fgRnKpQydbvBlnnh5twfGk; _pxhd=72f66227cf86cda17cc282cb05ca6d602604c55868a7b94c6e20b19ec3890e73:7fa410d3-7430-11f0-bb40-0001ece094b9; xptwg=3750688148:DC87C6B76901F8:21BCDA0:50030652:AF27455F:583DB449:; xptwj=uz:960c205285d51e08f351:9ebzjjDkwCbeSrefmYXHEbsWyZaFjMKJcRai81VKyNOYA14/aA29YZPRU1ZTHKD5ac114kBWWilEVHdrinACYwYEWDHc2lsX+X50toXrOcTJAvEJZB8oTixDIqETzxac0KSnVsfIcUcYFAakBH3W8THrZzixUBPr5a35H7OHuBE=; TS012768cf=01a947f579a595362f3c6f2fc849756822187aed4ef1bf2923b5ed8448a0561feb672dd72f7a22922c092503a36fc7df9fdb721cd9; TS01a90220=01a947f579a595362f3c6f2fc849756822187aed4ef1bf2923b5ed8448a0561feb672dd72f7a22922c092503a36fc7df9fdb721cd9; TS2a5e0c5c027=08bbabff5fab2000cde08daac5ccef9ed7527c720bba0dd29c9027d6854eb194ca4833d164cca586082f0cb2ab1130000e72b2110134be9686a6c4b7bf4b295058a815133e4c9d88d897d96159171fa07b4f3fa725e15d0d649f58b59fa262d3; isoLoc=US_NY_t3; akavpau_p2=1754659880~id=4053345cee9721efd5f83e166552d0ed; pxcts=83579900-7430-11f0-b240-f5330cac708b; _pxvid=7fa410d3-7430-11f0-bb40-0001ece094b9; _astc=63cf4b4453798f86f72367026e5b3a35; adblocked=true; io_id=fa3783e4-55d7-4b6b-8eaa-56392b203bce; if_id=FMEZARSFfACP56erNAO4WlD7kRjGQEgJIbm0a7ta35spPweVmv4btQGBGycoBSN2Ete3hU3BDCPEBZPrK3ak2czxSWA+TBrb5YUA4PL3sM/+LkeUtsJj+2w2EeUSk7ugYiN6kzDZd0hfpqK2259E7vSUTlEP4rcCoRH9rMgH+G1O0HrVhbeRQwb274i5F/XUGl2OUgGkSE6EtZNX0rRbMWtqi3v4H5sRTgM0QsJ2sVgkO/vuKm7VhnzZC4gO1rqXEVzM7G6qX8h+O+yAfgQndNP/50mvF/NqGWD9bmizfLNhI3Xcj+YlZApp0md1VGQaRQDWSf4Be31S8CbYhmGqqWe8O7o=; TS016ef4c8=01ab8da21bf7ad19ba53d6fa3927d0f885420542e98a9020f5935d9e734934eeca70828438c43d8a80bc434247a2f2e3e03dfb91a6; TS01f89308=01ab8da21bf7ad19ba53d6fa3927d0f885420542e98a9020f5935d9e734934eeca70828438c43d8a80bc434247a2f2e3e03dfb91a6; TS8cb5a80e027=0809be0282ab2000b561ecc4edbce3bb874edda6a0c9d778d004d27672aa3263e5cf1623eb467b3c084de19532113000814c7dd79a7757518f3b9b550d8cfa4e7f188f69d9e726a769deed9925e3e253ae2adcbf7057ecdfef3acc395558d310; assortmentStoreId=2586; hasLocData=1; locDataV3=eyJpc0RlZmF1bHRlZCI6ZmFsc2UsImlzRXhwbGljaXQiOmZhbHNlLCJpbnRlbnQiOiJTSElQUElORyIsInBpY2t1cCI6W3sibm9kZUlkIjoiMjU4NiIsImRpc3BsYXlOYW1lIjoiQ2hlZWt0b3dhZ2EgU3VwZXJjZW50ZXIiLCJhZGRyZXNzIjp7InBvc3RhbENvZGUiOiIxNDIyNSIsImFkZHJlc3NMaW5lMSI6IjI1MDAgV0FMREVOIEFWRSIsImNpdHkiOiJDaGVla3Rvd2FnYSIsInN0YXRlIjoiTlkiLCJjb3VudHJ5IjoiVVMifSwiZ2VvUG9pbnQiOnsibGF0aXR1ZGUiOjQyLjkxMDQ2OSwibG9uZ2l0dWRlIjotNzguNzQzMzA5fSwic2NoZWR1bGVkRW5hYmxlZCI6dHJ1ZSwidW5TY2hlZHVsZWRFbmFibGVkIjp0cnVlLCJzdG9yZUhycyI6IjA2OjAwLTIzOjAwIiwiYWxsb3dlZFdJQ0FnZW5jaWVzIjpbIk5ZIl0sInN1cHBvcnRlZEFjY2Vzc1R5cGVzIjpbIlBJQ0tVUF9DVVJCU0lERSIsIlBJQ0tVUF9TUEVDSUFMX0VWRU5UIiwiUElDS1VQX0JBS0VSWSIsIlBJQ0tVUF9JTlNUT1JFIl0sInRpbWVab25lIjoiRVNUIiwic2VsZWN0aW9uVHlwZSI6IkxTX1NFTEVDVEVEIn0seyJub2RlSWQiOiIyMjEwIn0seyJub2RlSWQiOiI1MDI3In0seyJub2RlSWQiOiIyNDA1In0seyJub2RlSWQiOiIyMzU1In0seyJub2RlSWQiOiI0NTk3In0seyJub2RlSWQiOiIxOTA5In0seyJub2RlSWQiOiIyMTA3In0seyJub2RlSWQiOiIyMTY0In1dLCJzaGlwcGluZ0FkZHJlc3MiOnsibGF0aXR1ZGUiOjQyLjg4NDA5MzEsImxvbmdpdHVkZSI6LTc4Ljg3MjQ3MTUsInBvc3RhbENvZGUiOiIxNDIwNSIsImNpdHkiOiJCdWZmYWxvIiwic3RhdGUiOiJOWSIsImNvdW50cnlDb2RlIjoiVVNBIiwibG9jYXRpb25BY2N1cmFjeSI6ImxvdyIsImdpZnRBZGRyZXNzIjpmYWxzZSwidGltZVpvbmUiOiJBbWVyaWNhL05ld19Zb3JrIiwiYWxsb3dlZFdJQ0FnZW5jaWVzIjpbIk5ZIl19LCJhc3NvcnRtZW50Ijp7Im5vZGVJZCI6IjI1ODYiLCJkaXNwbGF5TmFtZSI6IkNoZWVrdG93YWdhIFN1cGVyY2VudGVyIiwiaW50ZW50IjoiUElDS1VQIn0sImluc3RvcmUiOmZhbHNlLCJkZWxpdmVyeSI6eyJub2RlSWQiOiIyMjEwIiwiZGlzcGxheU5hbWUiOiJBbWhlcnN0IFN1cGVyY2VudGVyIiwiYWRkcmVzcyI6eyJwb3N0YWxDb2RlIjoiMTQyMjYiLCJhZGRyZXNzTGluZTEiOiIzMjkwIFNIRVJJREFOIERSIiwiY2l0eSI6IkFtaGVyc3QiLCJzdGF0ZSI6Ik5ZIiwiY291bnRyeSI6IlVTIn0sImdlb1BvaW50Ijp7ImxhdGl0dWRlIjo0Mi45ODIzODUsImxvbmdpdHVkZSI6LTc4LjgxMTgzOX0sInNjaGVkdWxlZEVuYWJsZWQiOmZhbHNlLCJ1blNjaGVkdWxlZEVuYWJsZWQiOmZhbHNlLCJhY2Nlc3NQb2ludHMiOlt7ImFjY2Vzc1R5cGUiOiJERUxJVkVSWV9BRERSRVNTIn1dLCJpc0V4cHJlc3NEZWxpdmVyeU9ubHkiOmZhbHNlLCJhbGxvd2VkV0lDQWdlbmNpZXMiOlsiTlkiXSwic3VwcG9ydGVkQWNjZXNzVHlwZXMiOlsiREVMSVZFUllfQUREUkVTUyJdLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTmV3X1lvcmsiLCJzdG9yZUJyYW5kRm9ybWF0IjoiV2FsbWFydCBTdXBlcmNlbnRlciIsInNlbGVjdGlvblR5cGUiOiJMU19TRUxFQ1RFRCJ9LCJpc2dlb0ludGxVc2VyIjpmYWxzZSwibXBEZWxTdG9yZUNvdW50IjowLCJyZWZyZXNoQXQiOjE3NTQ2NzAzNzA2MDYsInZhbGlkYXRlS2V5IjoicHJvZDp2MjoyYjkwNjNjNC1lZWQzLTQwODEtOGFhNy1mMjYwZmJmZWQ4NzcifQ%3D%3D; locGuestData=eyJpbnRlbnQiOiJTSElQUElORyIsImlzRXhwbGljaXQiOmZhbHNlLCJzdG9yZUludGVudCI6IlBJQ0tVUCIsIm1lcmdlRmxhZyI6ZmFsc2UsImlzRGVmYXVsdGVkIjpmYWxzZSwicGlja3VwIjp7Im5vZGVJZCI6IjI1ODYiLCJ0aW1lc3RhbXAiOjE3NTQ2NDg3NzA2MDMsInNlbGVjdGlvblR5cGUiOiJMU19TRUxFQ1RFRCIsInNlbGVjdGlvblNvdXJjZSI6IklQX1NOSUZGRURfQllfTFMifSwic2hpcHBpbmdBZGRyZXNzIjp7InRpbWVzdGFtcCI6MTc1NDY0ODc3MDYwMywidHlwZSI6InBhcnRpYWwtbG9jYXRpb24iLCJnaWZ0QWRkcmVzcyI6ZmFsc2UsInBvc3RhbENvZGUiOiIxNDIwNSIsImRlbGl2ZXJ5U3RvcmVMaXN0IjpbeyJub2RlSWQiOiIyMjEwIiwidHlwZSI6IkRFTElWRVJZIiwidGltZXN0YW1wIjoxNzU0NjM5OTU0MzE2LCJkZWxpdmVyeVRpZXIiOm51bGwsInNlbGVjdGlvblR5cGUiOiJMU19TRUxFQ1RFRCIsInNlbGVjdGlvblNvdXJjZSI6IklQX1NOSUZGRURfQllfTFMifV0sImNpdHkiOiJCdWZmYWxvIiwic3RhdGUiOiJOWSJ9LCJwb3N0YWxDb2RlIjp7InRpbWVzdGFtcCI6MTc1NDY0ODc3MDYwMywiYmFzZSI6IjE0MjA1In0sIm1wIjpbXSwibXNwIjp7Im5vZGVJZHMiOlsiMjIxMCIsIjUwMjciLCIyNDA1IiwiMjM1NSIsIjQ1OTciLCIxOTA5IiwiMjEwNyIsIjIxNjQiXSwidGltZXN0YW1wIjoxNzU0NjQ4NzcwNTkzfSwibXBEZWxTdG9yZUNvdW50IjowLCJzaG93TG9jYWxFeHBlcmllbmNlIjpmYWxzZSwic2hvd0xNUEVudHJ5UG9pbnQiOmZhbHNlLCJtcFVuaXF1ZVNlbGxlckNvdW50IjowLCJ2YWxpZGF0ZUtleSI6InByb2Q6djI6MmI5MDYzYzQtZWVkMy00MDgxLThhYTctZjI2MGZiZmVkODc3In0%3D; bstc=X8HKxOnhfi-bCqYuHCWJTo; ipSessionTrafficType=Internal; _pxde=4a68da317958fade35b48bded528954e1a3fb5f381ef2b4a9dffd7ab899d1658:eyJ0aW1lc3RhbXAiOjE3NTQ2NTkyNzY4OTJ9; _intlbu=false; _shcc=US; auth=MTAyOTYyMDE4SnO6G6IbM%2FohyLfPHtgYV1x9QLj5ClngrcX53Pb0gUdSIchwda56qqTLsC8AG%2FSnotCwHRMD8okUwMHCOR2HJCW1ndgkpJDpS25dzSjRCDcKjDEgutZecVEIw2W%2FoD%2B4767wuZloTfhm7Wk2KcjygglTqinKgSpV0hco0QKmh1B%2F7YX6ndlIU6g287V%2BEfuNZcyzIwNEPydUkabHCFIR2zRNDkLudANuFdYuA%2FNhxO4UMk70P8glgOEpLOprhDfMWpzMbgzyqWg6MoSOREDGWtt2XpjlZcYa04oRRQGAk9VQRE%2F0jPI414MwlXBzegVs5FVqqH%2BGWSy3sjQXfI1HSn5O4zRR%2BMT6MjwEVcWBYSMMv%2BjbV7zCV0%2BJFS7Dj5lSuKws88MUHlbMwwfLp0JMkEjyrOXbKKhH072NS%2FW0j%2FU%3D; xptc=_m%2B9~assortmentStoreId%2B2586; xpth=x-o-mart%2BB2C~x-o-mverified%2Bfalse; xpa=2Quiy|3VCVY|5cN6c|7ZWez|AN-Dk|E-2zL|EFPmM|I1SWx|JYQtc|Nunxl|PYTZc|Vtlq3|W0STy|X7Id_|XFpj0|_VyNm|_wRhm|a_YM2|baOv6|c_oVZ|fXtQf|hf0Cj|iONkc|j-G4W|jM1ax|kcy7R|oaQ4u|rTu67|suTY7|zlfyk; xpm=1%2B1754659277%2BfgRnKpQydbvBlnnh5twfGk~%2B0; exp-ck=2Quiy15cN6c17ZWez1AN-Dk1E-2zL2EFPmM1I1SWx1JYQtc1Nunxl3PYTZc3Vtlq31W0STy1XFpj01a_YM21c_oVZ1fXtQf1hf0Cj1iONkc1kcy7R2oaQ4u1rTu674zlfyk1; ak_bmsc=51124DE60D5C7905FA19E96EE4BCB2C7~000000000000000000000000000000~YAAQ5RghF/BuhYaYAQAAwczXiRwT/79AoWULzQlBuhL5p0b1uXiM5W3WxO+eJARuIDuHGZl8EHiQ7A53zOW7VLfnTiRKZ+obEi3m0kofew99LAPV4Z1A6DrO9Q46o9X6tcW4UG0KY14aStP41nMIqKoEaf+kgQVcO2uqI90g7gqSlM1VDDs+ZgyhDCEbt47HFpB1k2DZWX0jrDDwPfs/fGaHcS8qaOiT339Y0C3zbdaGiFXAQFBQ9NWE9EiBTC6sAqJjsezrF/qV6hhllxmvs2Y+9/gxKV+3BvsuPVmMpX5z19vxPP6ZtIqk6rZI6viXchlCAzvsKq/ww0FO/gKVLiprlfr/aAX4c2smtSlnODrIDLK6bVdo5kqUmp5cw9is6+Dv1yD30g4Di5o=; bm_sv=56AF0E4580E5521123340CB2D8E6A26C~YAAQ6hghF7XZRoOYAQAANVzYiRzNi+MJYOdxmtswj8F02UCaC/PG3Bc3DbGxYoeijPgPAA3bU6US7vCflDU8uccujSTnvfZoONzizJvifT7Gm5jPDndkMsjUsdaIcyW/SB7LbQVajy0vwkVSR0XX1LnIxqQOVHfv9RKKxOJmaxYJMpIFHSUo76pHPPrl5Bt0rw7C4yMs5fvEFrrA75awC2hgpaJlKQdTT0aDbuNxakZnmoEHBNonAVAb8eOcLZK2bw==~1"
}

max_retries = 3
attempt = 0
zipcode_response = None

while attempt < max_retries:
    attempt += 1
    try:
        zipcode_response = s.post(
            zipcode_url,
            headers=zipcode_headers,
            data=zipcode_payload,
            verify=False,
            proxies=proxies,
            timeout=30
        )
        print(f"Attempt {attempt}: Zipcode Status code {zipcode_response.status_code}")
        if zipcode_response.status_code == 200:
            print("Success!")
            break
        else:
            print("Retrying in 5 seconds...")
            time.sleep(random_delay())
    except requests.exceptions.RequestException as e:
        print(f"Attempt {attempt}: Zipcode Error - {e}")
        time.sleep(random_delay())

if not zipcode_response or zipcode_response.status_code != 200:
    print(f"Failed after {max_retries} attempts. Zipcode requests")
    exit()

# --- Retry logic for initial category page ---
attempt = 0
response = None

while attempt < max_retries:
    attempt += 1
    try:
        response = s.get(category_url, headers=headers, verify=False, proxies=proxies, timeout=30)
        print(f"[Category Attempt {attempt}] Status code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Category page loaded successfully.")
            break
        else:
            print("Retrying in 5 seconds...")
        time.sleep(random_delay())
    except requests.exceptions.RequestException as e:
        print(f"[Category Attempt {attempt}] Error: {e}")
        time.sleep(random_delay())

if not response or response.status_code != 200:
    print("❌ Failed to fetch category page after retries.")
    exit()

# --- Parse category filters ---
soup = BeautifulSoup(response.text, features='html.parser')
nav_filter = soup.select_one('section.pv3[aria-label="Quick refinements"]').select('.items-center')

node_urls = {}
for nav_iter in nav_filter:
    title = nav_iter.text.strip()
    link = nav_iter.select_one('a').get('href')
    if 'shop all' not in title.lower():
        node_urls[title] = link
print(f"Found categories: {node_urls}")

out_list = []

# --- Loop through categories ---
for category, link in node_urls.items():
    headers['Referer'] = category_url
    result_count = 0
    page_no = 0
    total_pages = 1

    while page_no < total_pages:
        node_formed_url = link + '&page=' + str(page_no + 1)
        print(f"\nFetching: {category} {node_formed_url}")

        # Retry logic for product pages
        attempt = 0
        response = None
        while attempt < max_retries:
            attempt += 1
            try:
                response = s.get(node_formed_url, headers=headers, verify=False, proxies=proxies, timeout=30)
                print(f"[Page Attempt {attempt}] Status code: {response.status_code}")
                if response.status_code == 200:
                    break
                else:
                    print("Retrying page in 5 seconds...")
                time.sleep(random_delay())
            except requests.exceptions.RequestException as e:
                print(f"[Page Attempt {attempt}] Error: {e}")
                time.sleep(random_delay())

        if not response or response.status_code != 200:
            print(f"❌ Skipping {node_formed_url} after retries.")
            break

        # Parse products
        soup = BeautifulSoup(response.text, features='html.parser')
        script_fetch = json.loads(soup.select_one('#__NEXT_DATA__').text.strip())['props']['pageProps']['initialData']
        script_data = script_fetch['searchResult']['itemStacks'][0]
        zipcode_site = script_fetch['pageMetadata']['location']['postalCode']

        # Handling pagination
        if page_no == 0:
            result_count = script_data['count']
            total_pages = math.ceil(result_count / 40)

        for pdp_iter in script_data['items']:
            if pdp_iter['__typename'] == 'Product':
                out_list.append({
                    "node": category,
                    "node_url": link,
                    "result_count": result_count,
                    "product_id": text_trim(pdp_iter['usItemId']),
                    "product_name": text_trim(pdp_iter['name']),
                    "product_url": text_trim('https://www.walmart.com' + pdp_iter['canonicalUrl']),
                    "stock_status": text_trim(pdp_iter['availabilityStatusDisplayValue']),
                    "price": text_trim(pdp_iter['price']),
                    "image": text_trim(pdp_iter['image']),
                    "average_rating": text_trim(pdp_iter['averageRating']),
                    "reviews_count": text_trim(pdp_iter['numberOfReviews']),
                    "zipcode_site": text_trim(zipcode_site),
                    "crawl_time": text_trim(full_timestamp),
                })

        page_no += 1

    # Enable this break if you want scrape first one not the all categories
    # break

filename = f"walmart_output_{timestamp}.tsv"

if out_list:
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=out_list[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(out_list)
    print(f"Saved file: {filename}")
else:
    print("No data collected.")
