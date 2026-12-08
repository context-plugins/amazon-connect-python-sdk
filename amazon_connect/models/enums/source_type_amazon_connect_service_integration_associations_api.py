from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeAmazonConnectServiceIntegrationAssociationsApi(str, Enum):
    """The name of the source."""

    SALESFORCE = "SALESFORCE"
    ZENDESK = "ZENDESK"
    CASES = "CASES"

    __str__ = str.__str__


SourceTypeAmazonConnectServiceIntegrationAssociationsApiOrStr: TypeAlias = Annotated[
    SourceTypeAmazonConnectServiceIntegrationAssociationsApi | str,
    open_enum_validator(SourceTypeAmazonConnectServiceIntegrationAssociationsApi),
]
