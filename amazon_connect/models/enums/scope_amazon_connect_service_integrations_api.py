from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeAmazonConnectServiceIntegrationsApi(str, Enum):
    """Specifies whether the integration applies to profile level data (associated with profiles) or domain level data
    (not associated with any specific profile). The default value is PROFILE."""

    PROFILE = "PROFILE"
    DOMAIN = "DOMAIN"

    __str__ = str.__str__


ScopeAmazonConnectServiceIntegrationsApiOrStr: TypeAlias = Annotated[
    ScopeAmazonConnectServiceIntegrationsApi | str, open_enum_validator(ScopeAmazonConnectServiceIntegrationsApi)
]
