from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_entry_point_parameters import ChatEntryPointParameters, ChatEntryPointParametersDict
from .enums.type_test_case_entry_point import TypeTestCaseEntryPointOrStr
from .voice_call_entry_point_parameters import VoiceCallEntryPointParameters, VoiceCallEntryPointParametersDict


class TestCaseEntryPoint(SdkBaseModel):
    type_: Optional[TypeTestCaseEntryPointOrStr] = Field(default=UNSET, alias="Type")
    """The type of entry point."""

    voice_call_entry_point_parameters: Optional[VoiceCallEntryPointParameters] = Field(
        default=UNSET, alias="VoiceCallEntryPointParameters"
    )
    chat_entry_point_parameters: Optional[ChatEntryPointParameters] = Field(
        default=UNSET, alias="ChatEntryPointParameters"
    )


class TestCaseEntryPointDict(TypedDict):
    type_: NotRequired[TypeTestCaseEntryPointOrStr]
    voice_call_entry_point_parameters: NotRequired[VoiceCallEntryPointParametersDict]
    chat_entry_point_parameters: NotRequired[ChatEntryPointParametersDict]
