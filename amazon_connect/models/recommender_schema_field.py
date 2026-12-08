from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_type_amazon_connect_service_recommender_schemas_api import (
    ContentTypeAmazonConnectServiceRecommenderSchemasApiOrStr,
)
from .enums.feature_type_amazon_connect_service_recommender_schemas_api import (
    FeatureTypeAmazonConnectServiceRecommenderSchemasApiOrStr,
)


class RecommenderSchemaField(SdkBaseModel):
    target_field_name: str = Field(alias="TargetFieldName")
    """The name of the target field in the dataset, such as Location.City or Attributes.MealTime."""

    content_type: Optional[ContentTypeAmazonConnectServiceRecommenderSchemasApiOrStr] = Field(
        default=UNSET, alias="ContentType"
    )
    """The data type of the column value. Valid values are String and Number. The default value is String."""

    feature_type: Optional[FeatureTypeAmazonConnectServiceRecommenderSchemasApiOrStr] = Field(
        default=UNSET, alias="FeatureType"
    )
    """How the column is treated for model training. Valid values are CATEGORICAL and TEXTUAL."""


class RecommenderSchemaFieldDict(TypedDict):
    target_field_name: str
    content_type: NotRequired[ContentTypeAmazonConnectServiceRecommenderSchemasApiOrStr]
    feature_type: NotRequired[FeatureTypeAmazonConnectServiceRecommenderSchemasApiOrStr]
