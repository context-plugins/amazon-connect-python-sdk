from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeatureTypeAmazonConnectServiceRecommenderSchemasApi(str, Enum):
    """How the column is treated for model training. Valid values are CATEGORICAL and TEXTUAL."""

    TEXTUAL = "TEXTUAL"
    CATEGORICAL = "CATEGORICAL"

    __str__ = str.__str__


FeatureTypeAmazonConnectServiceRecommenderSchemasApiOrStr: TypeAlias = Annotated[
    FeatureTypeAmazonConnectServiceRecommenderSchemasApi | str,
    open_enum_validator(FeatureTypeAmazonConnectServiceRecommenderSchemasApi),
]
