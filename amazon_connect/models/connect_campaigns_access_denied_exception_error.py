from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsAccessDeniedExceptionError(SdkBaseModel):
    message: str
    x_amz_error_type: Optional[str] = Field(default=UNSET, alias="xAmzErrorType")


class ConnectCampaignsAccessDeniedExceptionErrorDict(TypedDict):
    message: str
    x_amz_error_type: NotRequired[str]
