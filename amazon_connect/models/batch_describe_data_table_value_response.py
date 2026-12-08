from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_describe_data_table_value_failure_result import (
    BatchDescribeDataTableValueFailureResult,
    BatchDescribeDataTableValueFailureResultDict,
)
from .batch_describe_data_table_value_success_result import (
    BatchDescribeDataTableValueSuccessResult,
    BatchDescribeDataTableValueSuccessResultDict,
)


class BatchDescribeDataTableValueResponse(SdkBaseModel):
    successful: list[BatchDescribeDataTableValueSuccessResult] = Field(alias="Successful")
    """A list of successfully retrieved values with their data, metadata, and lock version information."""

    failed: list[BatchDescribeDataTableValueFailureResult] = Field(alias="Failed")
    """A list of values that failed to be retrieved with error messages explaining the failure reason."""


class BatchDescribeDataTableValueResponseDict(TypedDict):
    successful: list[BatchDescribeDataTableValueSuccessResultDict]
    failed: list[BatchDescribeDataTableValueFailureResultDict]
