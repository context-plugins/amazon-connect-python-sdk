from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ExtractionDefinitionSummary(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the extraction definition."""

    extraction_definition_id: str = Field(alias="ExtractionDefinitionId")
    """The identifier of the extraction definition."""

    extraction_definition_arn: str = Field(alias="ExtractionDefinitionArn")
    """The Amazon Resource Name (ARN) of the extraction definition."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp when the extraction definition was created."""

    last_updated_time: RFC3339DateTime = Field(alias="LastUpdatedTime")
    """The timestamp when the extraction definition was last updated."""

    last_updated_by: str = Field(alias="LastUpdatedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the extraction definition."""


class ExtractionDefinitionSummaryDict(TypedDict):
    name: str
    extraction_definition_id: str
    extraction_definition_arn: str
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
    last_updated_by: str
