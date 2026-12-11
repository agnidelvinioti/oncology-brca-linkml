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
OMOP = CurieNamespace('OMOP', 'https://ohdsi.github.io/CommonDataModel/cdm55.html#')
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

        super().__post_init__(**kwargs)


# Enumerations
class SexEnum(EnumDefinitionImpl):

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
    )

class RaceEnum(EnumDefinitionImpl):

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
    )

class EthnicityEnum(EnumDefinitionImpl):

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
