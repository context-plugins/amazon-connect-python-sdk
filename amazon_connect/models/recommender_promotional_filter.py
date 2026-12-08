from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommenderPromotionalFilter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the recommender filter to use for the promotion."""

    values: Optional[dict[str, str]] = Field(default=UNSET, alias="Values")
    """The values to use when promoting items. For each placeholder parameter in your promotion's filter expression,
    provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate
    multiple values for one parameter with a comma."""

    promotion_name: Optional[str] = Field(default=UNSET, alias="PromotionName")
    """The name of the promotion."""

    percent_promoted_items: Optional[int] = Field(default=UNSET, alias="PercentPromotedItems")
    """The percentage of recommended items to apply the promotion to."""


class RecommenderPromotionalFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[dict[str, str]]
    promotion_name: NotRequired[str]
    percent_promoted_items: NotRequired[int]
