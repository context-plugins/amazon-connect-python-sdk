from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainsRecommenderFiltersRequest(SdkBaseModel):
    recommender_filter_expression: str = Field(alias="RecommenderFilterExpression")
    """The filter expression that defines which items to include or exclude from recommendations."""

    recommender_schema_name: Optional[str] = Field(default=UNSET, alias="RecommenderSchemaName")
    """The name of the recommender schema to use for this recommender filter. If not specified, the default schema is
    used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the recommender filter."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsRecommenderFiltersRequestDict(TypedDict):
    recommender_filter_expression: str
    recommender_schema_name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
