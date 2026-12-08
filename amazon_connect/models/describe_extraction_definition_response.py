from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .extraction_definition import ExtractionDefinition, ExtractionDefinitionDict


class DescribeExtractionDefinitionResponse(SdkBaseModel):
    extraction_definition: ExtractionDefinition = Field(alias="ExtractionDefinition")


class DescribeExtractionDefinitionResponseDict(TypedDict):
    extraction_definition: ExtractionDefinitionDict
