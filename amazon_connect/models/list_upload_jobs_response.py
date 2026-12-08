from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .upload_job_item import UploadJobItem, UploadJobItemDict


class ListUploadJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to use to retrieve the next page of results."""

    items: Optional[list[UploadJobItem]] = Field(default=UNSET, alias="Items")
    """The list of upload jobs for the specified domain."""


class ListUploadJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    items: NotRequired[list[UploadJobItemDict]]
