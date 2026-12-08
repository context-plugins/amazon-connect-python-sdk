from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorAmazonConnectServiceExtractionDefinitionsApi(str, Enum):
    """The behavior type. USE_DEFAULT_VALUE returns the specified default value. OMIT excludes the field from the
    output."""

    USE_DEFAULT_VALUE = "USE_DEFAULT_VALUE"
    OMIT = "OMIT"

    __str__ = str.__str__


BehaviorAmazonConnectServiceExtractionDefinitionsApiOrStr: TypeAlias = Annotated[
    BehaviorAmazonConnectServiceExtractionDefinitionsApi | str,
    open_enum_validator(BehaviorAmazonConnectServiceExtractionDefinitionsApi),
]
