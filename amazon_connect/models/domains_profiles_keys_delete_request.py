from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsProfilesKeysDeleteRequest(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The unique identifier of a customer profile."""

    key_name: str = Field(alias="KeyName")
    """A searchable identifier of a customer profile."""

    values: list[str] = Field(alias="Values")
    """A list of key values."""


class DomainsProfilesKeysDeleteRequestDict(TypedDict):
    profile_id: str
    key_name: str
    values: list[str]
