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


linkml_meta = LinkMLMeta({'default_prefix': 'oncology_brca',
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



class Cohort(ConfiguredBaseModel):
    """
    A collection of patients in a study.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca',
         'tree_root': True})

    patients: Optional[list[Patient]] = Field(default=None, description="""The patients in the cohort.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })


class Patient(ConfiguredBaseModel):
    """
    A person with breast cancer in the TCGA BRCA cohort.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['omop:person'],
         'from_schema': 'https://w3id.org/agnidelvinioti/oncology-brca'})

    id: str = Field(default=..., description="""TCGA patient barcode, e.g. TCGA-3C-AALI.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'], 'exact_mappings': ['omop:person_source_value']} })
    age_at_diagnosis: Optional[int] = Field(default=None, description="""Age of the patient at diagnosis.""", ge=0, le=120, json_schema_extra = { "linkml_meta": {'domain_of': ['Patient']} })
    sex: Optional[SexEnum] = Field(default=None, description="""Sex of the patient.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['omop:gender_concept_id'],
         'domain_of': ['Patient'],
         'slot_uri': 'NCIT:C28421'} })
    ethnicity: Optional[EthnicityEnum] = Field(default=None, description="""Ethnicity of the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'exact_mappings': ['omop:ethnicity_concept_id'],
         'slot_uri': 'NCIT:C93563'} })
    race: Optional[RaceEnum] = Field(default=None, description="""Race of the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient'],
         'exact_mappings': ['omop:race_concept_id'],
         'slot_uri': 'NCIT:C17049'} })
    diagnosis: Optional[PrimaryTumor] = Field(default=None, description="""The primary tumor diagnosis information for the patient.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Patient']} })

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

    icd10_code: Optional[str] = Field(default=None, description="""The ICD-10 code for the diagnosis, e.g. C50.9.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['omop:condition_source_value'],
         'domain_of': ['PrimaryTumor']} })
    icdo3_site: Optional[str] = Field(default=None, description="""The ICD-O-3 site, e.g. C50.9.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor']} })
    icdo3_histology: Optional[str] = Field(default=None, description="""The ICD-O-3 histology code for the diagnosis, e.g. 8500/3.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor']} })
    pam50_subtype: Optional[CancerSubTypeEnum] = Field(default=None, description="""The PAM50 molecular subtype of the tumor, e.g. Luminal A.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrimaryTumor'], 'related_mappings': ['omop:measurement']} })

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


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Cohort.model_rebuild()
Patient.model_rebuild()
PrimaryTumor.model_rebuild()
