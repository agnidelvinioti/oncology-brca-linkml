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

from linkml_runtime.linkml_model.types import String

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
MONDO = CurieNamespace('MONDO', 'http://purl.obolibrary.org/obo/MONDO_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
ONCOLOGY_BRCA = CurieNamespace('oncology_brca', 'https://w3id.org/agnidelvinioti/oncology-brca/')
DEFAULT_ = ONCOLOGY_BRCA


# Types

# Class references
class PatientId(extended_str):
    pass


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

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PatientId):
            self.id = PatientId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.patient__id = Slot(uri=ONCOLOGY_BRCA.id, name="patient__id", curie=ONCOLOGY_BRCA.curie('id'),
                   model_uri=ONCOLOGY_BRCA.patient__id, domain=None, range=URIRef)
