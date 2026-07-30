import requests
import pandas as pd
import os
import time


url = "https://clinicaltrials.gov/api/v2/studies"

all_trials = []

page_token = None

total_pages = 10   # 10 pages × 100 trials ≈ 1000 trials


print("Starting oncology trial data extraction...")


for page in range(total_pages):

    params = {
        "query.term": "oncology",
        "pageSize": 100,
        "format": "json"
    }

    # Add token for next page
    if page_token:
        params["pageToken"] = page_token


    response = requests.get(url, params=params)

    response.raise_for_status()

    data = response.json()


    studies = data.get("studies", [])

    print(f"Page {page+1}: {len(studies)} studies collected")


    for study in studies:

        protocol = study.get("protocolSection", {})


        identification = protocol.get(
            "identificationModule", {}
        )

        sponsor = protocol.get(
            "sponsorCollaboratorsModule", {}
        )

        status = protocol.get(
            "statusModule", {}
        )

        design = protocol.get(
            "designModule", {}
        )

        conditions = protocol.get(
            "conditionsModule", {}
        )

        locations = protocol.get(
            "contactsLocationsModule", {}
        )


        countries = []

        for loc in locations.get("locations", []):

            country = loc.get("country")

            if country:
                countries.append(country)


        all_trials.append({

            "NCT ID":
            identification.get("nctId", ""),

            "Title":
            identification.get("briefTitle", ""),

            "Study First Posted Date":
            identification.get(
                "studyFirstPostDateStruct",
                {}
            ).get("date", ""),

            "Sponsor":
            sponsor.get(
                "leadSponsor",
                {}
            ).get("name", ""),

            "Phase":
            ", ".join(
                design.get("phases", [])
            ),

            "Status":
            status.get(
                "overallStatus",
                ""
            ),

            "Start Date":
            status.get(
                "startDateStruct",
                {}
            ).get("date", ""),

            "Condition":
            ", ".join(
                conditions.get(
                    "conditions",
                    []
                )
            ),

            "Country":
            ", ".join(
                sorted(
                    set(countries)
                )
            )

        })


    # Next page token

    page_token = data.get(
        "nextPageToken"
    )


    if not page_token:
        break


    time.sleep(1)



# Convert to dataframe

df = pd.DataFrame(all_trials)


# Create data folder

os.makedirs(
    "../data",
    exist_ok=True
)


# Save raw data

df.to_csv(
    "../data/raw_trials.csv",
    index=False
)


print("\nExtraction Completed!")
print("Total Trials:", len(df))

print("\nColumns:")
print(df.columns)

print("\nFirst 5 Records:")
print(df.head())