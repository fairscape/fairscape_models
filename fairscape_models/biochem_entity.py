from pydantic import Field, ConfigDict, model_validator
from typing import Optional, List, Union

from fairscape_models.fairscape_base import IdentifierValue, IdentifierPropertyValue, Identifier
from fairscape_models._version import __version__

class BioChemEntity(Identifier):
    """ Pydantic model for the Schema.org BioChemEntity datatype

    This class can apply to Protiens, Genes, Chemical Entities, or Biological Samples
    """
    guid: str = Field(alias="@id")
    metadataType: Optional[Union[List[str], str]] = Field(default=['prov:Entity', 'BioChemEntity'], alias="@type")
    name: str
    identifier: Optional[List[IdentifierPropertyValue]] = Field(default=[])
    associatedDisease: Optional[IdentifierValue] = Field(default=None)
    usedBy: Optional[List[IdentifierValue]] = Field(default=[])
    description: Optional[str] = Field(default=None)
    isPartOf: Optional[List[IdentifierValue]] = Field(default=[])
    fairscapeVersion: str = __version__
    
    model_config = ConfigDict(extra="allow")

    @model_validator(mode='after')
    def populate_prov_fields(self):
        self.metadataType = ['prov:Entity', 'evi:BioChemEntity']
        return self