from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAmazonConnectServiceMetricsApi(str, Enum):
    """The type of resource."""

    CONTACT = "CONTACT"
    CONTACT_FLOW = "CONTACT_FLOW"
    INSTANCE = "INSTANCE"
    PARTICIPANT = "PARTICIPANT"
    HIERARCHY_LEVEL = "HIERARCHY_LEVEL"
    HIERARCHY_GROUP = "HIERARCHY_GROUP"
    USER = "USER"
    PHONE_NUMBER = "PHONE_NUMBER"

    __str__ = str.__str__


ResourceTypeAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    ResourceTypeAmazonConnectServiceMetricsApi | str, open_enum_validator(ResourceTypeAmazonConnectServiceMetricsApi)
]
