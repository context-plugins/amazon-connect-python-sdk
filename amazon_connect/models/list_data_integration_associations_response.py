from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_integration_association_summary import (
    DataIntegrationAssociationSummary,
    DataIntegrationAssociationSummaryDict,
)


class ListDataIntegrationAssociationsResponse(SdkBaseModel):
    data_integration_associations: Optional[list[DataIntegrationAssociationSummary]] = Field(
        default=UNSET, alias="DataIntegrationAssociations"
    )
    """The Amazon Resource Name (ARN) and unique ID of the DataIntegration association."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListDataIntegrationAssociationsResponseDict(TypedDict):
    data_integration_associations: NotRequired[list[DataIntegrationAssociationSummaryDict]]
    next_token: NotRequired[str]
