from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExternalInvocationConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enable external invocation."""


class ExternalInvocationConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
