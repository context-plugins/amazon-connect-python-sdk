from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommenderConfig(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the Amazon Personalize domain that hosts the recommender."""

    recommender_name: str = Field(alias="RecommenderName")
    """The name of the recommender used to generate the recommendations."""

    context: Optional[dict[str, str]] = Field(default=UNSET, alias="Context")
    """A map of contextual key-value pairs supplied to the recommender to influence the recommendations returned."""


class RecommenderConfigDict(TypedDict):
    domain_name: str
    recommender_name: str
    context: NotRequired[dict[str, str]]
