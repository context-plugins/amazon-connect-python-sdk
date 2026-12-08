from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_data_table_value_failure_result import (
    BatchUpdateDataTableValueFailureResult,
    BatchUpdateDataTableValueFailureResultDict,
)
from .batch_update_data_table_value_success_result import (
    BatchUpdateDataTableValueSuccessResult,
    BatchUpdateDataTableValueSuccessResultDict,
)


class BatchUpdateDataTableValueResponse(SdkBaseModel):
    successful: list[BatchUpdateDataTableValueSuccessResult] = Field(alias="Successful")
    """A list of successfully updated values with their new lock versions and identifiers."""

    failed: list[BatchUpdateDataTableValueFailureResult] = Field(alias="Failed")
    """A list of values that failed to be updated with error messages explaining the failure reason."""


class BatchUpdateDataTableValueResponseDict(TypedDict):
    successful: list[BatchUpdateDataTableValueSuccessResultDict]
    failed: list[BatchUpdateDataTableValueFailureResultDict]
