from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventSourceNameListRules(str, Enum):
    ON_POST_CALL_ANALYSIS_AVAILABLE = "OnPostCallAnalysisAvailable"
    ON_REAL_TIME_CALL_ANALYSIS_AVAILABLE = "OnRealTimeCallAnalysisAvailable"
    ON_REAL_TIME_CHAT_ANALYSIS_AVAILABLE = "OnRealTimeChatAnalysisAvailable"
    ON_POST_CHAT_ANALYSIS_AVAILABLE = "OnPostChatAnalysisAvailable"
    ON_AFTER_CALL_WORK_AVAILABLE = "OnAfterCallWorkAvailable"
    ON_AFTER_CHAT_WORK_AVAILABLE = "OnAfterChatWorkAvailable"
    ON_EMAIL_ANALYSIS_AVAILABLE = "OnEmailAnalysisAvailable"
    ON_ZENDESK_TICKET_CREATE = "OnZendeskTicketCreate"
    ON_ZENDESK_TICKET_STATUS_UPDATE = "OnZendeskTicketStatusUpdate"
    ON_SALESFORCE_CASE_CREATE = "OnSalesforceCaseCreate"
    ON_CONTACT_EVALUATION_SUBMIT = "OnContactEvaluationSubmit"
    ON_METRIC_DATA_UPDATE = "OnMetricDataUpdate"
    ON_CASE_CREATE = "OnCaseCreate"
    ON_CASE_UPDATE = "OnCaseUpdate"
    ON_SLA_BREACH = "OnSlaBreach"
    ON_ALERT_UPDATE = "OnAlertUpdate"
    ON_SCHEDULE_PUBLISH = "OnSchedulePublish"
    ON_SCHEDULE_UPDATE = "OnScheduleUpdate"
    ON_SCHEDULE_TIME_OFF_REQUEST_ACTIVITY = "OnScheduleTimeOffRequestActivity"

    __str__ = str.__str__


EventSourceNameListRulesOrStr: TypeAlias = Annotated[
    EventSourceNameListRules | str, open_enum_validator(EventSourceNameListRules)
]
