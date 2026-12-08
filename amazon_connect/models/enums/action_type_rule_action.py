from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeRuleAction(str, Enum):
    """The type of action that creates a rule."""

    CREATE_TASK = "CREATE_TASK"
    ASSIGN_CONTACT_CATEGORY = "ASSIGN_CONTACT_CATEGORY"
    GENERATE_EVENTBRIDGE_EVENT = "GENERATE_EVENTBRIDGE_EVENT"
    SEND_NOTIFICATION = "SEND_NOTIFICATION"
    CREATE_CASE = "CREATE_CASE"
    UPDATE_CASE = "UPDATE_CASE"
    ASSIGN_SLA = "ASSIGN_SLA"
    END_ASSOCIATED_TASKS = "END_ASSOCIATED_TASKS"
    END_ASSOCIATED_EMAILS = "END_ASSOCIATED_EMAILS"
    SUBMIT_AUTO_EVALUATION = "SUBMIT_AUTO_EVALUATION"
    EXTRACT_INFORMATION = "EXTRACT_INFORMATION"
    SEND_IN_APP_NOTIFICATION = "SEND_IN_APP_NOTIFICATION"

    __str__ = str.__str__


ActionTypeRuleActionOrStr: TypeAlias = Annotated[ActionTypeRuleAction | str, open_enum_validator(ActionTypeRuleAction)]
