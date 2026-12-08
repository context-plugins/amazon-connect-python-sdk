from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.use_case_type import UseCaseTypeOrStr


class InstanceIntegrationAssociationsUseCasesRequest(SdkBaseModel):
    use_case_type: UseCaseTypeOrStr = Field(alias="UseCaseType")
    """The type of use case to associate to the integration association. Each integration association can have only one
    of each use case type."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class InstanceIntegrationAssociationsUseCasesRequestDict(TypedDict):
    use_case_type: UseCaseTypeOrStr
    tags: NotRequired[dict[str, str]]
