from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventTrigger(SdkBaseModel):
    customer_profiles_domain_arn: Optional[str] = Field(default=UNSET, alias="customerProfilesDomainArn")


class EventTriggerDict(TypedDict):
    customer_profiles_domain_arn: NotRequired[str]
