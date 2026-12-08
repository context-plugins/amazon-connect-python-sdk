from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_state import ContactStateOrStr


class ContactFilter(SdkBaseModel):
    contact_states: Optional[list[ContactStateOrStr]] = Field(default=UNSET, alias="ContactStates")
    """A list of up to 9 contact states."""


class ContactFilterDict(TypedDict):
    contact_states: NotRequired[list[ContactStateOrStr]]
