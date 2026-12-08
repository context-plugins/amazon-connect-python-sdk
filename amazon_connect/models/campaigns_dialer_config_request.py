from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dialer_config import DialerConfig, DialerConfigDict


class CampaignsDialerConfigRequest(SdkBaseModel):
    dialer_config: DialerConfig = Field(alias="dialerConfig")
    """Exactly one member is set."""


class CampaignsDialerConfigRequestDict(TypedDict):
    dialer_config: DialerConfigDict
