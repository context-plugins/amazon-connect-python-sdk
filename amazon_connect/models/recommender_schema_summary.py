from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_recommender_schema_summary import StatusRecommenderSchemaSummaryOrStr


class RecommenderSchemaSummary(SdkBaseModel):
    recommender_schema_name: str = Field(alias="RecommenderSchemaName")
    """The name of the recommender schema."""

    fields: dict[str, Any] = Field(alias="Fields")
    """A map of dataset type to column definitions included in the schema."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp when the recommender schema was created."""

    status: StatusRecommenderSchemaSummaryOrStr = Field(alias="Status")
    """The current operational status of the recommender schema."""


class RecommenderSchemaSummaryDict(TypedDict):
    recommender_schema_name: str
    fields: dict[str, Any]
    created_at: RFC3339DateTime
    status: StatusRecommenderSchemaSummaryOrStr
