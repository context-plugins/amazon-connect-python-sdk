from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_recommender_schemas_api import (
    StatusAmazonConnectServiceRecommenderSchemasApiOrStr,
)


class CreateRecommenderSchemaResponse(SdkBaseModel):
    recommender_schema_arn: str = Field(alias="RecommenderSchemaArn")
    """The Amazon Resource Name (ARN) of the recommender schema."""

    recommender_schema_name: str = Field(alias="RecommenderSchemaName")
    """The name of the recommender schema."""

    fields: dict[str, Any] = Field(alias="Fields")
    """A map of dataset type to column definitions included in the schema."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the recommender schema was created."""

    status: StatusAmazonConnectServiceRecommenderSchemasApiOrStr = Field(alias="Status")
    """The status of the recommender schema."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateRecommenderSchemaResponseDict(TypedDict):
    recommender_schema_arn: str
    recommender_schema_name: str
    fields: dict[str, Any]
    created_at: RFC3339DateTime
    status: StatusAmazonConnectServiceRecommenderSchemasApiOrStr
    tags: NotRequired[dict[str, str]]
