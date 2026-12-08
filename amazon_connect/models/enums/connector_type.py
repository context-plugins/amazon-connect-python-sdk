from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorType(str, Enum):
    """The type of connector, such as Salesforce, Marketo, and so on."""

    SALESFORCE = "Salesforce"
    MARKETO = "Marketo"
    ZENDESK = "Zendesk"
    SERVICENOW = "Servicenow"
    S3 = "S3"

    __str__ = str.__str__


ConnectorTypeOrStr: TypeAlias = Annotated[ConnectorType | str, open_enum_validator(ConnectorType)]
