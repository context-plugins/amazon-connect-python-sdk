from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EncryptionConfig(SdkBaseModel):
    encryption_type: Literal["KMS"] = Field(default="KMS", alias="EncryptionType")
    """The type of encryption."""

    key_id: str = Field(alias="KeyId")
    """The full ARN of the encryption key. Be sure to provide the full ARN of the encryption key, not just the ID.
    Connect Customer supports only KMS keys with the default key spec of SYMMETRIC_DEFAULT ."""


class EncryptionConfigDict(TypedDict):
    encryption_type: Literal["KMS"]
    key_id: str
