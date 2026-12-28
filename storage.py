from datetime import date

import pandas as pd

from settings import COLUMNS, FILE


def load_old_jobs():
    if FILE.exists():
        return pd.read_excel(FILE)
    return pd.DataFrame(columns=COLUMNS)


def save_new_jobs(jobs):
    jobs["date_found"] = date.today().isoformat()
    jobs = jobs[COLUMNS]

    old = load_old_jobs()
    is_new = ~jobs["job_url"].isin(old["job_url"])
    new_jobs = jobs[is_new]

    everything = pd.concat([old, new_jobs])
    options = {"options": {"strings_to_formulas": False}}
    with pd.ExcelWriter(FILE, engine="xlsxwriter", engine_kwargs=options) as writer:
        everything.to_excel(writer, index=False)
        writer.sheets["Sheet1"].autofit()

    return len(new_jobs)