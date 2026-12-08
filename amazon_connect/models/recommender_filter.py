from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommenderFilter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the recommender filter to apply."""

    values: Optional[dict[str, str]] = Field(default=UNSET, alias="Values")
    """The values to use when filtering recommendations. For each placeholder parameter in your filter expression,
    provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate
    multiple values for one parameter with a comma."""


class RecommenderFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[dict[str, str]]
