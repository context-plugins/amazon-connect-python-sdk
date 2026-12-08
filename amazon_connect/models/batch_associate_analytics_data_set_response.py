from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_data_association_result import AnalyticsDataAssociationResult, AnalyticsDataAssociationResultDict
from .error_result import ErrorResult, ErrorResultDict


class BatchAssociateAnalyticsDataSetResponse(SdkBaseModel):
    created: Optional[list[AnalyticsDataAssociationResult]] = Field(default=UNSET, alias="Created")
    """Information about associations that are successfully created: DataSetId, TargetAccountId, ResourceShareId,
    ResourceShareArn."""

    errors: Optional[list[ErrorResult]] = Field(default=UNSET, alias="Errors")
    """A list of errors for datasets that aren't successfully associated with the target account."""


class BatchAssociateAnalyticsDataSetResponseDict(TypedDict):
    created: NotRequired[list[AnalyticsDataAssociationResultDict]]
    errors: NotRequired[list[ErrorResultDict]]
