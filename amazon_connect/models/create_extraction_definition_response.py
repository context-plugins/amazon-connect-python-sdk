from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateExtractionDefinitionResponse(SdkBaseModel):
    extraction_definition_arn: str = Field(alias="ExtractionDefinitionArn")
    """The Amazon Resource Name (ARN) of the extraction definition."""

    extraction_definition_id: str = Field(alias="ExtractionDefinitionId")
    """The identifier of the extraction definition."""


class CreateExtractionDefinitionResponseDict(TypedDict):
    extraction_definition_arn: str
    extraction_definition_id: str
