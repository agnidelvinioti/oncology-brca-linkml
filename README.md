<a href="https://github.com/linkml/linkml-project-copier"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-teal.json" alt="Copier Badge" style="max-width:100%;"/></a>

# oncology-brca-linkml

Oncology clinical data model - TCGA Breast Invasive Carcinoma - Linkml

## Documentation Website

[https://agnidelvinioti.github.io/oncology-brca-linkml](https://agnidelvinioti.github.io/oncology-brca-linkml)

## Repository Structure

* [docs/](docs/) - mkdocs-managed documentation
  * [elements/](docs/elements/) - generated schema documentation
* [examples/](examples/) - Examples of using the schema
* [project/](project/) - project files (these files are auto-generated, do not edit)
* [src/](src/) - source files (edit these)
  * [oncology_brca_linkml](src/oncology_brca_linkml)
    * [schema/](src/oncology_brca_linkml/schema) -- LinkML schema
      (edit this)
    * [datamodel/](src/oncology_brca_linkml/datamodel) -- generated
      Python datamodel
* [tests/](tests/) - Python tests
  * [data/](tests/data) - Example data

## Developer Tools

There are several pre-defined command-recipes available.
They are written for the command runner [just](https://github.com/casey/just/).
To list all pre-defined commands, run `just` or `just --list`.

## Credits

This project uses the template [linkml-project-copier](https://github.com/linkml/linkml-project-copier).

## ER Diagram

```mermaid
erDiagram
Cohort {
    uri data_source  
    datetime retrieved_on  
    string study_id  
}
Outcome {
    CancerStatusEnum cancer_status  
    float dfs_months  
    DfsEnum dfs_status  
    float os_months  
    OsEnum os_status  
}
Patient {
    string id  
    integer age_at_diagnosis  
    EthnicityEnum ethnicity  
    YesNoEnum prior_malignancy  
    RaceEnum race  
    SexEnum sex  
}
PrimaryTumor {
    DiagnosisEnum diagnosis  
    string icd10_code  
    string icdo3_histology  
    string icdo3_site  
    CancerSubTypeEnum pam50_subtype  
}
Staging {
    AJCCStageEnum ajcc_stage  
    AJCCEditionEnum ajcc_version  
    PathologicMStageEnum pathologic_m_stage  
    PathologicNStageEnum pathologic_n_stage  
    PathologicTStageEnum pathologic_t_stage  
}
Treatment {
    YesNoEnum neoadjuvant_therapy  
    YesNoEnum radiation_therapy  
}

Cohort ||--}o Patient : "patients"
Patient ||--|o Outcome : "outcome"
Patient ||--|o PrimaryTumor : "primary_tumor"
PrimaryTumor ||--|o Staging : "tumor_stage"
PrimaryTumor ||--|o Treatment : "treatment"

```
