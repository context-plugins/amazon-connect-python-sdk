from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.cap_type import CapTypeOrStr


class DiversityColumn(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the item catalog column on which to apply the diversity cap. The column must be defined in the
    recommender schema."""

    cap_type: CapTypeOrStr = Field(alias="CapType")
    """The type of diversity cap to apply. Valid values are PERCENTAGE (interpret Target as a percentage of returned
    items) and VALUE (interpret Target as an absolute count)."""

    target: str = Field(alias="Target")
    """The diversity cap target. Either an integer literal (for example, "25") or a placeholder expression of the form
    $name whose value is supplied at inference time through GetProfileRecommendations."""


class DiversityColumnDict(TypedDict):
    name: str
    cap_type: CapTypeOrStr
    target: str
