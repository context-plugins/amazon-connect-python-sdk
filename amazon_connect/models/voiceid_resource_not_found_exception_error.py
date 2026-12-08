from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VoiceidResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource which cannot not be found. Possible types are BATCH_JOB, COMPLIANCE_CONSENT, DOMAIN,
    FRAUDSTER, SESSION and SPEAKER."""


class VoiceidResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_type: NotRequired[str]
