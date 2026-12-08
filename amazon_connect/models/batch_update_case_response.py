from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_case_error_entry import BatchUpdateCaseErrorEntry, BatchUpdateCaseErrorEntryDict
from .batch_update_case_success_entry import BatchUpdateCaseSuccessEntry, BatchUpdateCaseSuccessEntryDict


class BatchUpdateCaseResponse(SdkBaseModel):
    successful_cases: list[BatchUpdateCaseSuccessEntry] = Field(alias="successfulCases")
    """The list of cases that were successfully updated."""

    failed_cases: list[BatchUpdateCaseErrorEntry] = Field(alias="failedCases")
    """The list of cases that were not updated. Each entry includes an error code and message. Possible error codes
    include: CASE_NOT_FOUND - No case exists with the specified case ID. VALIDATION_ERROR - The request contains invalid
    input. CONFLICT - Another operation is in progress on the case, such as a concurrent update or a merge of the case
    into another case. THROTTLED - The request rate exceeded the allowed limit. ACCESS_DENIED - The caller lacks
    permission to perform the operation. SERVICE_QUOTA_EXCEEDED - The request exceeded a service quota. DOMAIN_NOT_FOUND
    - The case domain was deleted whi"""


class BatchUpdateCaseResponseDict(TypedDict):
    successful_cases: list[BatchUpdateCaseSuccessEntryDict]
    failed_cases: list[BatchUpdateCaseErrorEntryDict]
