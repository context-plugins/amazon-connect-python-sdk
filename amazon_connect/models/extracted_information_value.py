from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .point_of_interest import PointOfInterest, PointOfInterestDict


class ExtractedInformationValue(SdkBaseModel):
    content: str = Field(alias="Content")
    """The text content of the extracted value."""

    points_of_interest: list[PointOfInterest] = Field(alias="PointsOfInterest")
    """The sections in the conversation that indicate where the extracted value was found."""


class ExtractedInformationValueDict(TypedDict):
    content: str
    points_of_interest: list[PointOfInterestDict]
