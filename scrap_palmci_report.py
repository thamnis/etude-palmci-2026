from requests import Session

URL = "https://www.palmci.ci/pdf/rapports/"
report_name_1 = "ra_palmci_"
report_name_2 = "ra_palmci-"

S = Session()

for i in range(2009, 2026):

    filename = report_name + str(i) + ".pdf"
    req_url = URL + filename
    print(f"Fetching {req_url}")
    response = S.get(req_url)

    if response.status_code == 200 and response.headers["Content-Type"] == "application/pdf":
        with open(filename, "wb") as f:
            f.write(response.content)
            print(f"Saved {filename}")
    else:
        print(f"No PDF found at {req_url}")
