from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceTypeInstanceIntegrationAssociationsRequest(str, Enum):
    """The type of the data source. This field is only required for the EVENT integration type."""

    SALESFORCE = "SALESFORCE"
    ZENDESK = "ZENDESK"
    CASES = "CASES"

    __str__ = str.__str__


SourceTypeInstanceIntegrationAssociationsRequestOrStr: TypeAlias = Annotated[
    SourceTypeInstanceIntegrationAssociationsRequest | str,
    open_enum_validator(SourceTypeInstanceIntegrationAssociationsRequest),
]
