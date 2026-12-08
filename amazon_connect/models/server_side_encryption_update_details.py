from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerSideEncryptionUpdateDetails(SdkBaseModel):
    old_kms_key_id: Optional[str] = Field(default=UNSET, alias="OldKmsKeyId")
    """The previous KMS key ID the domain was encrypted with, before ServerSideEncryptionConfiguration was updated to a
    new KMS key ID."""

    update_status: Optional[str] = Field(default=UNSET, alias="UpdateStatus")
    """Status of the server-side encryption update. During an update, if there is an issue with the domain's current or
    old KMS key ID, such as an inaccessible or disabled key, then the status is FAILED. In order to resolve this, the
    key needs to be made accessible, and then an UpdateDomain call with the existing server-side encryption
    configuration will re-attempt this update process."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Message explaining the current UpdateStatus. When the UpdateStatus is FAILED, this message explains the cause of
    the failure."""


class ServerSideEncryptionUpdateDetailsDict(TypedDict):
    old_kms_key_id: NotRequired[str]
    update_status: NotRequired[str]
    message: NotRequired[str]
