from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_batch_association_summary import FailedBatchAssociationSummary, FailedBatchAssociationSummaryDict
from .successful_batch_association_summary import (
    SuccessfulBatchAssociationSummary,
    SuccessfulBatchAssociationSummaryDict,
)


class DisassociateWorkspaceResponse(SdkBaseModel):
    successful_list: Optional[list[SuccessfulBatchAssociationSummary]] = Field(default=UNSET, alias="SuccessfulList")
    """A list of resources that were successfully disassociated from the workspace."""

    failed_list: Optional[list[FailedBatchAssociationSummary]] = Field(default=UNSET, alias="FailedList")
    """A list of resources that failed to be disassociated from the workspace, including error details."""


class DisassociateWorkspaceResponseDict(TypedDict):
    successful_list: NotRequired[list[SuccessfulBatchAssociationSummaryDict]]
    failed_list: NotRequired[list[FailedBatchAssociationSummaryDict]]
