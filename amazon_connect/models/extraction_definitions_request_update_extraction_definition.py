from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_configuration import ExtractionConfiguration, ExtractionConfigurationDict
from .extraction_definition_display import ExtractionDefinitionDisplay, ExtractionDefinitionDisplayDict


class ExtractionDefinitionsRequestUpdateExtractionDefinition(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field."""

    name: str = Field(alias="Name")
    """The name of the extraction definition."""

    extraction_configuration: ExtractionConfiguration = Field(alias="ExtractionConfiguration")
    display: Optional[ExtractionDefinitionDisplay] = Field(default=UNSET, alias="Display")


class ExtractionDefinitionsRequestUpdateExtractionDefinitionDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    extraction_configuration: ExtractionConfigurationDict
    display: NotRequired[ExtractionDefinitionDisplayDict]
