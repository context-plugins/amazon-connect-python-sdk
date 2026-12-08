from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attached_files_configuration_summary import (
    AttachedFilesConfigurationSummary,
    AttachedFilesConfigurationSummaryDict,
)


class ListAttachedFilesConfigurationsResponse(SdkBaseModel):
    attached_files_configurations: Optional[list[AttachedFilesConfigurationSummary]] = Field(
        default=UNSET, alias="AttachedFilesConfigurations"
    )
    """Information about the attached files configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListAttachedFilesConfigurationsResponseDict(TypedDict):
    attached_files_configurations: NotRequired[list[AttachedFilesConfigurationSummaryDict]]
    next_token: NotRequired[str]
