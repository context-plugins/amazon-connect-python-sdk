from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdentityInfo(SdkBaseModel):
    first_name: Optional[str] = Field(default=UNSET, alias="FirstName")
    """The first name. This is required if you are using Connect Customer or SAML for identity management. Inputs must
    be in Unicode Normalization Form C (NFC). Text containing characters in a non-NFC form (for example, decomposed
    characters or combining marks) are not accepted."""

    last_name: Optional[str] = Field(default=UNSET, alias="LastName")
    """The last name. This is required if you are using Connect Customer or SAML for identity management. Inputs must be
    in Unicode Normalization Form C (NFC). Text containing characters in a non-NFC form (for example, decomposed
    characters or combining marks) are not accepted."""

    email: Optional[str] = Field(default=UNSET, alias="Email")
    """The email address. If you are using SAML for identity management and include this parameter, an error is
    returned."""

    secondary_email: Optional[str] = Field(default=UNSET, alias="SecondaryEmail")
    r"""The user's secondary email address. If you provide a secondary email, the user receives email notifications -
    other than password reset notifications - to this email address instead of to their primary email address. Pattern:
    (?=^.{0,265}$)[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,63}"""

    mobile: Optional[str] = Field(default=UNSET, alias="Mobile")
    """The user's mobile number."""


class UserIdentityInfoDict(TypedDict):
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    secondary_email: NotRequired[str]
    mobile: NotRequired[str]
