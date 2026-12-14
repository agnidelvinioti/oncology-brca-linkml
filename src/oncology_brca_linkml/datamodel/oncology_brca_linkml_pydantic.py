from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "0.1.0"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'created_by': 'https://orcid.org/0000-0002-2402-9444',
     'created_on': '2026-12-09T00:00:00+00:00',
     'default_prefix': 'oncology_brca',
     'default_range': 'string',
     'id': 'https://w3id.org/agnidelvinioti/oncology-brca',
     'imports': ['linkml:types'],
     'license': 'MIT',
     'name': 'oncology_brca',
     'prefixes': {'MONDO': {'prefix_prefix': 'MONDO',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/MONDO_'},
                  'NCIT': {'prefix_prefix': 'NCIT',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/NCIT_'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'obo': {'prefix_prefix': 'obo',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/'},
                  'omop': {'prefix_prefix': 'omop',
                           'prefix_reference': 'https://ohdsi.github.io/CommonDataModel/cdm55.html#'},
                  'oncology_brca': {'prefix_prefix': 'oncology_brca',
                                    'prefix_reference': 'https://w3id.org/agnidelvinioti/oncology-brca/'},
                  'rdfs': {'prefix_prefix': 'rdfs',
                           'prefix_reference': 'http://www.w3.org/2000/01/rdf-schema#'}},
     'see_also': ['https://portal.gdc.cancer.gov/projects/TCGA-BRCA',
                  'https://gdc.cancer.gov/about-data/publications/pancanatlas'],
     'source': 'https://www.cbioportal.org/study/summary?id=brca_tcga_pan_can_atlas_2018',
     'source_file': 'src/oncology_brca_linkml/schema/oncology_brca_linkml.yaml',
     'title': 'Oncology BRCA clinical model'} )

class SexEnum(str, Enum):
    """
    Sex of the patient.
    """
    male = "male"
    """
    Male
    """
    female = "female"
    """
    Female
    """


class RaceEnum(str, Enum):
    """
    Race of the patient.
    """
    white = "white"
    """
    White
    """
    black_or_african_american = "black_or_african_american"
    """
    Black or African American
    """
    asian = "asian"
    """
    Asian
    """
    american_indian_or_alaska_native = "american_indian_or_alaska_native"
    """
    American Indian or Alaska Native
    """


class EthnicityEnum(str, Enum):
    """
    Ethnicity of the patient.
    """
    hispanic_or_latino = "hispanic_or_latino"
    """
    Hispanic or Latino
    """
    not_hispanic_or_latino = "not_hispanic_or_latino"
    """
    Not Hispanic or Latino
    """


class CancerSubTypeEnum(str, Enum):
    """
    PAM50 intrinsic subtypes.
    """
    luminal_a = "luminal_a"
    """
    Luminal A
    """
    luminal_b = "luminal_b"
    """
    Luminal B
    """
    her2_enriched = "her2_enriched"
    """
    HER2-enriched (by gene expression). Not the same as clinical HER2-positive (IHC/ISH), so only a close match.
    """
    basal_like = "basal_like"
    """
    Basal-like
    """
    normal_like = "normal_like"
    """
    Normal breast-like
    """


class AJCCEditionEnum(str, Enum):
    """
    AJCC Cancer Staging Manual edition.
    """
    ajcc_3rd = "ajcc_3rd"
    """
    AJCC 3rd edition
    """
    ajcc_4th = "ajcc_4th"
    """
    AJCC 4th edition
    """
    ajcc_5th = "ajcc_5th"
    """
    AJCC 5th edition
    """
    ajcc_6th = "ajcc_6th"
    """
    AJCC 6th edition
    """
    ajcc_7th = "ajcc_7th"
    """
    AJCC 7th edition
    """


class AJCCStageEnum(str, Enum):
    """
    AJCC overall stage groups. meaning = generic NCIt stage term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist.
    """
    stage_i = "stage_i"
    """
    Stage I
    """
    stage_ia = "stage_ia"
    """
    Stage IA
    """
    stage_ib = "stage_ib"
    """
    Stage IB
    """
    stage_ii = "stage_ii"
    """
    Stage II
    """
    stage_iia = "stage_iia"
    """
    Stage IIA
    """
    stage_iib = "stage_iib"
    """
    Stage IIB
    """
    stage_iii = "stage_iii"
    """
    Stage III
    """
    stage_iiia = "stage_iiia"
    """
    Stage IIIA
    """
    stage_iiib = "stage_iiib"
    """
    Stage IIIB
    """
    stage_iiic = "stage_iiic"
    """
    Stage IIIC
    """
    stage_iv = "stage_iv"
    """
    Stage IV
    """
    stage_x = "stage_x"
    """
    Stage cannot be assessed (source "STAGE X"). Not a stage group.
    """


