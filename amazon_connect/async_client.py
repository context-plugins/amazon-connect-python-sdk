from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.agent_status_api import AsyncAgentStatusApi
from .apis.agent_statuses import AsyncAgentStatuses
from .apis.alias import AsyncAlias
from .apis.applications import AsyncApplications
from .apis.association import AsyncAssociation
from .apis.attached_files import AsyncAttachedFiles
from .apis.attached_files_configurations import AsyncAttachedFilesConfigurations
from .apis.attributes import AsyncAttributes
from .apis.authentication import AsyncAuthentication
from .apis.calculated_attributes import AsyncCalculatedAttributes
from .apis.campaigns import AsyncCampaigns
from .apis.case_rules import AsyncCaseRules
from .apis.cases import AsyncCases
from .apis.communication_limits_api import AsyncCommunicationLimitsApi
from .apis.config import AsyncConfig
from .apis.contact_evaluations import AsyncContactEvaluations
from .apis.contact_flow_modules import AsyncContactFlowModules
from .apis.contact_flows import AsyncContactFlows
from .apis.contacts import AsyncContacts
from .apis.content import AsyncContent
from .apis.data_tables import AsyncDataTables
from .apis.dataintegrations import AsyncDataintegrations
from .apis.domain_api import AsyncDomainApi
from .apis.domain_object_types import AsyncDomainObjectTypes
from .apis.domains import AsyncDomains
from .apis.email_addresses import AsyncEmailAddresses
from .apis.evaluation_forms import AsyncEvaluationForms
from .apis.event_streams import AsyncEventStreams
from .apis.event_triggers import AsyncEventTriggers
from .apis.eventintegrations import AsyncEventintegrations
from .apis.extraction_definitions import AsyncExtractionDefinitions
from .apis.fields import AsyncFields
from .apis.flow_associations import AsyncFlowAssociations
from .apis.fraudster_api import AsyncFraudsterApi
from .apis.fraudster_registration_job_api import AsyncFraudsterRegistrationJobApi
from .apis.hours_of_operations import AsyncHoursOfOperations
from .apis.identity_resolution_jobs import AsyncIdentityResolutionJobs
from .apis.instances import AsyncInstances
from .apis.integration_associations import AsyncIntegrationAssociations
from .apis.integrations import AsyncIntegrations
from .apis.layouts import AsyncLayouts
from .apis.media import AsyncMedia
from .apis.metadata import AsyncMetadata
from .apis.metrics import AsyncMetrics
from .apis.name_api import AsyncNameApi
from .apis.notifications import AsyncNotifications
from .apis.object_types import AsyncObjectTypes
from .apis.onboarding import AsyncOnboarding
from .apis.operations import AsyncOperations
from .apis.overrides import AsyncOverrides
from .apis.pages import AsyncPages
from .apis.participant import AsyncParticipant
from .apis.phone_number import AsyncPhoneNumber
from .apis.predefined_attributes import AsyncPredefinedAttributes
from .apis.profiles import AsyncProfiles
from .apis.prompts import AsyncPrompts
from .apis.queues import AsyncQueues
from .apis.quick_connects import AsyncQuickConnects
from .apis.recommender_filters import AsyncRecommenderFilters
from .apis.recommender_schemas import AsyncRecommenderSchemas
from .apis.recommenders import AsyncRecommenders
from .apis.related_items import AsyncRelatedItems
from .apis.routing_profiles import AsyncRoutingProfiles
from .apis.rules import AsyncRules
from .apis.security_profiles import AsyncSecurityProfiles
from .apis.segment_definitions import AsyncSegmentDefinitions
from .apis.segment_streams import AsyncSegmentStreams
from .apis.speaker_api import AsyncSpeakerApi
from .apis.speaker_enrollment_job_api import AsyncSpeakerEnrollmentJobApi
from .apis.start import AsyncStart
from .apis.stop import AsyncStop
from .apis.storage_config import AsyncStorageConfig
from .apis.subscriptions import AsyncSubscriptions
from .apis.tags import AsyncTags
from .apis.task_api import AsyncTaskApi
from .apis.templates import AsyncTemplates
from .apis.test_cases import AsyncTestCases
from .apis.traffic_distribution_group_api import AsyncTrafficDistributionGroupApi
from .apis.upload_jobs import AsyncUploadJobs
from .apis.use_cases import AsyncUseCases
from .apis.user_hierarchy_groups import AsyncUserHierarchyGroups
from .apis.users import AsyncUsers
from .apis.values import AsyncValues
from .apis.version import AsyncVersion
from .apis.views import AsyncViews
from .apis.watchlist_api import AsyncWatchlistApi
from .apis.workflows import AsyncWorkflows
from .apis.workspaces import AsyncWorkspaces
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonConnectClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonConnectClient(BaseAmazonConnectClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def agent_status_api(self) -> AsyncAgentStatusApi:
        return AsyncAgentStatusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def agent_statuses(self) -> AsyncAgentStatuses:
        return AsyncAgentStatuses(self._raw_client, self._server, self._auth)

    @cached_property
    def alias(self) -> AsyncAlias:
        return AsyncAlias(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def association(self) -> AsyncAssociation:
        return AsyncAssociation(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_files(self) -> AsyncAttachedFiles:
        return AsyncAttachedFiles(self._raw_client, self._server, self._auth)

    @cached_property
    def attached_files_configurations(self) -> AsyncAttachedFilesConfigurations:
        return AsyncAttachedFilesConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def attributes(self) -> AsyncAttributes:
        return AsyncAttributes(self._raw_client, self._server, self._auth)

    @cached_property
    def authentication(self) -> AsyncAuthentication:
        return AsyncAuthentication(self._raw_client, self._server, self._auth)

    @cached_property
    def calculated_attributes(self) -> AsyncCalculatedAttributes:
        return AsyncCalculatedAttributes(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> AsyncCampaigns:
        return AsyncCampaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def case_rules(self) -> AsyncCaseRules:
        return AsyncCaseRules(self._raw_client, self._server, self._auth)

    @cached_property
    def cases(self) -> AsyncCases:
        return AsyncCases(self._raw_client, self._server, self._auth)

    @cached_property
    def communication_limits_api(self) -> AsyncCommunicationLimitsApi:
        return AsyncCommunicationLimitsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> AsyncConfig:
        return AsyncConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_evaluations(self) -> AsyncContactEvaluations:
        return AsyncContactEvaluations(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_flow_modules(self) -> AsyncContactFlowModules:
        return AsyncContactFlowModules(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_flows(self) -> AsyncContactFlows:
        return AsyncContactFlows(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server, self._auth)

    @cached_property
    def content(self) -> AsyncContent:
        return AsyncContent(self._raw_client, self._server, self._auth)

    @cached_property
    def data_tables(self) -> AsyncDataTables:
        return AsyncDataTables(self._raw_client, self._server, self._auth)

    @cached_property
    def dataintegrations(self) -> AsyncDataintegrations:
        return AsyncDataintegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_api(self) -> AsyncDomainApi:
        return AsyncDomainApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_object_types(self) -> AsyncDomainObjectTypes:
        return AsyncDomainObjectTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> AsyncDomains:
        return AsyncDomains(self._raw_client, self._server, self._auth)

    @cached_property
    def email_addresses(self) -> AsyncEmailAddresses:
        return AsyncEmailAddresses(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluation_forms(self) -> AsyncEvaluationForms:
        return AsyncEvaluationForms(self._raw_client, self._server, self._auth)

    @cached_property
    def event_streams(self) -> AsyncEventStreams:
        return AsyncEventStreams(self._raw_client, self._server, self._auth)

    @cached_property
    def event_triggers(self) -> AsyncEventTriggers:
        return AsyncEventTriggers(self._raw_client, self._server, self._auth)

    @cached_property
    def eventintegrations(self) -> AsyncEventintegrations:
        return AsyncEventintegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def extraction_definitions(self) -> AsyncExtractionDefinitions:
        return AsyncExtractionDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def fields(self) -> AsyncFields:
        return AsyncFields(self._raw_client, self._server, self._auth)

    @cached_property
    def flow_associations(self) -> AsyncFlowAssociations:
        return AsyncFlowAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def fraudster_api(self) -> AsyncFraudsterApi:
        return AsyncFraudsterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fraudster_registration_job_api(self) -> AsyncFraudsterRegistrationJobApi:
        return AsyncFraudsterRegistrationJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def hours_of_operations(self) -> AsyncHoursOfOperations:
        return AsyncHoursOfOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_resolution_jobs(self) -> AsyncIdentityResolutionJobs:
        return AsyncIdentityResolutionJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> AsyncInstances:
        return AsyncInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def integration_associations(self) -> AsyncIntegrationAssociations:
        return AsyncIntegrationAssociations(self._raw_client, self._server, self._auth)

    @cached_property
    def integrations(self) -> AsyncIntegrations:
        return AsyncIntegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def layouts(self) -> AsyncLayouts:
        return AsyncLayouts(self._raw_client, self._server, self._auth)

    @cached_property
    def media(self) -> AsyncMedia:
        return AsyncMedia(self._raw_client, self._server, self._auth)

    @cached_property
    def metadata(self) -> AsyncMetadata:
        return AsyncMetadata(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> AsyncMetrics:
        return AsyncMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def name_api(self) -> AsyncNameApi:
        return AsyncNameApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notifications(self) -> AsyncNotifications:
        return AsyncNotifications(self._raw_client, self._server, self._auth)

    @cached_property
    def object_types(self) -> AsyncObjectTypes:
        return AsyncObjectTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def onboarding(self) -> AsyncOnboarding:
        return AsyncOnboarding(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def overrides(self) -> AsyncOverrides:
        return AsyncOverrides(self._raw_client, self._server, self._auth)

    @cached_property
    def pages(self) -> AsyncPages:
        return AsyncPages(self._raw_client, self._server, self._auth)

    @cached_property
    def participant(self) -> AsyncParticipant:
        return AsyncParticipant(self._raw_client, self._server, self._auth)

    @cached_property
    def phone_number(self) -> AsyncPhoneNumber:
        return AsyncPhoneNumber(self._raw_client, self._server, self._auth)

    @cached_property
    def predefined_attributes(self) -> AsyncPredefinedAttributes:
        return AsyncPredefinedAttributes(self._raw_client, self._server, self._auth)

    @cached_property
    def profiles(self) -> AsyncProfiles:
        return AsyncProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> AsyncPrompts:
        return AsyncPrompts(self._raw_client, self._server, self._auth)

    @cached_property
    def queues(self) -> AsyncQueues:
        return AsyncQueues(self._raw_client, self._server, self._auth)

    @cached_property
    def quick_connects(self) -> AsyncQuickConnects:
        return AsyncQuickConnects(self._raw_client, self._server, self._auth)

    @cached_property
    def recommender_filters(self) -> AsyncRecommenderFilters:
        return AsyncRecommenderFilters(self._raw_client, self._server, self._auth)

    @cached_property
    def recommender_schemas(self) -> AsyncRecommenderSchemas:
        return AsyncRecommenderSchemas(self._raw_client, self._server, self._auth)

    @cached_property
    def recommenders(self) -> AsyncRecommenders:
        return AsyncRecommenders(self._raw_client, self._server, self._auth)

    @cached_property
    def related_items(self) -> AsyncRelatedItems:
        return AsyncRelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def routing_profiles(self) -> AsyncRoutingProfiles:
        return AsyncRoutingProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def security_profiles(self) -> AsyncSecurityProfiles:
        return AsyncSecurityProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def segment_definitions(self) -> AsyncSegmentDefinitions:
        return AsyncSegmentDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def segment_streams(self) -> AsyncSegmentStreams:
        return AsyncSegmentStreams(self._raw_client, self._server, self._auth)

    @cached_property
    def speaker_api(self) -> AsyncSpeakerApi:
        return AsyncSpeakerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def speaker_enrollment_job_api(self) -> AsyncSpeakerEnrollmentJobApi:
        return AsyncSpeakerEnrollmentJobApi(self._raw_client, self._server, self._auth)

    @cached_property
    def start(self) -> AsyncStart:
        return AsyncStart(self._raw_client, self._server, self._auth)

    @cached_property
    def stop(self) -> AsyncStop:
        return AsyncStop(self._raw_client, self._server, self._auth)

    @cached_property
    def storage_config(self) -> AsyncStorageConfig:
        return AsyncStorageConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriptions(self) -> AsyncSubscriptions:
        return AsyncSubscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def task_api(self) -> AsyncTaskApi:
        return AsyncTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> AsyncTemplates:
        return AsyncTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def test_cases(self) -> AsyncTestCases:
        return AsyncTestCases(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_distribution_group_api(self) -> AsyncTrafficDistributionGroupApi:
        return AsyncTrafficDistributionGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def upload_jobs(self) -> AsyncUploadJobs:
        return AsyncUploadJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def use_cases(self) -> AsyncUseCases:
        return AsyncUseCases(self._raw_client, self._server, self._auth)

    @cached_property
    def user_hierarchy_groups(self) -> AsyncUserHierarchyGroups:
        return AsyncUserHierarchyGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> AsyncUsers:
        return AsyncUsers(self._raw_client, self._server, self._auth)

    @cached_property
    def values(self) -> AsyncValues:
        return AsyncValues(self._raw_client, self._server, self._auth)

    @cached_property
    def version(self) -> AsyncVersion:
        return AsyncVersion(self._raw_client, self._server, self._auth)

    @cached_property
    def views(self) -> AsyncViews:
        return AsyncViews(self._raw_client, self._server, self._auth)

    @cached_property
    def watchlist_api(self) -> AsyncWatchlistApi:
        return AsyncWatchlistApi(self._raw_client, self._server, self._auth)

    @cached_property
    def workflows(self) -> AsyncWorkflows:
        return AsyncWorkflows(self._raw_client, self._server, self._auth)

    @cached_property
    def workspaces(self) -> AsyncWorkspaces:
        return AsyncWorkspaces(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonConnectClient
