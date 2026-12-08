from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetUploadJobPathResponse(SdkBaseModel):
    url: str = Field(alias="Url")
    """The pre-signed S3 URL for uploading the CSV file associated with the upload job."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The plaintext data key used to encrypt the upload file. To persist to the pre-signed url, use the client token
    and MD5 client token as header. The required headers are as follows: x-amz-server-side-encryption-customer-key:
    Client Token x-amz-server-side-encryption-customer-key-MD5: MD5 Client Token
    x-amz-server-side-encryption-customer-algorithm: AES256"""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The expiry timestamp for the pre-signed URL, after which the URL will no longer be valid."""


class GetUploadJobPathResponseDict(TypedDict):
    url: str
    client_token: NotRequired[str]
    valid_until: NotRequired[RFC3339DateTime]
