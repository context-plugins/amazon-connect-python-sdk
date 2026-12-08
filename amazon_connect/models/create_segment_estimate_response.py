from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSegmentEstimateResponse(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The unique name of the domain."""

    estimate_id: Optional[str] = Field(default=UNSET, alias="EstimateId")
    """A unique identifier for the resource. The value can be passed to GetSegmentEstimate to retrieve the result of
    segment estimate status."""

    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """The status code for the response."""


class CreateSegmentEstimateResponseDict(TypedDict):
    domain_name: NotRequired[str]
    estimate_id: NotRequired[str]
    status_code: NotRequired[int]
