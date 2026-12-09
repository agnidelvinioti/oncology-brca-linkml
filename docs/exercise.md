# Oncology clinical data model with LinkML (practice)

A small practice project in three parts: design a LinkML schema for real breast cancer clinical data and map it to OMOP and ontologies (Part 1), maintain it like a team codebase with tests, CI and versioning (Part 2), and ingest the data into a Neo4j knowledge graph (Part 3).

## Data

**Source:** TCGA Breast Invasive Carcinoma, PanCancer Atlas (`brca_tcga_pan_can_atlas_2018`), patient-level clinical data from the public [cBioPortal API](https://www.cbioportal.org/study/summary?id=brca_tcga_pan_can_atlas_2018). Open-access, de-identified data.

- `tcga_brca_clinical.csv`: 1,084 patients, 23 columns
- `fetch_tcga_brca.py`: re-downloads the CSV (Python standard library only): `python fetch_tcga_brca.py`

| Column | What it is | Example values |
|---|---|---|
| `PATIENT_ID` | TCGA patient barcode | TCGA-3C-AALI |
| `AGE` | Age at diagnosis (years) | 50 |
| `SEX`, `RACE`, `ETHNICITY` | Demographics | Female; White; Not Hispanic Or Latino |
| `CANCER_TYPE_ACRONYM` | TCGA cancer type | BRCA |
| `SUBTYPE` | PAM50 molecular subtype | BRCA_LumA, BRCA_LumB, BRCA_Basal, BRCA_Her2, BRCA_Normal, empty |
| `ICD_10` | Diagnosis code | C50.9 |
| `ICD_O_3_SITE`, `ICD_O_3_HISTOLOGY` | Tumour topography and morphology | C50.9; 8500/3 (ductal), 8520/3 (lobular) |
| `AJCC_PATHOLOGIC_TUMOR_STAGE` | Overall stage | STAGE IIA, STAGE IIIC, STAGE X |
| `AJCC_STAGING_EDITION` | AJCC edition used | 3RD to 7TH, empty |
| `PATH_T_STAGE`, `PATH_N_STAGE`, `PATH_M_STAGE` | Pathological TNM | T2, T1C, N1A, M0, TX, NX, MX |
| `PRIOR_DX`, `HISTORY_NEOADJUVANT_TRTYN`, `RADIATION_THERAPY` | History and treatment flags | Yes, No, empty |
| `PERSON_NEOPLASM_CANCER_STATUS` | Tumour status at last contact | Tumor Free, With Tumor |
| `OS_STATUS`, `OS_MONTHS` | Overall survival | 0:LIVING, 1:DECEASED; 131.67 |
| `DFS_STATUS`, `DFS_MONTHS` | Disease-free survival | 0:DiseaseFree, 1:Recurred/Progressed |

### Known data issues (part of the exercise)

- `STAGE X`, `TX`, `NX`, `MX` mean *not assessed*, not a stage.
- Staging editions are mixed (3rd to 7th, 140 empty), so the same stage label may not mean exactly the same thing.
- `ICD_10` is almost always `C50.9`; one value has US ICD-10-CM extra digits (`C50.919`).
- Status fields pack a code and a label together (`1:DECEASED`).
- Missing values are empty strings (subtype, radiation therapy, DFS).
- 12 male patients: sex-specific assumptions must not be hard-coded.

## Part 1: Schema design

Timebox: 40 minutes for steps 1 to 3, about 1.5 hours in total.

1. **Classes.** Design classes such as `Patient`, `Diagnosis` (or `PrimaryTumor`), `Staging`, `Treatment` and `Outcome`. Decide what belongs where, for example whether survival sits on the patient or in its own class, and which class is the `tree_root` container.
2. **Enums.** Write enums for overall stage, T/N/M, subtype, vital status and yes/no flags. Give permissible values a `meaning:` where an ontology term exists (NCIt for AJCC stages and TNM, MONDO for breast carcinoma). Consider a dynamic enum for diagnosis (`reachable_from` a MONDO branch).
3. **Missing and not assessed.** Decide how to represent `STAGE X`, empty values and the staging edition (separate slot? enum value? required or not?).
4. **Mappings.** Add `exact_mappings` / `close_mappings` from classes to OMOP CDM tables (`person`, `condition_occurrence`, `measurement` or `observation`, `episode`) and from key slots to OMOP columns.
5. **Rules and validation.** Add at least one rule (for example, if `os_status` is deceased then `os_months` is required) and ranges (age 0 to 120, months >= 0).
6. **Test.** Convert 10 to 20 rows to YAML (by hand or with a short script), run `linkml-lint` and `linkml-validate`, and note what breaks and why.
7. **Reflect.** Write 5 lines in `NOTES.md`: design choices, open questions for a clinician or ontologist, what you would do with an LLM.

## Part 2: Maintaining the codebase

Goal: practise the workflow a team uses to keep a schema and its code healthy over time. About 1.5 hours. Do it after Part 1 has a first working schema on `main`.

### Basics to review first (15 min)

- **Branch per change:** `main` always works; every change goes on a branch (`feat/staging-class`, `fix/stage-x`), then a pull request (PR).
- **Small commits with clear messages:** one idea per commit, e.g. `feat: add Staging class with AJCC edition` or `fix: treat STAGE X as not assessed`.
- **Pull request = review point:** describe what changed and why, link the issue, let CI run, review your own diff before merging.
- **CI (GitHub Actions):** runs lint, tests and doc build on every push and PR. Red CI means do not merge. The copier template already includes workflows.
- **Tests:** example data that must pass, and broken data that must fail. When a bug is found, first add a test that reproduces it.
- **Schema versioning (semantic versioning):** `version:` in the schema. Patch (0.1.1) for a fix, minor (0.2.0) for a new optional field, major (1.0.0) for a breaking change such as a renamed or removed slot or a newly required field.
- **CHANGELOG.md:** one line per change under the next version, so users of the schema know what changed.
- **Deprecate, don't delete:** mark old elements with `deprecated:` and point to the replacement, then remove them in the next major version.
- **Issues:** each change starts as a GitHub issue (what, why, acceptance criteria).

### Exercise (about 1 hour 15 min)

1. **Protect `main`.** In GitHub settings, require a PR and passing checks before merge (Settings > Branches).
2. **Add tests.** Create `tests/test_patient_rules.py` with one valid patient and several invalid ones, using the pattern below. Push on a branch, open a PR, watch CI go green, merge.
3. **Simulate a client change request.** Open an issue: *"Client asks to record ER/PR/HER2 receptor status, and to rename `os_months` to `overall_survival_months`."* Then on a branch:
   - add the receptor status slots with an enum (positive, negative, equivocal, not assessed), optional, so a minor version bump;
   - add `overall_survival_months`, mark `os_months` as `deprecated:` with a pointer to the new slot (keep both for now);
   - update examples and tests; bump `version:` to 0.2.0; add the CHANGELOG entry.
4. **Break it on purpose.** On another branch, make `subtype` required. Watch which examples and tests fail in CI. Decide: is this a major change? Close the PR or fix the data, and write one line in `NOTES.md` on why.
5. **Tag a release.** After merging, `git tag v0.2.0 && git push --tags` and create a GitHub release with the CHANGELOG text.
6. **Review checklist.** Write a 5-line PR checklist in `.github/pull_request_template.md` (schema lints, examples validate, tests added, version bumped, CHANGELOG updated).

### Test pattern (tested with linkml 1.12)

```python
# tests/test_patient_rules.py
import pytest
from linkml.validator import validate

SCHEMA = "src/oncology_brca/schema/oncology_brca.yaml"  # adjust to your path

def errors(instance):
    return [r.message for r in validate(instance, SCHEMA, "Patient").results]

def test_valid_patient():
    assert errors({"id": "TCGA-3C-AALI", "age": 50, "os_status": "LIVING", "os_months": 131.7}) == []

@pytest.mark.parametrize("bad", [
    {"id": "p1", "age": 150},             # out of range
    {"id": "p2", "os_status": "ALIVE"},   # not in the enum
    {"id": "p3", "os_months": -1},        # negative
    {"id": "p4", "os_status": "DECEASED"},  # rule: deceased needs os_months
])
def test_invalid_patient(bad):
    assert errors(bad), f"expected an error for {bad}"
```

The rule in the last case looks like this in the schema:

```yaml
classes:
  Patient:
    rules:
      - preconditions:
          slot_conditions:
            os_status: {equals_string: DECEASED}
        postconditions:
          slot_conditions:
            os_months: {required: true}
```

### CHANGELOG example

```markdown
## [0.2.0] - 2026-12-11
### Added
- Receptor status slots (er_status, pr_status, her2_status) with ReceptorStatus enum.
- overall_survival_months.
### Deprecated
- os_months: use overall_survival_months. Will be removed in 1.0.0.
```

## Part 3: Ingest into a knowledge graph

Goal: turn the validated data into nodes and edges and load them into Neo4j, the way a LinkML model feeds a knowledge graph. About 1.5 to 2 hours.

### Idea (15 min reading)

- **Classes become node types, and slots that point to another class become edges.** Plain values (age, months) stay as node properties.
- **Biolink Model** gives standard node categories (`biolink:Disease`, `biolink:Case`, ...) and predicates (`biolink:related_to`, `biolink:subclass_of`, ...). Browse https://biolink.github.io/biolink-model/.
- **KGX TSV** is the common exchange format: `nodes.tsv` (`id`, `category`, `name`, extra properties) and `edges.tsv` (`subject`, `predicate`, `object`, extra properties). IDs are CURIEs (`MONDO:...`, `NCIT:...`, or your own prefix like `TCGA:TCGA-3C-AALI`).
- Ontology terms are **shared nodes**: every patient with the same diagnosis points to the same disease node. That is what makes the graph useful for queries across patients.

### Exercise

1. **Design the graph (20 min).** On paper, list node types (patient, disease, histology, stage, subtype, treatment) and edges (patient to disease, patient to stage, ...). For each edge, find the closest Biolink predicate; if none fits, use `biolink:related_to` and note it in `NOTES.md`.
2. **Write `scripts/to_kgx.py` (45 min).** Read the CSV (or your validated YAML), write `data/kg/nodes.tsv` and `data/kg/edges.tsv`. Use ontology CURIEs for shared nodes (from your enum `meaning:` values), deduplicate nodes, and skip edges where the value is missing or not assessed.
3. **Add a test (10 min).** In `tests/test_kgx.py`: every edge `subject` and `object` exists in `nodes.tsv`, no duplicate node IDs, no empty predicates. Same branch and PR workflow as Part 2.
4. **Load into Neo4j (20 min).** Run Neo4j locally with Docker, or use a free Neo4j Aura instance:
   ```bash
   docker run --rm -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password123 \
     -v "$PWD/data/kg:/var/lib/neo4j/import" neo4j:5
   ```
   Then in the browser at http://localhost:7474:
   ```cypher
   LOAD CSV WITH HEADERS FROM 'file:///nodes.tsv' AS row FIELDTERMINATOR '\t'
   MERGE (n:Node {id: row.id}) SET n.name = row.name, n.category = row.category;

   LOAD CSV WITH HEADERS FROM 'file:///edges.tsv' AS row FIELDTERMINATOR '\t'
   MATCH (s:Node {id: row.subject}), (o:Node {id: row.object})
   MERGE (s)-[r:RELATED {predicate: row.predicate}]->(o);
   ```
5. **Query it (15 min).** Write 3 Cypher queries, for example: number of patients per stage; patients with lobular histology and Basal subtype; deceased patients by stage. Save them in `queries/`.
6. **Reflect.** In `NOTES.md`: what in the schema made ingestion easy or hard, and what you would change in the schema now that you have built the graph.

Tip: keep `to_kgx.py` driven by the schema where you can (for example, read enum `meaning:` values with `SchemaView`), so a schema change does not need code changes in two places.

## Setup

```bash
uv tool install linkml        # or: pip install linkml
linkml-lint src/schema/oncology.yaml
linkml-validate -s src/schema/oncology.yaml -C Patient data/examples/patients.yaml
gen-json-schema src/schema/oncology.yaml > project/oncology.schema.json
```

Suggested layout:

```
src/schema/oncology.yaml
data/raw/tcga_brca_clinical.csv
data/examples/patients.yaml
data/kg/nodes.tsv, edges.tsv
scripts/to_kgx.py
tests/test_patient_rules.py, test_kgx.py
queries/
CHANGELOG.md
scripts/fetch_tcga_brca.py
NOTES.md
```

Or start from [linkml-project-copier](https://github.com/linkml/linkml-project-copier) to get the layout, tests and GitHub Actions.

## Credit

Data: The Cancer Genome Atlas (TCGA) Research Network, PanCancer Atlas, accessed via cBioPortal (Cerami et al. 2012; Gao et al. 2013; de Bruijn et al. 2023).
