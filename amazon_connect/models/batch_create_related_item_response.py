from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_create_related_item_error_entry import (
    BatchCreateRelatedItemErrorEntry,
    BatchCreateRelatedItemErrorEntryDict,
)
from .batch_create_related_item_success_entry import (
    BatchCreateRelatedItemSuccessEntry,
    BatchCreateRelatedItemSuccessEntryDict,
)


class BatchCreateRelatedItemResponse(SdkBaseModel):
    successful_items: list[BatchCreateRelatedItemSuccessEntry] = Field(alias="successfulItems")
    """The list of related items that were successfully created and associated with their cases."""

    failed_items: list[BatchCreateRelatedItemErrorEntry] = Field(alias="failedItems")
    """The list of related items that were not created. Each entry includes an error code and message. Possible error
    codes include: CASE_NOT_FOUND - No case exists with the specified case ID. VALIDATION_ERROR - The request contains
    invalid input. CONFLICT - Another operation is in progress on the case, such as a concurrent update or a merge of
    the case into another case. THROTTLED - The request rate exceeded the allowed limit. ACCESS_DENIED - The caller
    lacks permission to perform the operation. SERVICE_QUOTA_EXCEEDED - The request exceeded a service quota.
    DOMAIN_NOT_FOUND - The case domain was del"""


class BatchCreateRelatedItemResponseDict(TypedDict):
    successful_items: list[BatchCreateRelatedItemSuccessEntryDict]
    failed_items: list[BatchCreateRelatedItemErrorEntryDict]
