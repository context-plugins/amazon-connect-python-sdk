from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactUpdateParticipantAuthenticationRequest(SdkBaseModel):
    state: str = Field(alias="State")
    """The state query parameter that was provided by Cognito in the redirectUri. This will also match the state
    parameter provided in the AuthenticationUrl from the GetAuthenticationUrl response."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The code query parameter provided by Cognito in the redirectUri."""

    error: Optional[str] = Field(default=UNSET, alias="Error")
    """The error query parameter provided by Cognito in the redirectUri."""

    error_description: Optional[str] = Field(default=UNSET, alias="ErrorDescription")
    """The error_description parameter provided by Cognito in the redirectUri."""


class ContactUpdateParticipantAuthenticationRequestDict(TypedDict):
    state: str
    instance_id: str
    code: NotRequired[str]
    error: NotRequired[str]
    error_description: NotRequired[str]
