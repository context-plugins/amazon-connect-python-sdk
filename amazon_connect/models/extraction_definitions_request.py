from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_configuration import ExtractionConfiguration, ExtractionConfigurationDict
from .extraction_definition_display import ExtractionDefinitionDisplay, ExtractionDefinitionDisplayDict


class ExtractionDefinitionsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field."""

    name: str = Field(alias="Name")
    """A unique name of the extraction definition."""

    extraction_configuration: ExtractionConfiguration = Field(alias="ExtractionConfiguration")
    display: Optional[ExtractionDefinitionDisplay] = Field(default=UNSET, alias="Display")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ExtractionDefinitionsRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    extraction_configuration: ExtractionConfigurationDict
    display: NotRequired[ExtractionDefinitionDisplayDict]
    tags: NotRequired[dict[str, str]]
