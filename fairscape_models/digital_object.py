<<<<<<< HEAD
from pydantic import Field, ConfigDict, field_validator
from typing import Optional, List, Union

from fairscape_models.fairscape_base import IdentifierValue, Identifier, PersistentIdentifierPattern
from fairscape_models._version import __version__

class DigitalObject(Identifier):
    """Base class for DigitalObject types (Dataset, Software, MLModel)"""
    guid: str = Field(alias="@id", pattern=PersistentIdentifierPattern)
    name: str
    metadataType: Optional[Union[List[str], str]] = Field(default=['prov:Entity', "https://w3id.org/EVI#DigitalObject"], alias="@type")
    author: Union[str, IdentifierValue, List[Union[str, IdentifierValue]]]
    description: str = Field(min_length=10)
    version: str = Field(default="0.1.0")
    datePublished: Optional[str] = Field(default=None)
    associatedPublication: Optional[Union[str, List[str]]] = Field(default=None)
    additionalDocumentation: Optional[str] = Field(default=None)
    contentUrl: Optional[Union[str, List[str]]] = Field(default=None)
    isPartOf: Optional[List[IdentifierValue]] = Field(default=[])
    usedByComputation: Optional[List[IdentifierValue]] = Field(default=[])
    md5: Optional[Union[str,List[str]]] = Field(default=None, description="MD5 checksum of the digital object content")
    hash: Optional[Union[str,List[str]]] = Field(default=None, description="Hash of the digital object content (if not MD5)")
    sha256: Optional[Union[str,List[str]]] = Field(default=None, description="SHA-256 checksum of the digital object content")
    fairscapeVersion: str = __version__

    # PROV-O fields (auto-populated)
    wasGeneratedBy: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasGeneratedBy")
    wasDerivedFrom: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasDerivedFrom")
    wasAttributedTo: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasAttributedTo")

    model_config = ConfigDict(extra="allow", populate_by_name=True)

=======
from pydantic import Field, ConfigDict, field_validator
from typing import Optional, List, Union

from fairscape_models.fairscape_base import IdentifierValue, Identifier
from fairscape_models._version import __version__

class DigitalObject(Identifier):
    """Base class for DigitalObject types (Dataset, Software, MLModel)"""
    guid: str = Field(alias="@id", pattern="^ark:[0-9]{5}/.+$")
    name: str
    metadataType: Optional[Union[List[str], str]] = Field(default=['prov:Entity', "https://w3id.org/EVI#DigitalObject"], alias="@type")
    author: Union[str, IdentifierValue, List[Union[str, IdentifierValue]]]
    description: str = Field(min_length=10)
    version: str = Field(default="0.1.0")
    datePublished: Optional[str] = Field(default=None)
    associatedPublication: Optional[Union[str, List[str]]] = Field(default=None)
    additionalDocumentation: Optional[str] = Field(default=None)
    contentUrl: Optional[Union[str, List[str]]] = Field(default=None)
    isPartOf: Optional[List[IdentifierValue]] = Field(default=[])
    usedByComputation: Optional[List[IdentifierValue]] = Field(default=[])
    md5: Optional[Union[str,List[str]]] = Field(default=None, description="MD5 checksum of the digital object content")
    hash: Optional[Union[str,List[str]]] = Field(default=None, description="Hash of the digital object content (if not MD5)")
    sha256: Optional[Union[str,List[str]]] = Field(default=None, description="SHA-256 checksum of the digital object content")
    fairscapeVersion: str = __version__

    # PROV-O fields (auto-populated)
    wasGeneratedBy: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasGeneratedBy")
    wasDerivedFrom: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasDerivedFrom")
    wasAttributedTo: Optional[List[Union[str, IdentifierValue]]] = Field(default=[], alias="prov:wasAttributedTo")

    model_config = ConfigDict(extra="allow", populate_by_name=True)

>>>>>>> db571f9 (merging into main)
#   TODO extract guids from all subfields