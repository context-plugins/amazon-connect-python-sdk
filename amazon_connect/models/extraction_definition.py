from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .extraction_configuration import ExtractionConfiguration, ExtractionConfigurationDict
from .extraction_definition_display import ExtractionDefinitionDisplay, ExtractionDefinitionDisplayDict


class ExtractionDefinition(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the extraction definition."""

    extraction_definition_id: str = Field(alias="ExtractionDefinitionId")
    """The identifier of the extraction definition."""

    extraction_definition_arn: str = Field(alias="ExtractionDefinitionArn")
    """The Amazon Resource Name (ARN) of the extraction definition."""

    extraction_configuration: ExtractionConfiguration = Field(alias="ExtractionConfiguration")
    display: Optional[ExtractionDefinitionDisplay] = Field(default=UNSET, alias="Display")
    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp when the extraction definition was created."""

    last_updated_time: RFC3339DateTime = Field(alias="LastUpdatedTime")
    """The timestamp when the extraction definition was last updated."""

    last_updated_by: str = Field(alias="LastUpdatedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the extraction definition."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ExtractionDefinitionDict(TypedDict):
    name: str
    extraction_definition_id: str
    extraction_definition_arn: str
    extraction_configuration: ExtractionConfigurationDict
    display: NotRequired[ExtractionDefinitionDisplayDict]
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
    last_updated_by: str
    tags: NotRequired[dict[str, str]]
