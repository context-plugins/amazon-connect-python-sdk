from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_data_table_value_failure_result import (
    BatchDeleteDataTableValueFailureResult,
    BatchDeleteDataTableValueFailureResultDict,
)
from .batch_delete_data_table_value_success_result import (
    BatchDeleteDataTableValueSuccessResult,
    BatchDeleteDataTableValueSuccessResultDict,
)


class BatchDeleteDataTableValueResponse(SdkBaseModel):
    successful: list[BatchDeleteDataTableValueSuccessResult] = Field(alias="Successful")
    """A list of successfully deleted values with their identifiers and updated lock versions."""

    failed: list[BatchDeleteDataTableValueFailureResult] = Field(alias="Failed")
    """A list of values that failed to be deleted with error messages explaining the failure reason."""


class BatchDeleteDataTableValueResponseDict(TypedDict):
    successful: list[BatchDeleteDataTableValueSuccessResultDict]
    failed: list[BatchDeleteDataTableValueFailureResultDict]
