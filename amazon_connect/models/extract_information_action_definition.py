from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rules_extraction_definition_identifier import (
    RulesExtractionDefinitionIdentifier,
    RulesExtractionDefinitionIdentifierDict,
)


class ExtractInformationActionDefinition(SdkBaseModel):
    rules_extraction_definitions: list[RulesExtractionDefinitionIdentifier] = Field(alias="RulesExtractionDefinitions")
    """The list of extraction definition identifiers that specify what data to extract."""


class ExtractInformationActionDefinitionDict(TypedDict):
    rules_extraction_definitions: list[RulesExtractionDefinitionIdentifierDict]
