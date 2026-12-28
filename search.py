import pandas as pd
from jobspy import scrape_jobs

from settings import KEYWORDS, LOCATIONS, SEARCH_TERM, SITES

def find_jobs():
    results = []

    for place in LOCATIONS:
        print("Searching", place)
        found = scrape_jobs(site_name=SITES, 
                            search_term=SEARCH_TERM,
                            location=place,
                            country_indeed="canada",
                            distance=30,
                            results_wanted=10,
                            fetch_description=True,
        )
        results.append(found)

    return pd.concat(results).drop_duplicates(subset="job_url")

def keep_matching(jobs):
    matches = jobs["description"].str.contains(KEYWORDS, case=False, na=False)

    return jobs[matches]