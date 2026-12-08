from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_result import ErrorResult, ErrorResultDict


class BatchDisassociateAnalyticsDataSetResponse(SdkBaseModel):
    deleted: Optional[list[str]] = Field(default=UNSET, alias="Deleted")
    """An array of successfully disassociated dataset identifiers."""

    errors: Optional[list[ErrorResult]] = Field(default=UNSET, alias="Errors")
    """A list of errors for any datasets not successfully removed."""


class BatchDisassociateAnalyticsDataSetResponseDict(TypedDict):
    deleted: NotRequired[list[str]]
    errors: NotRequired[list[ErrorResultDict]]
