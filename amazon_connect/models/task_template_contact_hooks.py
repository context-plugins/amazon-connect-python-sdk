from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskTemplateContactHooks(SdkBaseModel):
    wrap_up_flow_id: Optional[str] = Field(default=UNSET, alias="WrapUpFlowId")
    """The identifier of the flow module that runs when an agent attempts to disconnect from a task created by
    referencing this template. If no agent ever connects to the task, the flow module runs when the task is
    terminated."""


class TaskTemplateContactHooksDict(TypedDict):
    wrap_up_flow_id: NotRequired[str]
