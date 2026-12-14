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

from linkml_runtime.linkml_model.types import Datetime, Float, Integer, String, Uri
from linkml_runtime.utils.metamodelcore import URI, XSDDateTime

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

    data_source: Optional[Union[str, URI]] = None
    study_id: Optional[str] = None
    retrieved_on: Optional[Union[str, XSDDateTime]] = None
    patients: Optional[Union[dict[Union[str, PatientId], Union[dict, "Patient"]], list[Union[dict, "Patient"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.data_source is not None and not isinstance(self.data_source, URI):
            self.data_source = URI(self.data_source)

        if self.study_id is not None and not isinstance(self.study_id, str):
            self.study_id = str(self.study_id)

        if self.retrieved_on is not None and not isinstance(self.retrieved_on, XSDDateTime):
            self.retrieved_on = XSDDateTime(self.retrieved_on)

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
    primary_tumor: Optional[Union[dict, "PrimaryTumor"]] = None
    outcome: Optional[Union[dict, "Outcome"]] = None
    prior_malignancy: Optional[Union[str, "YesNoEnum"]] = None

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

        if self.primary_tumor is not None and not isinstance(self.primary_tumor, PrimaryTumor):
            self.primary_tumor = PrimaryTumor(**as_dict(self.primary_tumor))

        if self.outcome is not None and not isinstance(self.outcome, Outcome):
            self.outcome = Outcome(**as_dict(self.outcome))

        if self.prior_malignancy is not None and not isinstance(self.prior_malignancy, YesNoEnum):
            self.prior_malignancy = YesNoEnum(self.prior_malignancy)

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
    tumor_stage: Optional[Union[dict, "Staging"]] = None
    diagnosis: Optional[Union[str, "DiagnosisEnum"]] = None
    treatment: Optional[Union[dict, "Treatment"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.icd10_code is not None and not isinstance(self.icd10_code, str):
            self.icd10_code = str(self.icd10_code)

        if self.icdo3_site is not None and not isinstance(self.icdo3_site, str):
            self.icdo3_site = str(self.icdo3_site)

        if self.icdo3_histology is not None and not isinstance(self.icdo3_histology, str):
            self.icdo3_histology = str(self.icdo3_histology)

        if self.pam50_subtype is not None and not isinstance(self.pam50_subtype, CancerSubTypeEnum):
            self.pam50_subtype = CancerSubTypeEnum(self.pam50_subtype)

        if self.tumor_stage is not None and not isinstance(self.tumor_stage, Staging):
            self.tumor_stage = Staging(**as_dict(self.tumor_stage))

        if self.treatment is not None and not isinstance(self.treatment, Treatment):
            self.treatment = Treatment(**as_dict(self.treatment))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Staging(YAMLRoot):
    """
    The staging information for a breast cancer diagnosis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["Staging"]
    class_class_curie: ClassVar[str] = "oncology_brca:Staging"
    class_name: ClassVar[str] = "Staging"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.Staging

    ajcc_stage: Optional[Union[str, "AJCCStageEnum"]] = None
    ajcc_version: Optional[Union[str, "AJCCEditionEnum"]] = None
    pathologic_t_stage: Optional[Union[str, "PathologicTStageEnum"]] = None
    pathologic_n_stage: Optional[Union[str, "PathologicNStageEnum"]] = None
    pathologic_m_stage: Optional[Union[str, "PathologicMStageEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.ajcc_stage is not None and not isinstance(self.ajcc_stage, AJCCStageEnum):
            self.ajcc_stage = AJCCStageEnum(self.ajcc_stage)

        if self.ajcc_version is not None and not isinstance(self.ajcc_version, AJCCEditionEnum):
            self.ajcc_version = AJCCEditionEnum(self.ajcc_version)

        if self.pathologic_t_stage is not None and not isinstance(self.pathologic_t_stage, PathologicTStageEnum):
            self.pathologic_t_stage = PathologicTStageEnum(self.pathologic_t_stage)

        if self.pathologic_n_stage is not None and not isinstance(self.pathologic_n_stage, PathologicNStageEnum):
            self.pathologic_n_stage = PathologicNStageEnum(self.pathologic_n_stage)

        if self.pathologic_m_stage is not None and not isinstance(self.pathologic_m_stage, PathologicMStageEnum):
            self.pathologic_m_stage = PathologicMStageEnum(self.pathologic_m_stage)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Outcome(YAMLRoot):
    """
    The outcome information for a breast cancer diagnosis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["Outcome"]
    class_class_curie: ClassVar[str] = "oncology_brca:Outcome"
    class_name: ClassVar[str] = "Outcome"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.Outcome

    os_status: Optional[Union[str, "OsEnum"]] = None
    os_months: Optional[float] = None
    dfs_status: Optional[Union[str, "DfsEnum"]] = None
    dfs_months: Optional[float] = None
    cancer_status: Optional[Union[str, "CancerStatusEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.os_status is not None and not isinstance(self.os_status, OsEnum):
            self.os_status = OsEnum(self.os_status)

        if self.os_months is not None and not isinstance(self.os_months, float):
            self.os_months = float(self.os_months)

        if self.dfs_status is not None and not isinstance(self.dfs_status, DfsEnum):
            self.dfs_status = DfsEnum(self.dfs_status)

        if self.dfs_months is not None and not isinstance(self.dfs_months, float):
            self.dfs_months = float(self.dfs_months)

        if self.cancer_status is not None and not isinstance(self.cancer_status, CancerStatusEnum):
            self.cancer_status = CancerStatusEnum(self.cancer_status)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Treatment(YAMLRoot):
    """
    The treatment information for a breast cancer diagnosis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ONCOLOGY_BRCA["Treatment"]
    class_class_curie: ClassVar[str] = "oncology_brca:Treatment"
    class_name: ClassVar[str] = "Treatment"
    class_model_uri: ClassVar[URIRef] = ONCOLOGY_BRCA.Treatment

    radiation_therapy: Optional[Union[str, "YesNoEnum"]] = None
    neoadjuvant_therapy: Optional[Union[str, "YesNoEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.radiation_therapy is not None and not isinstance(self.radiation_therapy, YesNoEnum):
            self.radiation_therapy = YesNoEnum(self.radiation_therapy)

        if self.neoadjuvant_therapy is not None and not isinstance(self.neoadjuvant_therapy, YesNoEnum):
            self.neoadjuvant_therapy = YesNoEnum(self.neoadjuvant_therapy)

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

class AJCCEditionEnum(EnumDefinitionImpl):
    """
    AJCC Cancer Staging Manual edition.
    """
    ajcc_3rd = PermissibleValue(
        text="ajcc_3rd",
        description="AJCC 3rd edition")
    ajcc_4th = PermissibleValue(
        text="ajcc_4th",
        description="AJCC 4th edition")
    ajcc_5th = PermissibleValue(
        text="ajcc_5th",
        description="AJCC 5th edition")
    ajcc_6th = PermissibleValue(
        text="ajcc_6th",
        description="AJCC 6th edition")
    ajcc_7th = PermissibleValue(
        text="ajcc_7th",
        description="AJCC 7th edition")

    _defn = EnumDefinition(
        name="AJCCEditionEnum",
        description="AJCC Cancer Staging Manual edition.",
    )

class AJCCStageEnum(EnumDefinitionImpl):
    """
    AJCC overall stage groups. meaning = generic NCIt stage term; related_mappings = breast-specific NCIt terms (AJCC
    v6/v7) where they exist.
    """
    stage_i = PermissibleValue(
        text="stage_i",
        description="Stage I",
        meaning=NCIT["C27966"])
    stage_ia = PermissibleValue(
        text="stage_ia",
        description="Stage IA",
        meaning=NCIT["C27975"])
    stage_ib = PermissibleValue(
        text="stage_ib",
        description="Stage IB",
        meaning=NCIT["C27976"])
    stage_ii = PermissibleValue(
        text="stage_ii",
        description="Stage II",
        meaning=NCIT["C28054"])
    stage_iia = PermissibleValue(
        text="stage_iia",
        description="Stage IIA",
        meaning=NCIT["C27967"])
    stage_iib = PermissibleValue(
        text="stage_iib",
        description="Stage IIB",
        meaning=NCIT["C27968"])
    stage_iii = PermissibleValue(
        text="stage_iii",
        description="Stage III",
        meaning=NCIT["C27970"])
    stage_iiia = PermissibleValue(
        text="stage_iiia",
        description="Stage IIIA",
        meaning=NCIT["C27977"])
    stage_iiib = PermissibleValue(
        text="stage_iiib",
        description="Stage IIIB",
        meaning=NCIT["C27978"])
    stage_iiic = PermissibleValue(
        text="stage_iiic",
        description="Stage IIIC",
        meaning=NCIT["C27982"])
    stage_iv = PermissibleValue(
        text="stage_iv",
        description="Stage IV",
        meaning=NCIT["C27971"])
    stage_x = PermissibleValue(
        text="stage_x",
        description="Stage cannot be assessed (source \"STAGE X\"). Not a stage group.",
        meaning=NCIT["C95957"])

    _defn = EnumDefinition(
        name="AJCCStageEnum",
        description="""AJCC overall stage groups. meaning = generic NCIt stage term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist.""",
    )

class PathologicTStageEnum(EnumDefinitionImpl):
    """
    Pathologic primary tumour (pT) category, as recorded in TCGA PATH_T_STAGE. meaning = generic NCIt pT term;
    related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist. Mixed AJCC editions in the source.
    """
    tx = PermissibleValue(
        text="tx",
        description="TX (not assessed)",
        meaning=NCIT["C48737"])
    t1 = PermissibleValue(
        text="t1",
        description="T1",
        meaning=NCIT["C48759"])
    t1a = PermissibleValue(
        text="t1a",
        description="T1A",
        meaning=NCIT["C48760"])
    t1b = PermissibleValue(
        text="t1b",
        description="T1B",
        meaning=NCIT["C48761"])
    t1c = PermissibleValue(
        text="t1c",
        description="T1C",
        meaning=NCIT["C48763"])
    t2 = PermissibleValue(
        text="t2",
        description="T2",
        meaning=NCIT["C48764"])
    t2a = PermissibleValue(
        text="t2a",
        description="T2A (no breast-specific AJCC category)",
        meaning=NCIT["C48765"])
    t2b = PermissibleValue(
        text="t2b",
        description="T2B (no breast-specific AJCC category)",
        meaning=NCIT["C48766"])
    t3 = PermissibleValue(
        text="t3",
        description="T3",
        meaning=NCIT["C48768"])
    t3a = PermissibleValue(
        text="t3a",
        description="T3A (no breast-specific AJCC category)",
        meaning=NCIT["C48769"])
    t4 = PermissibleValue(
        text="t4",
        description="T4",
        meaning=NCIT["C48772"])
    t4b = PermissibleValue(
        text="t4b",
        description="T4B",
        meaning=NCIT["C48774"])
    t4d = PermissibleValue(
        text="t4d",
        description="T4D",
        meaning=NCIT["C48776"])

    _defn = EnumDefinition(
        name="PathologicTStageEnum",
        description="""Pathologic primary tumour (pT) category, as recorded in TCGA PATH_T_STAGE. meaning = generic NCIt pT term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist. Mixed AJCC editions in the source.""",
    )

class PathologicNStageEnum(EnumDefinitionImpl):
    """
    Pathologic regional lymph node (pN) category, as recorded in TCGA PATH_N_STAGE. meaning = generic NCIt pN term;
    related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist.
    """
    nx = PermissibleValue(
        text="nx",
        description="NX (not assessed)",
        meaning=NCIT["C48718"])
    n0 = PermissibleValue(
        text="n0",
        description="N0",
        meaning=NCIT["C48745"])
    n0_i_minus = PermissibleValue(
        text="n0_i_minus",
        description="N0 (I-)",
        meaning=NCIT["C95921"])
    n0_i_plus = PermissibleValue(
        text="n0_i_plus",
        description="N0 (I+)",
        meaning=NCIT["C95922"])
    n0_mol_plus = PermissibleValue(
        text="n0_mol_plus",
        description="N0 (MOL+)",
        meaning=NCIT["C95925"])
    n1 = PermissibleValue(
        text="n1",
        description="N1",
        meaning=NCIT["C48746"])
    n1mi = PermissibleValue(
        text="n1mi",
        description="N1MI",
        meaning=NCIT["C95955"])
    n1a = PermissibleValue(
        text="n1a",
        description="N1A",
        meaning=NCIT["C48747"])
    n1b = PermissibleValue(
        text="n1b",
        description="N1B",
        meaning=NCIT["C48748"])
    n1c = PermissibleValue(
        text="n1c",
        description="N1C",
        meaning=NCIT["C48749"])
    n2 = PermissibleValue(
        text="n2",
        description="N2",
        meaning=NCIT["C48750"])
    n2a = PermissibleValue(
        text="n2a",
        description="N2A",
        meaning=NCIT["C48751"])
    n3 = PermissibleValue(
        text="n3",
        description="N3",
        meaning=NCIT["C48754"])
    n3a = PermissibleValue(
        text="n3a",
        description="N3A",
        meaning=NCIT["C48755"])
    n3b = PermissibleValue(
        text="n3b",
        description="N3B",
        meaning=NCIT["C48756"])
    n3c = PermissibleValue(
        text="n3c",
        description="N3C",
        meaning=NCIT["C48757"])

    _defn = EnumDefinition(
        name="PathologicNStageEnum",
        description="""Pathologic regional lymph node (pN) category, as recorded in TCGA PATH_N_STAGE. meaning = generic NCIt pN term; related_mappings = breast-specific NCIt terms (AJCC v6/v7) where they exist.""",
    )

class PathologicMStageEnum(EnumDefinitionImpl):
    """
    Distant metastasis (M) category, as recorded in TCGA PATH_M_STAGE. meaning = generic NCIt M term; related_mappings
    = breast-specific NCIt terms where they exist.
    """
    mx = PermissibleValue(
        text="mx",
        description="MX (not assessed; removed in AJCC 7th edition)",
        meaning=NCIT["C48704"])
    m0 = PermissibleValue(
        text="m0",
        description="M0",
        meaning=NCIT["C48699"])
    cm0_i_plus = PermissibleValue(
        text="cm0_i_plus",
        description="CM0 (I+)",
        meaning=NCIT["C95956"])
    m1 = PermissibleValue(
        text="m1",
        description="M1",
        meaning=NCIT["C48700"])

    _defn = EnumDefinition(
        name="PathologicMStageEnum",
        description="""Distant metastasis (M) category, as recorded in TCGA PATH_M_STAGE. meaning = generic NCIt M term; related_mappings = breast-specific NCIt terms where they exist.""",
    )

class OsEnum(EnumDefinitionImpl):
    """
    Overall survival status of the patient.
    """
    alive = PermissibleValue(
        text="alive",
        description="Alive",
        meaning=NCIT["C37987"])
    deceased = PermissibleValue(
        text="deceased",
        description="Deceased",
        meaning=NCIT["C28554"])

    _defn = EnumDefinition(
        name="OsEnum",
        description="Overall survival status of the patient.",
    )

class DfsEnum(EnumDefinitionImpl):
    """
    Disease-free survival status of the patient.
    """
    disease_free = PermissibleValue(
        text="disease_free",
        description="Disease-free",
        meaning=NCIT["C173158"])
    recurrence_or_progression = PermissibleValue(
        text="recurrence_or_progression",
        description="Recurrence or progression")

    _defn = EnumDefinition(
        name="DfsEnum",
        description="Disease-free survival status of the patient.",
    )

class DiagnosisEnum(EnumDefinitionImpl):
    """
    The primary diagnosis of the patient.
    """
    _defn = EnumDefinition(
        name="DiagnosisEnum",
        description="The primary diagnosis of the patient.",
    )

class YesNoEnum(EnumDefinitionImpl):
    """
    A binary value Yes/No.
    """
    yes = PermissibleValue(
        text="yes",
        description="Yes",
        meaning=NCIT["C49488"])
    no = PermissibleValue(
        text="no",
        description="No",
        meaning=NCIT["C49487"])

    _defn = EnumDefinition(
        name="YesNoEnum",
        description="A binary value Yes/No.",
    )

class CancerStatusEnum(EnumDefinitionImpl):
    """
    The cancer status of the patient.
    """
    tumor_free = PermissibleValue(
        text="tumor_free",
        description="Tumor free",
        meaning=NCIT["C156848"])
    with_tumor = PermissibleValue(
        text="with_tumor",
        description="With tumor",
        meaning=NCIT["C156849"])

    _defn = EnumDefinition(
        name="CancerStatusEnum",
        description="The cancer status of the patient.",
    )

# Slots
class slots:
    pass

slots.cohort__data_source = Slot(uri=ONCOLOGY_BRCA.data_source, name="cohort__data_source", curie=ONCOLOGY_BRCA.curie('data_source'),
                   model_uri=ONCOLOGY_BRCA.cohort__data_source, domain=None, range=Optional[Union[str, URI]])

slots.cohort__study_id = Slot(uri=ONCOLOGY_BRCA.study_id, name="cohort__study_id", curie=ONCOLOGY_BRCA.curie('study_id'),
                   model_uri=ONCOLOGY_BRCA.cohort__study_id, domain=None, range=Optional[str])

slots.cohort__retrieved_on = Slot(uri=ONCOLOGY_BRCA.retrieved_on, name="cohort__retrieved_on", curie=ONCOLOGY_BRCA.curie('retrieved_on'),
                   model_uri=ONCOLOGY_BRCA.cohort__retrieved_on, domain=None, range=Optional[Union[str, XSDDateTime]])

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

slots.patient__primary_tumor = Slot(uri=ONCOLOGY_BRCA.primary_tumor, name="patient__primary_tumor", curie=ONCOLOGY_BRCA.curie('primary_tumor'),
                   model_uri=ONCOLOGY_BRCA.patient__primary_tumor, domain=None, range=Optional[Union[dict, PrimaryTumor]])

slots.patient__outcome = Slot(uri=ONCOLOGY_BRCA.outcome, name="patient__outcome", curie=ONCOLOGY_BRCA.curie('outcome'),
                   model_uri=ONCOLOGY_BRCA.patient__outcome, domain=None, range=Optional[Union[dict, Outcome]])

slots.patient__prior_malignancy = Slot(uri=NCIT.C18849, name="patient__prior_malignancy", curie=NCIT.curie('C18849'),
                   model_uri=ONCOLOGY_BRCA.patient__prior_malignancy, domain=None, range=Optional[Union[str, "YesNoEnum"]])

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

slots.primaryTumor__tumor_stage = Slot(uri=ONCOLOGY_BRCA.tumor_stage, name="primaryTumor__tumor_stage", curie=ONCOLOGY_BRCA.curie('tumor_stage'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__tumor_stage, domain=None, range=Optional[Union[dict, Staging]])

slots.primaryTumor__diagnosis = Slot(uri=ONCOLOGY_BRCA.diagnosis, name="primaryTumor__diagnosis", curie=ONCOLOGY_BRCA.curie('diagnosis'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__diagnosis, domain=None, range=Optional[Union[str, "DiagnosisEnum"]])

slots.primaryTumor__treatment = Slot(uri=ONCOLOGY_BRCA.treatment, name="primaryTumor__treatment", curie=ONCOLOGY_BRCA.curie('treatment'),
                   model_uri=ONCOLOGY_BRCA.primaryTumor__treatment, domain=None, range=Optional[Union[dict, Treatment]])

slots.staging__ajcc_stage = Slot(uri=ONCOLOGY_BRCA.ajcc_stage, name="staging__ajcc_stage", curie=ONCOLOGY_BRCA.curie('ajcc_stage'),
                   model_uri=ONCOLOGY_BRCA.staging__ajcc_stage, domain=None, range=Optional[Union[str, "AJCCStageEnum"]])

slots.staging__ajcc_version = Slot(uri=ONCOLOGY_BRCA.ajcc_version, name="staging__ajcc_version", curie=ONCOLOGY_BRCA.curie('ajcc_version'),
                   model_uri=ONCOLOGY_BRCA.staging__ajcc_version, domain=None, range=Optional[Union[str, "AJCCEditionEnum"]])

slots.staging__pathologic_t_stage = Slot(uri=ONCOLOGY_BRCA.pathologic_t_stage, name="staging__pathologic_t_stage", curie=ONCOLOGY_BRCA.curie('pathologic_t_stage'),
                   model_uri=ONCOLOGY_BRCA.staging__pathologic_t_stage, domain=None, range=Optional[Union[str, "PathologicTStageEnum"]])

slots.staging__pathologic_n_stage = Slot(uri=ONCOLOGY_BRCA.pathologic_n_stage, name="staging__pathologic_n_stage", curie=ONCOLOGY_BRCA.curie('pathologic_n_stage'),
                   model_uri=ONCOLOGY_BRCA.staging__pathologic_n_stage, domain=None, range=Optional[Union[str, "PathologicNStageEnum"]])

slots.staging__pathologic_m_stage = Slot(uri=ONCOLOGY_BRCA.pathologic_m_stage, name="staging__pathologic_m_stage", curie=ONCOLOGY_BRCA.curie('pathologic_m_stage'),
                   model_uri=ONCOLOGY_BRCA.staging__pathologic_m_stage, domain=None, range=Optional[Union[str, "PathologicMStageEnum"]])

slots.outcome__os_status = Slot(uri=NCIT.C25717, name="outcome__os_status", curie=NCIT.curie('C25717'),
                   model_uri=ONCOLOGY_BRCA.outcome__os_status, domain=None, range=Optional[Union[str, "OsEnum"]])

slots.outcome__os_months = Slot(uri=NCIT.C125201, name="outcome__os_months", curie=NCIT.curie('C125201'),
                   model_uri=ONCOLOGY_BRCA.outcome__os_months, domain=None, range=Optional[float])

slots.outcome__dfs_status = Slot(uri=ONCOLOGY_BRCA.dfs_status, name="outcome__dfs_status", curie=ONCOLOGY_BRCA.curie('dfs_status'),
                   model_uri=ONCOLOGY_BRCA.outcome__dfs_status, domain=None, range=Optional[Union[str, "DfsEnum"]])

slots.outcome__dfs_months = Slot(uri=NCIT.C17751, name="outcome__dfs_months", curie=NCIT.curie('C17751'),
                   model_uri=ONCOLOGY_BRCA.outcome__dfs_months, domain=None, range=Optional[float])

slots.outcome__cancer_status = Slot(uri=ONCOLOGY_BRCA.cancer_status, name="outcome__cancer_status", curie=ONCOLOGY_BRCA.curie('cancer_status'),
                   model_uri=ONCOLOGY_BRCA.outcome__cancer_status, domain=None, range=Optional[Union[str, "CancerStatusEnum"]])

slots.treatment__radiation_therapy = Slot(uri=NCIT.C15313, name="treatment__radiation_therapy", curie=NCIT.curie('C15313'),
                   model_uri=ONCOLOGY_BRCA.treatment__radiation_therapy, domain=None, range=Optional[Union[str, "YesNoEnum"]])

slots.treatment__neoadjuvant_therapy = Slot(uri=NCIT.C15665, name="treatment__neoadjuvant_therapy", curie=NCIT.curie('C15665'),
                   model_uri=ONCOLOGY_BRCA.treatment__neoadjuvant_therapy, domain=None, range=Optional[Union[str, "YesNoEnum"]])
