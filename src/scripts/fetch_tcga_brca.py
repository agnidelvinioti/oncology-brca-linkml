"""Download TCGA BRCA (PanCancer Atlas) patient clinical data from cBioPortal and save a CSV."""
import csv
import collections
import json
import urllib.request

STUDY = "brca_tcga_pan_can_atlas_2018"
URL = f"https://www.cbioportal.org/api/studies/{STUDY}/clinical-data?clinicalDataType=PATIENT&projection=SUMMARY"
COLS = ["AGE", "SEX", "RACE", "ETHNICITY", "CANCER_TYPE_ACRONYM", "SUBTYPE", "ICD_10",
        "ICD_O_3_SITE", "ICD_O_3_HISTOLOGY", "AJCC_PATHOLOGIC_TUMOR_STAGE", "AJCC_STAGING_EDITION",
        "PATH_T_STAGE", "PATH_N_STAGE", "PATH_M_STAGE", "PRIOR_DX", "HISTORY_NEOADJUVANT_TRTYN",
        "RADIATION_THERAPY", "PERSON_NEOPLASM_CANCER_STATUS", "OS_STATUS", "OS_MONTHS",
        "DFS_STATUS", "DFS_MONTHS"]

with urllib.request.urlopen(URL) as r:
    records = json.load(r)

rows = collections.defaultdict(dict)
for rec in records:
    if rec["clinicalAttributeId"] in COLS:
        rows[rec["patientId"]][rec["clinicalAttributeId"]] = rec["value"]

with open("tcga_brca_clinical.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["PATIENT_ID"] + COLS)
    for pid in sorted(rows):
        w.writerow([pid] + [rows[pid].get(c, "") for c in COLS])

print(f"{len(rows)} patients written to tcga_brca_clinical.csv")
