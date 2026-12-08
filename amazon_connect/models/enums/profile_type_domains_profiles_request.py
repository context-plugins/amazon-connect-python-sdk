from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfileTypeDomainsProfilesRequest(str, Enum):
    """Determines the type of the profile."""

    ACCOUNT_PROFILE = "ACCOUNT_PROFILE"
    PROFILE = "PROFILE"

    __str__ = str.__str__


ProfileTypeDomainsProfilesRequestOrStr: TypeAlias = Annotated[
    ProfileTypeDomainsProfilesRequest | str, open_enum_validator(ProfileTypeDomainsProfilesRequest)
]
