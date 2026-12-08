from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RulesExtractionDefinitionIdentifier(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """The identifier of the extraction definition."""


class RulesExtractionDefinitionIdentifierDict(TypedDict):
    identifier: str
