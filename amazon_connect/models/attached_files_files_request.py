from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_use_case_type_amazon_connect_service_operations_api import (
    FileUseCaseTypeAmazonConnectServiceOperationsApiOrStr,
)


class AttachedFilesFilesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    file_use_case_type: FileUseCaseTypeAmazonConnectServiceOperationsApiOrStr = Field(alias="FileUseCaseType")
    """The use case for the file. Only VOICE_RECORDING is supported."""

    file_source_uri: str = Field(alias="FileSourceUri")
    """The S3 URI of the file to be attached. Only S3 source URIs are supported."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class AttachedFilesFilesRequestDict(TypedDict):
    client_token: NotRequired[str]
    file_use_case_type: FileUseCaseTypeAmazonConnectServiceOperationsApiOrStr
    file_source_uri: str
    tags: NotRequired[dict[str, str]]
