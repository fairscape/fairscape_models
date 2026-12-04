<<<<<<< HEAD
from pydantic import Field, ConfigDict, model_validator
from typing import Optional, List, Union

from fairscape_models.fairscape_base import IdentifierValue, COMPUTATION_TYPE
from fairscape_models.activity import Activity

class Computation(Activity):
    metadataType: Optional[Union[List[str], str]] = Field(default=['prov:Activity', "https://w3id.org/EVI#Computation"], alias="@type")
    additionalType: Optional[str] = Field(default=COMPUTATION_TYPE)
    runBy: Union[str, IdentifierValue]
    dateCreated: str
    datePublished: Optional[str] = Field(default=None)
    additionalDocumentation: Optional[str] = Field(default=None)
    command: Optional[Union[List[str], str]] = Field(default=None)
    parameter: Optional[Union[List[str], str]] = Field(default=None)
    usedSoftware: Optional[List[IdentifierValue]] = Field(default=[])
    usedMLModel: Optional[List[IdentifierValue]] = Field(default=[])
    usedDataset: Optional[List[IdentifierValue]] = Field(default=[])
    usedContainer: Optional[List[IdentifierValue]] = Field(default=[])
    annotatedBy: Optional[List[IdentifierValue]] = Field(default=[], alias="evi:annotatedBy")

    @model_validator(mode='after')
    def populate_prov_fields(self):
        """Auto-populate PROV-O fields from EVI fields"""
        self.metadataType = ['prov:Activity', "https://w3id.org/EVI#Computation"]

        # Aggregate all inputs into prov:used
        used_items = []
        if self.usedSoftware:
            used_items.extend(self.usedSoftware)
        if self.usedMLModel:
            used_items.extend(self.usedMLModel)
        if self.usedDataset:
            used_items.extend(self.usedDataset)
        if self.usedContainer:
            used_items.extend(self.usedContainer)
        self.used = used_items

        if self.runBy:
            self.wasAssociatedWith = [self.runBy]

        return self
=======
from pydantic import Field, ConfigDict, model_validator
from typing import Optional, List, Union

from fairscape_models.fairscape_base import IdentifierValue, COMPUTATION_TYPE
from fairscape_models.activity import Activity

class Computation(Activity):
    metadataType: Optional[Union[List[str], str]] = Field(default=['prov:Activity', "https://w3id.org/EVI#Computation"], alias="@type")
    additionalType: Optional[str] = Field(default=COMPUTATION_TYPE)
    runBy: Union[str, IdentifierValue]
    dateCreated: str
    datePublished: Optional[str] = Field(default=None)
    additionalDocumentation: Optional[str] = Field(default=None)
    command: Optional[Union[List[str], str]] = Field(default=None)
    parameter: Optional[Union[List[str], str]] = Field(default=None)
    usedSoftware: Optional[List[IdentifierValue]] = Field(default=[])
    usedMLModel: Optional[List[IdentifierValue]] = Field(default=[])
    usedDataset: Optional[List[IdentifierValue]] = Field(default=[])
    annotatedBy: Optional[List[IdentifierValue]] = Field(default=[], alias="evi:annotatedBy")

    @model_validator(mode='after')
    def populate_prov_fields(self):
        """Auto-populate PROV-O fields from EVI fields"""
        self.metadataType = ['prov:Activity', "https://w3id.org/EVI#Computation"]

        # Aggregate all inputs into prov:used
        used_items = []
        if self.usedSoftware:
            used_items.extend(self.usedSoftware)
        if self.usedMLModel:
            used_items.extend(self.usedMLModel)
        if self.usedDataset:
            used_items.extend(self.usedDataset)
        self.used = used_items

        if self.runBy:
            self.wasAssociatedWith = [self.runBy]

        return self
>>>>>>> db571f9 (merging into main)
