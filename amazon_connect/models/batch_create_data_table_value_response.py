from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_create_data_table_value_failure_result import (
    BatchCreateDataTableValueFailureResult,
    BatchCreateDataTableValueFailureResultDict,
)
from .batch_create_data_table_value_success_result import (
    BatchCreateDataTableValueSuccessResult,
    BatchCreateDataTableValueSuccessResultDict,
)


class BatchCreateDataTableValueResponse(SdkBaseModel):
    successful: list[BatchCreateDataTableValueSuccessResult] = Field(alias="Successful")
    """A list of successfully created values with their identifiers and lock versions."""

    failed: list[BatchCreateDataTableValueFailureResult] = Field(alias="Failed")
    """A list of values that failed to be created with error messages explaining the failure reason."""


class BatchCreateDataTableValueResponseDict(TypedDict):
    successful: list[BatchCreateDataTableValueSuccessResultDict]
    failed: list[BatchCreateDataTableValueFailureResultDict]
