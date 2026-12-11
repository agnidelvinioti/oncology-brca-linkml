# Auto generated from oncology_brca_linkml.yaml by pythongen.py version: 0.0.1
# Schema: oncology_brca
#
# id: https://w3id.org/agnidelvinioti/oncology-brca
# description:
# license: MIT

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Integer, String

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
MONDO = CurieNamespace('MONDO', 'http://purl.obolibrary.org/obo/MONDO_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
OBO = CurieNamespace('obo', 'http://purl.obolibrary.org/obo/')
OMOP = CurieNamespace('omop', 'https://ohdsi.github.io/CommonDataModel/cdm55.html#')
ONCOLOGY_BRCA = CurieNamespace('oncology_brca', 'https://w3id.org/agnidelvinioti/oncology-brca/')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
DEFAULT_ = ONCOLOGY_BRCA


# Types

# Class references
class PatientId(extended_str):
    pass


@dataclass(repr=False)
class Cohort(YAMLRoot):
    """
    A collection of patients in a study.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["Cohort"]
    class_class_curie: ClassVar[str] = "oncology_brca:Cohort"
    class_name: ClassVar[str] = "Cohort"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.Cohort

    patients: Optional[Union[dict[Union[str, PatientId], Union[dict, "Patient"]], list[Union[dict, "Patient"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="patients", slot_type=Patient, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Patient(YAMLRoot):
    """
    A person with breast cancer in the TCGA BRCA cohort.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["Patient"]
    class_class_curie: ClassVar[str] = "oncology_brca:Patient"
    class_name: ClassVar[str] = "Patient"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.Patient

    id: Union[str, PatientId] = None
    age_at_diagnosis: Optional[int] = None
    sex: Optional[Union[str, "SexEnum"]] = None
    ethnicity: Optional[Union[str, "EthnicityEnum"]] = None
    race: Optional[Union[str, "RaceEnum"]] = None
    diagnosis: Optional[Union[dict, "PrimaryTumor"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PatientId):
            self.id = PatientId(self.id)

        if self.age_at_diagnosis is not None and not isinstance(self.age_at_diagnosis, int):
            self.age_at_diagnosis = int(self.age_at_diagnosis)

        if self.sex is not None and not isinstance(self.sex, SexEnum):
            self.sex = SexEnum(self.sex)

        if self.ethnicity is not None and not isinstance(self.ethnicity, EthnicityEnum):
            self.ethnicity = EthnicityEnum(self.ethnicity)

        if self.race is not None and not isinstance(self.race, RaceEnum):
            self.race = RaceEnum(self.race)

        if self.diagnosis is not None and not isinstance(self.diagnosis, PrimaryTumor):
            self.diagnosis = PrimaryTumor(**as_dict(self.diagnosis))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PrimaryTumor(YAMLRoot):
    """
    A diagnosis of breast cancer for a patient in the TCGA BRCA cohort.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["PrimaryTumor"]
    class_class_curie: ClassVar[str] = "oncology_brca:PrimaryTumor"
    class_name: ClassVar[str] = "PrimaryTumor"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.PrimaryTumor

    icd10_code: Optional[str] = None
    icdo3_site: Optional[str] = None
    icdo3_histology: Optional[str] = None
    pam50_subtype: Optional[Union[str, "CancerSubTypeEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.icd10_code is not None and not isinstance(self.icd10_code, str):
            self.icd10_code = str(self.icd10_code)

        if self.icdo3_site is not None and not isinstance(self.icdo3_site, str):
            self.icdo3_site = str(self.icdo3_site)

        if self.icdo3_histology is not None and not isinstance(self.icdo3_histology, str):
            self.icdo3_histology = str(self.icdo3_histology)

        if self.pam50_subtype is not None and not isinstance(self.pam50_subtype, CancerSubTypeEnum):
            self.pam50_subtype = CancerSubTypeEnum(self.pam50_subtype)

        super().__post_init__(**kwargs)


# Enumerations
class SexEnum(EnumDefinitionImpl):
    """
    Sex of the patient.
    """
    male = PermissibleValue(
        text="male",
        description="Male",
        meaning=NCIT["C20197"])
    female = PermissibleValue(
        text="female",
        description="Female",
        meaning=NCIT["C16576"])

    _defn = EnumDefinition(
        name="SexEnum",
        description="Sex of the patient.",
    )

class RaceEnum(EnumDefinitionImpl):
    """
    Race of the patient.
    """
    white = PermissibleValue(
        text="white",
        description="White",
        meaning=NCIT["C41261"])
    black_or_african_american = PermissibleValue(
        text="black_or_african_american",
        description="Black or African American",
        meaning=NCIT["C16352"])
    asian = PermissibleValue(
        text="asian",
        description="Asian",
        meaning=NCIT["C41260"])
    american_indian_or_alaska_native = PermissibleValue(
        text="american_indian_or_alaska_native",
        description="American Indian or Alaska Native",
        meaning=NCIT["C41259"])

    _defn = EnumDefinition(
        name="RaceEnum",
        description="Race of the patient.",
    )

class EthnicityEnum(EnumDefinitionImpl):
    """
    Ethnicity of the patient.
    """
    hispanic_or_latino = PermissibleValue(
        text="hispanic_or_latino",
        description="Hispanic or Latino",
        meaning=NCIT["C17459"])
    not_hispanic_or_latino = PermissibleValue(
        text="not_hispanic_or_latino",
        description="Not Hispanic or Latino",
        meaning=NCIT["C41222"])

    _defn = EnumDefinition(
        name="EthnicityEnum",
        description="Ethnicity of the patient.",
    )

class CancerSubTypeEnum(EnumDefinitionImpl):
    """
    PAM50 intrinsic subtypes.
    """
    luminal_a = PermissibleValue(
        text="luminal_a",
        description="Luminal A",
        meaning=NCIT["C53554"])
    luminal_b = PermissibleValue(
        text="luminal_b",
        description="Luminal B",
        meaning=NCIT["C53555"])
    her2_enriched = PermissibleValue(
        text="her2_enriched",
        description="""HER2-enriched (by gene expression). Not the same as clinical HER2-positive (IHC/ISH), so only a close match.""")
    basal_like = PermissibleValue(
        text="basal_like",
        description="Basal-like",
        meaning=NCIT["C53558"])
    normal_like = PermissibleValue(
        text="normal_like",
        description="Normal breast-like",
        meaning=NCIT["C53557"])

    _defn = EnumDefinition(
        name="CancerSubTypeEnum",
        description="PAM50 intrinsic subtypes.",
    )

# Slots
class slots:
    pass

slots.cohort__patients = Slot(uri=ONCOLOGY_BRCA.patients, name="cohort__patients", curie=ONCOLOGY_BRCA.curie('patients'),
                   model_uri=ONCOLOGY_BRCA.cohort__patients, domain=None, range=Optional[Union[dict[Union[str, PatientId], Union[dict, Patient]], list[Union[dict, Patient]]]])

slots.patient__id = Slot(uri=ONCOLOGY_BRCA.id, name="patient__id", curie=ONCOLOGY_BRCA.curie('id'),
                   model_uri=ONCOLOGY_BRCA.patient__id, domain=None, range=URIRef,
                   pattern=re.compile(r'^TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}$'))

slots.patient__age_at_diagnosis = Slot(uri=ONCOLOGY_BRCA.age_at_diagnosis, name="patient__age_at_diagnosis", curie=ONCOLOGY_BRCA.curie('age_at_diagnosis'),
                   model_uri=ONCOLOGY_BRCA.patient__age_at_diagnosis, domain=None, range=Optional[int])

slots.patient__sex = Slot(uri=NCIT.C28421, name="patient__sex", curie=NCIT.curie('C28421'),
                   model_uri=ONCOLOGY_BRCA.patient__sex, domain=None, range=Optional[Union[str, "SexEnum"]])

slots.patient__ethnicity = Slot(uri=NCIT.C93563, name="patient__ethnicity", curie=NCIT.curie('C93563'),
                   model_uri=ONCOLOGY_BRCA.patient__ethnicity, domain=None, range=Optional[Union[str, "EthnicityEnum"]])

slots.patient__race = Slot(uri=NCIT.C17049, name="patient__race", curie=NCIT.curie('C17049'),
                   model_uri=ONCOLOGY_BRCA.patient__race, domain=None, range=Optional[Union[str, "RaceEnum"]])

slots.patient__diagnosis = Slot(uri=ONCOLOGY_BRCA.diagnosis, name="patient__diagnosis", curie=ONCOLOGY_BRCA.curie('diagnosis'),
                   model_uri=ONCOLOGY_BRCA.patient__diagnosis, domain=None, range=Optional[Union[dict, PrimaryTumor]])

slots.primaryTumor__icd10_code = Slot(uri=ONCOLOGY_BRCA.icd10_code, name="primaryTumor__icd10_code", curie=ONCOLOGY_BRCA.curie('icd10_code'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__icd10_code, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[A-Z][0-9]{2}(\.[0-9])?$'))

slots.primaryTumor__icdo3_site = Slot(uri=ONCOLOGY_BRCA.icdo3_site, name="primaryTumor__icdo3_site", curie=ONCOLOGY_BRCA.curie('icdo3_site'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__icdo3_site, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[A-Z][0-9]{2}(\.[0-9])?$'))

slots.primaryTumor__icdo3_histology = Slot(uri=ONCOLOGY_BRCA.icdo3_histology, name="primaryTumor__icdo3_histology", curie=ONCOLOGY_BRCA.curie('icdo3_histology'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__icdo3_histology, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]{4}/[0-9]$'))

slots.primaryTumor__pam50_subtype = Slot(uri=ONCOLOGY_BRCA.pam50_subtype, name="primaryTumor__pam50_subtype", curie=ONCOLOGY_BRCA.curie('pam50_subtype'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__pam50_subtype, domain=None, range=Optional[Union[str, "CancerSubTypeEnum"]])
