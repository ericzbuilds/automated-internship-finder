import pandas as pd
from jobspy import scrape_jobs

LOCATIONS = ["Markham, Ontario", "Toronto, Ontario", "Vancouver, British Columbia", "Durham, Ontario", "Ottawa, Ontario"]

results = []

for place in LOCATIONS:
    print("Searching", place)
    found = scrape_jobs(site_name=["indeed"], 
                          search_term="computer engineering intern",
                          location=place,
                          country_indeed="canada",
                          distance=30,
                          results_wanted=10,
    )
    results.append(found)

    jobs = pd.concat(results).drop_duplicates(subset="job_url")

# need to filter for ce
    mentions_ce = jobs["description"].str.contains("computer engineering", case=False, na=False)
    jobs = jobs[mentions_ce]

    print("Found", len(jobs), "jobs")

    for number, job in jobs.iterrows():
        print(job["title"])
        print(" Company: ", job["company"])
        print(" Location:", job["location"])
        print(" Indeed Link:", job["job_url"])
    
    if pd.notna(job["job_url_direct"]):
        print(" Direct Link:", job["job_url_direct"])
    print()
    
    
    




# i also have no idea what is going on im looking at how to use the library and claude to help

