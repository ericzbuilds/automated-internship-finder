from search import find_jobs, keep_matching
from storage import save_new_jobs

jobs = find_jobs()
print("Found", len(jobs), "jobs")

jobs = keep_matching(jobs)
print("Kept", len(jobs), "that match")

added = save_new_jobs(jobs)
print("Added", added, "new jobs")