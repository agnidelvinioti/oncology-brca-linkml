# Changelog
## [Unreleased]
## [0.1.0] - 2026-12-16
### Added
* First release of the oncology schema: Cohort->Patient->Treatment/Outcome/PrimaryTumor->Staging
* Added: the Patient, PrimaryTumor, Staging, Outcome and Treatment classes and their enums (PRs #3 to #7), the survival and staging rules (#8), and provenance metadata (#10).
* Changed: the refined OMOP mappings for Outcome, diagnosis and tumor_stage, and include_self (#6, #9).
* Valid and invalid example data, validated with linkml-validate.