class PathologicTStageEnum(str, Enum):
    """
    Pathologic primary tumour (pT) category, as recorded in TCGA PATH_T_STAGE. meaning = generic NCIt pT term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist. Mixed AJCC editions in the source.
    """
    tx = "tx"
    """
    TX (not assessed)
    """
    t1 = "t1"
    """
    T1
    """
    t1a = "t1a"
    """
    T1A
    """
    t1b = "t1b"
    """
    T1B
    """
    t1c = "t1c"
    """
    T1C
    """
    t2 = "t2"
    """
    T2
    """
    t2a = "t2a"
    """
    T2A (no breast-specific AJCC category)
    """
    t2b = "t2b"
    """
    T2B (no breast-specific AJCC category)
    """
    t3 = "t3"
    """
    T3
    """
    t3a = "t3a"
    """
    T3A (no breast-specific AJCC category)
    """
    t4 = "t4"
    """
    T4
    """
    t4b = "t4b"
    """
    T4B
    """
    t4d = "t4d"
    """
    T4D
    """


class PathologicNStageEnum(str, Enum):
    """
    Pathologic regional lymph node (pN) category, as recorded in TCGA PATH_N_STAGE. meaning = generic NCIt pN term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist.
    """
    nx = "nx"
    """
    NX (not assessed)
    """
    n0 = "n0"
    """
    N0
    """
    n0_i_minus = "n0_i_minus"
    """
    N0 (I-)
    """
    n0_i_plus = "n0_i_plus"
    """
    N0 (I+)
    """
    n0_mol_plus = "n0_mol_plus"
    """
    N0 (MOL+)
    """
    n1 = "n1"
    """
    N1
    """
    n1mi = "n1mi"
    """
    N1MI
    """
    n1a = "n1a"
    """
    N1A
    """
    n1b = "n1b"
    """
    N1B
    """
    n1c = "n1c"
    """
    N1C
    """
    n2 = "n2"
    """
    N2
    """
    n2a = "n2a"
    """
    N2A
    """
    n3 = "n3"
    """
    N3
    """
    n3a = "n3a"
    """
    N3A
    """
    n3b = "n3b"
    """
    N3B
    """
    n3c = "n3c"
    """
    N3C
    """


class PathologicMStageEnum(str, Enum):
    """
    Distant metastasis (M) category, as recorded in TCGA PATH_M_STAGE. meaning = generic NCIt M term; related_mappings = breast-specific NCIt terms where they exist.
    """
    mx = "mx"
    """
    MX (not assessed; removed in AJCC 7th edition)
    """
    m0 = "m0"
    """
    M0
    """
    cm0_i_plus = "cm0_i_plus"
    """
    CM0 (I+)
    """
    m1 = "m1"
    """
    M1
    """


class OsEnum(str, Enum):
    """
    Overall survival status of the patient.
    """
    alive = "alive"
    """
    Alive
    """
    deceased = "deceased"
    """
    Deceased
    """


class DfsEnum(str, Enum):
    """
    Disease-free survival status of the patient.
    """
    disease_free = "disease_free"
    """
    Disease-free
    """
    recurrence_or_progression = "recurrence_or_progression"
    """
    Recurrence or progression
    """


class DiagnosisEnum(str):
    """
    The primary diagnosis of the patient.
    """
    pass


class YesNoEnum(str, Enum):
    """
    A binary value Yes/No.
    """
    yes = "yes"
    """
    Yes
    """
    no = "no"
    """
    No
    """


class CancerStatusEnum(str, Enum):
    """
    The cancer status of the patient.
    """
    tumor_free = "tumor_free"
    """
    Tumor free
    """
    with_tumor = "with_tumor"
    """
    With tumor
    """



