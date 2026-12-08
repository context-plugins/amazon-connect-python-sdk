from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactTaskTemplateRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    task_template_id: str = Field(alias="TaskTemplateId")
    """A unique identifier for the task template. For more information about task templates, see Task templates in the
    Connect Customer Administrator Guide."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""


class ContactTaskTemplateRequestDict(TypedDict):
    instance_id: str
    task_template_id: str
    contact_id: str
