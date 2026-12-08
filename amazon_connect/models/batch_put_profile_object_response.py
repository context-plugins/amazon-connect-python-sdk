from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_put_profile_object_error_item import BatchPutProfileObjectErrorItem, BatchPutProfileObjectErrorItemDict
from .batch_put_profile_object_response_item import (
    BatchPutProfileObjectResponseItem,
    BatchPutProfileObjectResponseItemDict,
)


class BatchPutProfileObjectResponse(SdkBaseModel):
    successful: Optional[list[BatchPutProfileObjectResponseItem]] = Field(default=UNSET, alias="Successful")
    """A list of items that were successfully added to the domain."""

    failed: Optional[list[BatchPutProfileObjectErrorItem]] = Field(default=UNSET, alias="Failed")
    """A list of items that failed to be added to the domain."""


class BatchPutProfileObjectResponseDict(TypedDict):
    successful: NotRequired[list[BatchPutProfileObjectResponseItemDict]]
    failed: NotRequired[list[BatchPutProfileObjectErrorItemDict]]
