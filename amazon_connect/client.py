from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.agent_status_api import AgentStatusApi
from .apis.agent_statuses import AgentStatuses
from .apis.alias import Alias
from .apis.applications import Applications
from .apis.association import Association
from .apis.attached_files import AttachedFiles
from .apis.attached_files_configurations import AttachedFilesConfigurations
from .apis.attributes import Attributes
from .apis.authentication import Authentication
from .apis.calculated_attributes import CalculatedAttributes
from .apis.campaigns import Campaigns
from .apis.case_rules import CaseRules
from .apis.cases import Cases
from .apis.communication_limits_api import CommunicationLimitsApi
from .apis.config import Config
from .apis.contact_evaluations import ContactEvaluations
from .apis.contact_flow_modules import ContactFlowModules
from .apis.contact_flows import ContactFlows
from .apis.contacts import Contacts
from .apis.content import Content
from .apis.data_tables import DataTables
from .apis.dataintegrations import Dataintegrations
from .apis.domain_api import DomainApi
from .apis.domain_object_types import DomainObjectTypes
from .apis.domains import Domains
from .apis.email_addresses import EmailAddresses
from .apis.evaluation_forms import EvaluationForms
from .apis.event_streams import EventStreams
from .apis.event_triggers import EventTriggers
from .apis.eventintegrations import Eventintegrations
from .apis.extraction_definitions import ExtractionDefinitions
from .apis.fields import Fields
from .apis.flow_associations import FlowAssociations
from .apis.fraudster_api import FraudsterApi
from .apis.fraudster_registration_job_api import FraudsterRegistrationJobApi
from .apis.hours_of_operations import HoursOfOperations
from .apis.identity_resolution_jobs import IdentityResolutionJobs
from .apis.instances import Instances
from .apis.integration_associations import IntegrationAssociations
from .apis.integrations import Integrations
from .apis.layouts import Layouts
from .apis.media import Media
from .apis.metadata import Metadata
from .apis.metrics import Metrics
from .apis.name_api import NameApi
from .apis.notifications import Notifications
from .apis.object_types import ObjectTypes
from .apis.onboarding import Onboarding
from .apis.operations import Operations
from .apis.overrides import Overrides
from .apis.pages import Pages
from .apis.participant import Participant
from .apis.phone_number import PhoneNumber
from .apis.predefined_attributes import PredefinedAttributes
from .apis.profiles import Profiles
from .apis.prompts import Prompts
from .apis.queues import Queues
from .apis.quick_connects import QuickConnects
from .apis.recommender_filters import RecommenderFilters
from .apis.recommender_schemas import RecommenderSchemas
from .apis.recommenders import Recommenders
from .apis.related_items import RelatedItems
from .apis.routing_profiles import RoutingProfiles
from .apis.rules import Rules
from .apis.security_profiles import SecurityProfiles
from .apis.segment_definitions import SegmentDefinitions
from .apis.segment_streams import SegmentStreams
from .apis.speaker_api import SpeakerApi
from .apis.speaker_enrollment_job_api import SpeakerEnrollmentJobApi
from .apis.start import Start
from .apis.stop import Stop
from .apis.storage_config import StorageConfig
from .apis.subscriptions import Subscriptions
from .apis.tags import Tags
from .apis.task_api import TaskApi
from .apis.templates import Templates
from .apis.test_cases import TestCases
from .apis.traffic_distribution_group_api import TrafficDistributionGroupApi
from .apis.upload_jobs import UploadJobs
from .apis.use_cases import UseCases
from .apis.user_hierarchy_groups import UserHierarchyGroups
from .apis.users import Users
from .apis.values import Values
from .apis.version import Version
from .apis.views import Views
from .apis.watchlist_api import WatchlistApi
from .apis.workflows import Workflows
from .apis.workspaces import Workspaces
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonConnectClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonConnectClient(BaseAmazonConnectClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonConnectClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CONNECT_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def agent_status_api(self) -> AgentStatusApi:
        return AgentStatusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def agent_statuses(self) -> AgentStatuses:
        return AgentStatuses(self._raw_client, self._server, self._auth)

    @cached_property
    def alias(self) -> Alias:
        return Alias(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> Applications:
        return Applications(self._raw_client, self._server, self._auth)

    @cached_property
    def association(self) -> Association:
        return Association(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_files(self) -> AttachedFiles:
        return AttachedFiles(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_files_configurations(self) -> AttachedFilesConfigurations:
        return AttachedFilesConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def attributes(self) -> Attributes:
        return Attributes(self._raw_client, self._server, self._auth)

    @cached_property
    def authentication(self) -> Authentication:
        return Authentication(self._raw_client, self._server, self._auth)

    @cached_property
    def calculated_attributes(self) -> CalculatedAttributes:
        return CalculatedAttributes(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> Campaigns:
        return Campaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def case_rules(self) -> CaseRules:
        return CaseRules(self._raw_client, self._server, self._auth)

    @cached_property
    def cases(self) -> Cases:
        return Cases(self._raw_client, self._server, self._auth)

    @cached_property
    def communication_limits_api(self) -> CommunicationLimitsApi:
        return CommunicationLimitsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> Config:
        return Config(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_evaluations(self) -> ContactEvaluations:
        return ContactEvaluations(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_flow_modules(self) -> ContactFlowModules:
        return ContactFlowModules(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_flows(self) -> ContactFlows:
        return ContactFlows(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server, self._auth)

    @cached_property
    def content(self) -> Content:
        return Content(self._raw_client, self._server, self._auth)

    @cached_property
    def data_tables(self) -> DataTables:
        return DataTables(self._raw_client, self._server, self._auth)

    @cached_property
    def dataintegrations(self) -> Dataintegrations:
        return Dataintegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_api(self) -> DomainApi:
        return DomainApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_object_types(self) -> DomainObjectTypes:
        return DomainObjectTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> Domains:
        return Domains(self._raw_client, self._server, self._auth)

    @cached_property
    def email_addresses(self) -> EmailAddresses:
        return EmailAddresses(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluation_forms(self) -> EvaluationForms:
        return EvaluationForms(self._raw_client, self._server, self._auth)

    @cached_property
    def event_streams(self) -> EventStreams:
        return EventStreams(self._raw_client, self._server, self._auth)

    @cached_property
    def event_triggers(self) -> EventTriggers:
        return EventTriggers(self._raw_client, self._server, self._auth)

    @cached_property
    def eventintegrations(self) -> Eventintegrations:
        return Eventintegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def extraction_definitions(self) -> ExtractionDefinitions:
        return ExtractionDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def fields(self) -> Fields:
        return Fields(self._raw_client, self._server, self._auth)

    @cached_property
    def flow_associations(self) -> FlowAssociations:
        return FlowAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def fraudster_api(self) -> FraudsterApi:
        return FraudsterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fraudster_registration_job_api(self) -> FraudsterRegistrationJobApi:
        return FraudsterRegistrationJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def hours_of_operations(self) -> HoursOfOperations:
        return HoursOfOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_resolution_jobs(self) -> IdentityResolutionJobs:
        return IdentityResolutionJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> Instances:
        return Instances(self._raw_client, self._server, self._auth)

    @cached_property
    def integration_associations(self) -> IntegrationAssociations:
        return IntegrationAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def integrations(self) -> Integrations:
        return Integrations(self._raw_client, self._server, self._auth)

    @cached_property
    def layouts(self) -> Layouts:
        return Layouts(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> Media:
        return Media(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata(self) -> Metadata:
        return Metadata(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> Metrics:
        return Metrics(self._raw_client, self._server, self._auth)

    @cached_property
    def name_api(self) -> NameApi:
        return NameApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notifications(self) -> Notifications:
        return Notifications(self._raw_client, self._server, self._auth)

    @cached_property
    def object_types(self) -> ObjectTypes:
        return ObjectTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def onboarding(self) -> Onboarding:
        return Onboarding(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def overrides(self) -> Overrides:
        return Overrides(self._raw_client, self._server, self._auth)

    @cached_property
    def pages(self) -> Pages:
        return Pages(self._raw_client, self._server, self._auth)

    @cached_property
    def participant(self) -> Participant:
        return Participant(self._raw_client, self._server, self._auth)

    @cached_property
    def phone_number(self) -> PhoneNumber:
        return PhoneNumber(self._raw_client, self._server, self._auth)

    @cached_property
    def predefined_attributes(self) -> PredefinedAttributes:
        return PredefinedAttributes(self._raw_client, self._server, self._auth)

    @cached_property
    def profiles(self) -> Profiles:
        return Profiles(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> Prompts:
        return Prompts(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> Queues:
        return Queues(self._raw_client, self._server, self._auth)

    @cached_property
    def quick_connects(self) -> QuickConnects:
        return QuickConnects(self._raw_client, self._server, self._auth)

    @cached_property
    def recommender_filters(self) -> RecommenderFilters:
        return RecommenderFilters(self._raw_client, self._server, self._auth)

    @cached_property
    def recommender_schemas(self) -> RecommenderSchemas:
        return RecommenderSchemas(self._raw_client, self._server, self._auth)

    @cached_property
    def recommenders(self) -> Recommenders:
        return Recommenders(self._raw_client, self._server, self._auth)

    @cached_property
    def related_items(self) -> RelatedItems:
        return RelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def routing_profiles(self) -> RoutingProfiles:
        return RoutingProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles(self) -> SecurityProfiles:
        return SecurityProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def segment_definitions(self) -> SegmentDefinitions:
        return SegmentDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def segment_streams(self) -> SegmentStreams:
        return SegmentStreams(self._raw_client, self._server, self._auth)

    @cached_property
    def speaker_api(self) -> SpeakerApi:
        return SpeakerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def speaker_enrollment_job_api(self) -> SpeakerEnrollmentJobApi:
        return SpeakerEnrollmentJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def start(self) -> Start:
        return Start(self._raw_client, self._server, self._auth)

    @cached_property
    def stop(self) -> Stop:
        return Stop(self._raw_client, self._server, self._auth)

    @cached_property
    def storage_config(self) -> StorageConfig:
        return StorageConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriptions(self) -> Subscriptions:
        return Subscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def task_api(self) -> TaskApi:
        return TaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> Templates:
        return Templates(self._raw_client, self._server, self._auth)

    @cached_property
    def test_cases(self) -> TestCases:
        return TestCases(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_distribution_group_api(self) -> TrafficDistributionGroupApi:
        return TrafficDistributionGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def upload_jobs(self) -> UploadJobs:
        return UploadJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def use_cases(self) -> UseCases:
        return UseCases(self._raw_client, self._server, self._auth)

    @cached_property
    def user_hierarchy_groups(self) -> UserHierarchyGroups:
        return UserHierarchyGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> Users:
        return Users(self._raw_client, self._server, self._auth)

    @cached_property
    def values(self) -> Values:
        return Values(self._raw_client, self._server, self._auth)

    @cached_property
    def version(self) -> Version:
        return Version(self._raw_client, self._server, self._auth)

    @cached_property
    def views(self) -> Views:
        return Views(self._raw_client, self._server, self._auth)

    @cached_property
    def watchlist_api(self) -> WatchlistApi:
        return WatchlistApi(self._raw_client, self._server, self._auth)

    @cached_property
    def workflows(self) -> Workflows:
        return Workflows(self._raw_client, self._server, self._auth)

    @cached_property
    def workspaces(self) -> Workspaces:
        return Workspaces(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonConnectClient
