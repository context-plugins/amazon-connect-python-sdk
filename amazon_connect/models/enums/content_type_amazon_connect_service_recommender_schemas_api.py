from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentTypeAmazonConnectServiceRecommenderSchemasApi(str, Enum):
    """The data type of the column value. Valid values are String and Number. The default value is String."""

    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


ContentTypeAmazonConnectServiceRecommenderSchemasApiOrStr: TypeAlias = Annotated[
    ContentTypeAmazonConnectServiceRecommenderSchemasApi | str,
    open_enum_validator(ContentTypeAmazonConnectServiceRecommenderSchemasApi),
]
