from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ApproximateDriftedResourceCount(SdkBaseModel):
    region: str = Field(alias="Region")
    """The Amazon Web Services Region that the count applies to."""

    count: int = Field(alias="Count")
    """The approximate number of resources of the requested type that are not yet in sync in the Region. A value of zero
    means the resources are in sync."""

    timestamp: RFC3339DateTime = Field(alias="Timestamp")
    """The time, in Unix epoch time, when the count was last calculated."""


class ApproximateDriftedResourceCountDict(TypedDict):
    region: str
    count: int
    timestamp: RFC3339DateTime
