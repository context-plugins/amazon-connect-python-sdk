from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommender_schema_summary import RecommenderSchemaSummary, RecommenderSchemaSummaryDict


class ListRecommenderSchemasResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to retrieve the next page of results. Null if there are no more results to retrieve."""

    recommender_schemas: Optional[list[RecommenderSchemaSummary]] = Field(default=UNSET, alias="RecommenderSchemas")
    """A list of recommender schemas and their properties in the specified domain."""


class ListRecommenderSchemasResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommender_schemas: NotRequired[list[RecommenderSchemaSummaryDict]]
