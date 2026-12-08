from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AliasConfiguration(SdkBaseModel):
    email_address_id: str = Field(alias="EmailAddressId")
    """The email address ID."""


class AliasConfigurationDict(TypedDict):
    email_address_id: str
