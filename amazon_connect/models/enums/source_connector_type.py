from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceConnectorType(str, Enum):
    """Specifies the source connector type, such as Salesforce, ServiceNow, and Marketo. Indicates source of
    ingestion."""

    SALESFORCE = "Salesforce"
    MARKETO = "Marketo"
    ZENDESK = "Zendesk"
    SERVICENOW = "Servicenow"
    S3 = "S3"

    __str__ = str.__str__


SourceConnectorTypeOrStr: TypeAlias = Annotated[SourceConnectorType | str, open_enum_validator(SourceConnectorType)]
