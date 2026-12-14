
import os
import requests

WP_URL = os.environ["WP_URL"].rstrip("/")
WP_USERNAME = os.environ["WP_USERNAME"]
WP_APP_PASSWORD = os.environ["WP_APP_PASSWORD"]

POST_ID = 529

url = f"{WP_URL}/wp-json/wp/v2/posts/{POST_ID}"

auth = (WP_USERNAME, WP_APP_PASSWORD)

seo_data = {
    "rank_math_focus_keyword":
        "IndiGo flight cancellations",

    "rank_math_title":
        "IndiGo Flight Cancellations: Microsoft Outage Impact",

    "rank_math_description":
        "IndiGo flight cancellations following a Microsoft outage disrupted travel across India. Read the latest developments, passenger impact and airline response."
}

response = requests.get(
    url,
    auth=auth,
    params={"context": "edit"},
    timeout=30
)

response.raise_for_status()

if response.json().get("status") != "draft":
    raise SystemExit("Test stopped: Post is not a draft.")

response = requests.post(
    url,
    auth=auth,
    json={"meta": seo_data},
    timeout=30
)

print("HTTP Status:", response.status_code)

response.raise_for_status()

verification = requests.get(
    url,
    auth=auth,
    params={"context": "edit"},
    timeout=30
)

verification.raise_for_status()

saved_meta = verification.json().get("meta", {})

print("Rank Math SEO Verification:")

all_passed = True

for key, expected in seo_data.items():

    actual = saved_meta.get(key)

    if actual == expected:
        print(key, ": PASS")
        print("Saved value:", actual)
    else:
        print(key, ": FAILED")
        all_passed = False

if all_passed:
    print("Rank Math SEO integration successful!")
else:
    raise SystemExit("SEO verification failed.")
