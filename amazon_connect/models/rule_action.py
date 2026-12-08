from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assign_sla_action_definition import AssignSlaActionDefinition, AssignSlaActionDefinitionDict
from .create_case_action_definition import CreateCaseActionDefinition, CreateCaseActionDefinitionDict
from .enums.action_type_rule_action import ActionTypeRuleActionOrStr
from .event_bridge_action_definition import EventBridgeActionDefinition, EventBridgeActionDefinitionDict
from .extract_information_action_definition import (
    ExtractInformationActionDefinition,
    ExtractInformationActionDefinitionDict,
)
from .send_in_app_notification_action_definition import (
    SendInAppNotificationActionDefinition,
    SendInAppNotificationActionDefinitionDict,
)
from .send_notification_action_definition import SendNotificationActionDefinition, SendNotificationActionDefinitionDict
from .submit_auto_evaluation_action_definition import (
    SubmitAutoEvaluationActionDefinition,
    SubmitAutoEvaluationActionDefinitionDict,
)
from .task_action_definition import TaskActionDefinition, TaskActionDefinitionDict
from .update_case_action_definition import UpdateCaseActionDefinition, UpdateCaseActionDefinitionDict


class RuleAction(SdkBaseModel):
    action_type: ActionTypeRuleActionOrStr = Field(alias="ActionType")
    """The type of action that creates a rule."""

    task_action: Optional[TaskActionDefinition] = Field(default=UNSET, alias="TaskAction")
    event_bridge_action: Optional[EventBridgeActionDefinition] = Field(default=UNSET, alias="EventBridgeAction")
    assign_contact_category_action: Optional[dict[str, Any]] = Field(default=UNSET, alias="AssignContactCategoryAction")
    send_notification_action: Optional[SendNotificationActionDefinition] = Field(
        default=UNSET, alias="SendNotificationAction"
    )
    create_case_action: Optional[CreateCaseActionDefinition] = Field(default=UNSET, alias="CreateCaseAction")
    update_case_action: Optional[UpdateCaseActionDefinition] = Field(default=UNSET, alias="UpdateCaseAction")
    assign_sla_action: Optional[AssignSlaActionDefinition] = Field(default=UNSET, alias="AssignSlaAction")
    end_associated_tasks_action: Optional[dict[str, Any]] = Field(default=UNSET, alias="EndAssociatedTasksAction")
    end_associated_emails_action: Optional[dict[str, Any]] = Field(default=UNSET, alias="EndAssociatedEmailsAction")
    submit_auto_evaluation_action: Optional[SubmitAutoEvaluationActionDefinition] = Field(
        default=UNSET, alias="SubmitAutoEvaluationAction"
    )
    extract_information_action: Optional[ExtractInformationActionDefinition] = Field(
        default=UNSET, alias="ExtractInformationAction"
    )
    send_in_app_notification_action: Optional[SendInAppNotificationActionDefinition] = Field(
        default=UNSET, alias="SendInAppNotificationAction"
    )


class RuleActionDict(TypedDict):
    action_type: ActionTypeRuleActionOrStr
    task_action: NotRequired[TaskActionDefinitionDict]
    event_bridge_action: NotRequired[EventBridgeActionDefinitionDict]
    assign_contact_category_action: NotRequired[dict[str, Any]]
    send_notification_action: NotRequired[SendNotificationActionDefinitionDict]
    create_case_action: NotRequired[CreateCaseActionDefinitionDict]
    update_case_action: NotRequired[UpdateCaseActionDefinitionDict]
    assign_sla_action: NotRequired[AssignSlaActionDefinitionDict]
    end_associated_tasks_action: NotRequired[dict[str, Any]]
    end_associated_emails_action: NotRequired[dict[str, Any]]
    submit_auto_evaluation_action: NotRequired[SubmitAutoEvaluationActionDefinitionDict]
    extract_information_action: NotRequired[ExtractInformationActionDefinitionDict]
    send_in_app_notification_action: NotRequired[SendInAppNotificationActionDefinitionDict]
