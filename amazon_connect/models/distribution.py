from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Distribution(SdkBaseModel):
    region: str = Field(alias="Region")
    """The Amazon Web Services Region where the traffic is distributed."""

    percentage: int = Field(alias="Percentage")
    """The percentage of the traffic that is distributed, in increments of 10."""


class DistributionDict(TypedDict):
    region: str
    percentage: int
