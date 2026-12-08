from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataIntegrationSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the DataIntegration."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the DataIntegration."""

    source_uri: Optional[str] = Field(default=UNSET, alias="SourceURI")
    """The URI of the data source."""


class DataIntegrationSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    source_uri: NotRequired[str]
