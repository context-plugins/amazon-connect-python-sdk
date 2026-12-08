from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_recommender_schemas_api import (
    StatusAmazonConnectServiceRecommenderSchemasApiOrStr,
)


class GetRecommenderSchemaResponse(SdkBaseModel):
    recommender_schema_name: str = Field(alias="RecommenderSchemaName")
    """The name of the recommender schema."""

    fields: dict[str, Any] = Field(alias="Fields")
    """A map of dataset type to column definitions included in the schema."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the recommender schema was created."""

    status: StatusAmazonConnectServiceRecommenderSchemasApiOrStr = Field(alias="Status")
    """The status of the recommender schema."""


class GetRecommenderSchemaResponseDict(TypedDict):
    recommender_schema_name: str
    fields: dict[str, Any]
    created_at: RFC3339DateTime
    status: StatusAmazonConnectServiceRecommenderSchemasApiOrStr