class Cohort(ConfiguredBaseModel):
    """
    A collection of patients in a study.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca',
         'tree_root': True})

    data_source: Optional[str] = Field(default=None, description="""The exact request the data downloaded from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })
    study_id: Optional[str] = Field(default=None, description="""cBioPortal study identifier.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })
    retrieved_on: Optional[datetime ] = Field(default=None, description="""When the data was downloaded.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })
    patients: Optional[list[Patient]] = Field(default=None, description="""The patients in the cohort.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })


class Patient(ConfiguredBaseModel):
    """
    A person with breast cancer in the TCGA BRCA cohort.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['omop:person'],
         'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca'})

    id: str = Field(default=..., description="""TCGA patient barcode, e.g. TCGA-3C-AALI.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'exact_mappings': ['omop:person_source_value'],
         'examples': [{'value': 'TCGA-3C-AALI'}]} })
    age_at_diagnosis: Optional[int] = Field(default=None, description="""Age of the patient at diagnosis.""", ge=0, le=120, json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'], 'examples': [{'value': '50'}]} })
    sex: Optional[SexEnum] = Field(default=None, description="""Sex of the patient.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['omop:gender_concept_id'],
         'domain_of': ['Patient'],
         'examples': [{'value': 'female'}],
         'slot_uri': 'NCIT:C28421'} })
    ethnicity: Optional[EthnicityEnum] = Field(default=None, description="""Ethnicity of the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'exact_mappings': ['omop:ethnicity_concept_id'],
         'examples': [{'value': 'not_hispanic_or_latino'}],
         'slot_uri': 'NCIT:C93563'} })
    race: Optional[RaceEnum] = Field(default=None, description="""Race of the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'exact_mappings': ['omop:race_concept_id'],
         'examples': [{'value': 'black_or_african_american'}],
         'slot_uri': 'NCIT:C17049'} })
    primary_tumor: Optional[PrimaryTumor] = Field(default=None, description="""The primary tumor diagnosis information for the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient']} })
    outcome: Optional[Outcome] = Field(default=None, description="""The outcome information for the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient']} })
    prior_malignancy: Optional[YesNoEnum] = Field(default=None, description="""Whether the patient had a prior malignancy or not.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'examples': [{'value': 'no'}],
         'related_mappings': ['omop:observation'],
         'slot_uri': 'NCIT:C18849'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class PrimaryTumor(ConfiguredBaseModel):
    """
    A diagnosis of breast cancer for a patient in the TCGA BRCA cohort.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['omop:condition_occurrence'],
         'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca'})

    icd10_code: Optional[str] = Field(default=None, description="""The ICD-10 code for the diagnosis.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['omop:condition_source_value'],
         'domain_of': ['PrimaryTumor'],
         'examples': [{'value': 'C50.9'}]} })
    icdo3_site: Optional[str] = Field(default=None, description="""The ICD-O-3 site.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor'], 'examples': [{'value': 'C50.9'}]} })
    icdo3_histology: Optional[str] = Field(default=None, description="""The ICD-O-3 histology code for the diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor'], 'examples': [{'value': '8500/3'}]} })
    pam50_subtype: Optional[CancerSubTypeEnum] = Field(default=None, description="""The PAM50 molecular subtype of the tumor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor'],
         'examples': [{'value': 'her2_enriched'}],
         'related_mappings': ['omop:measurement']} })
    tumor_stage: Optional[Staging] = Field(default=None, description="""The tumor stage at diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor'], 'related_mappings': ['omop:measurement']} })
    diagnosis: Optional[DiagnosisEnum] = Field(default=None, description="""The primary diagnosis of the patient.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['omop:condition_concept_id'],
         'domain_of': ['PrimaryTumor'],
         'examples': [{'value': 'MONDO:0004953'}]} })
    treatment: Optional[Treatment] = Field(default=None, description="""The treatment information for the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor']} })

    @field_validator('icd10_code')
    def pattern_icd10_code(cls, v):
        pattern=re.compile(r"^[A-Z][0-9]{2}(\.[0-9])?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid icd10_code format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid icd10_code format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('icdo3_site')
    def pattern_icdo3_site(cls, v):
        pattern=re.compile(r"^[A-Z][0-9]{2}(\.[0-9])?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid icdo3_site format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid icdo3_site format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('icdo3_histology')
    def pattern_icdo3_histology(cls, v):
        pattern=re.compile(r"^[0-9]{4}/[0-9]$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid icdo3_histology format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid icdo3_histology format: {v}"
            raise ValueError(err_msg)
        return v


class Staging(ConfiguredBaseModel):
    """
    The staging information for a breast cancer diagnosis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca',
         'related_mappings': ['omop:measurement'],
         'rules': [{'postconditions': {'slot_conditions': {'ajcc_stage': {'equals_string': 'stage_iv',
                                                                          'name': 'ajcc_stage'}}},
                    'preconditions': {'slot_conditions': {'pathologic_m_stage': {'equals_string': 'm1',
                                                                                 'name': 'pathologic_m_stage'}}}},
                   {'postconditions': {'slot_conditions': {'pathologic_m_stage': {'equals_string': 'm1',
                                                                                  'name': 'pathologic_m_stage'}}},
                    'preconditions': {'slot_conditions': {'ajcc_stage': {'equals_string': 'stage_iv',
                                                                         'name': 'ajcc_stage'}}}}]})

    ajcc_stage: Optional[AJCCStageEnum] = Field(default=None, description="""The AJCC stage of the tumor at diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Staging'],
         'examples': [{'value': 'stage_iib'}],
         'related_mappings': ['omop:measurement.measurement_concept_id']} })
    ajcc_version: Optional[AJCCEditionEnum] = Field(default=None, description="""The version of the AJCC staging system used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Staging'], 'examples': [{'value': 'ajcc_6th'}]} })
    pathologic_t_stage: Optional[PathologicTStageEnum] = Field(default=None, description="""The pathologic T stage of the tumor at diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Staging'],
         'examples': [{'value': 't2'}],
         'related_mappings': ['omop:measurement.measurement_concept_id']} })
    pathologic_n_stage: Optional[PathologicNStageEnum] = Field(default=None, description="""The pathologic N stage of the tumor at diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Staging'],
         'examples': [{'value': 'n1a'}],
         'related_mappings': ['omop:measurement.measurement_concept_id']} })
    pathologic_m_stage: Optional[PathologicMStageEnum] = Field(default=None, description="""The pathologic M stage of the tumor at diagnosis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Staging'],
         'examples': [{'value': 'm0'}],
         'related_mappings': ['omop:measurement.measurement_concept_id']} })


class Outcome(ConfiguredBaseModel):
    """
    The outcome information for a breast cancer diagnosis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca',
         'related_mappings': ['omop:death'],
         'rules': [{'postconditions': {'slot_conditions': {'os_months': {'name': 'os_months',
                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'os_status': {'equals_string': 'deceased',
                                                                        'name': 'os_status'}}}},
                   {'postconditions': {'slot_conditions': {'dfs_months': {'name': 'dfs_months',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'dfs_status': {'equals_string_in': ['recurrence_or_progression',
                                                                                              'disease_free'],
                                                                         'name': 'dfs_status'}}}}]})

    os_status: Optional[OsEnum] = Field(default=None, description="""The patient is still alive or deceased.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Outcome'],
         'examples': [{'value': 'alive'}],
         'related_mappings': ['omop:death'],
         'slot_uri': 'NCIT:C25717'} })
    os_months: Optional[float] = Field(default=None, description="""The overall survival time for the patient in months.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Outcome'],
         'examples': [{'value': '131.67'}],
         'slot_uri': 'NCIT:C125201'} })
    dfs_status: Optional[DfsEnum] = Field(default=None, description="""The patient is still disease-free or has had a recurrence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Outcome'],
         'examples': [{'value': 'disease_free'}],
         'related_mappings': ['omop:condition_occurrence', 'omop:episode']} })
    dfs_months: Optional[float] = Field(default=None, description="""The disease-free survival time for the patient in months.""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Outcome'],
         'examples': [{'value': '131.67'}],
         'slot_uri': 'NCIT:C17751'} })
    cancer_status: Optional[CancerStatusEnum] = Field(default=None, description="""The patient is tumor free or with tumor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Outcome'],
         'examples': [{'value': 'tumor_free'}],
         'related_mappings': ['omop:observation']} })


class Treatment(ConfiguredBaseModel):
    """
    The treatment information for a breast cancer diagnosis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca',
         'related_mappings': ['omop:drug_exposure', 'omop:episode']})

    radiation_therapy: Optional[YesNoEnum] = Field(default=None, description="""Whether the patient had radiation therapy or not.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Treatment'],
         'examples': [{'value': 'yes'}],
         'related_mappings': ['omop:procedure_occurrence'],
         'slot_uri': 'NCIT:C15313'} })
    neoadjuvant_therapy: Optional[YesNoEnum] = Field(default=None, description="""Whether the patient had neoadjuvant therapy or not.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Treatment'],
         'examples': [{'value': 'no'}],
         'related_mappings': ['omop:drug_exposure', 'omop:procedure_occurrence'],
         'slot_uri': 'NCIT:C15665'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Cohort.model_rebuild()
Patient.model_rebuild()
PrimaryTumor.model_rebuild()
Staging.model_rebuild()
Outcome.model_rebuild()
Treatment.model_rebuild()
