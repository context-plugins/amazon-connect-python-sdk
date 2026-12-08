from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.update_campaign_name1_error import UpdateCampaignName1ErrorBody, update_campaign_name1_error_mapper
from ..errors.update_campaign_name_error import UpdateCampaignNameErrorBody, update_campaign_name_error_mapper
from ..errors.update_contact_flow_name_error import (
    UpdateContactFlowNameErrorBody,
    update_contact_flow_name_error_mapper,
)
from ..errors.update_queue_name_error import UpdateQueueNameErrorBody, update_queue_name_error_mapper
from ..errors.update_quick_connect_name_error import (
    UpdateQuickConnectNameErrorBody,
    update_quick_connect_name_error_mapper,
)
from ..errors.update_routing_profile_name_error import (
    UpdateRoutingProfileNameErrorBody,
    update_routing_profile_name_error_mapper,
)
from ..errors.update_user_hierarchy_group_name_error import (
    UpdateUserHierarchyGroupNameErrorBody,
    update_user_hierarchy_group_name_error_mapper,
)
from ..models.campaigns_name_request import CampaignsNameRequest, CampaignsNameRequestDict
from ..models.contact_flows_name_request import ContactFlowsNameRequest, ContactFlowsNameRequestDict
from ..models.queues_name_request import QueuesNameRequest, QueuesNameRequestDict
from ..models.quick_connects_name_request import QuickConnectsNameRequest, QuickConnectsNameRequestDict
from ..models.routing_profiles_name_request import RoutingProfilesNameRequest, RoutingProfilesNameRequestDict
from ..models.user_hierarchy_groups_name_request import (
    UserHierarchyGroupsNameRequest,
    UserHierarchyGroupsNameRequestDict,
)
from ..models.v2_campaigns_name_request import V2CampaignsNameRequest, V2CampaignsNameRequestDict
from ..server.server import Server


class NameApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NameApiWithRawResponse(client, server, auth)

    def update_campaign_name(
        self,
        id_: str,
        *,
        body: CampaignsNameRequest | CampaignsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_campaign_name(id_, body=body, request_options=request_options))

    def update_campaign_name1(
        self,
        id_: str,
        *,
        body: V2CampaignsNameRequest | V2CampaignsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_campaign_name1(id_, body=body, request_options=request_options))

    def update_contact_flow_name(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsNameRequest | ContactFlowsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The name of the flow. You can also create and update flows using the Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_name(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    def update_queue_name(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesNameRequest | QueuesNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a queue. At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_queue_name(instance_id, queue_id, body=body, request_options=request_options)
        )

    def update_quick_connect_name(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsNameRequest | QuickConnectsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a quick connect. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_quick_connect_name(
                instance_id, quick_connect_id, body=body, request_options=request_options
            ),
        )

    def update_routing_profile_name(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a routing profile. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_routing_profile_name(
                instance_id, routing_profile_id, body=body, request_options=request_options
            ),
        )

    def update_user_hierarchy_group_name(
        self,
        hierarchy_group_id: str,
        instance_id: str,
        *,
        body: UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of the user hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_user_hierarchy_group_name(
                hierarchy_group_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> NameApiWithRawResponse:
        return self._with_raw_response


class AsyncNameApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNameApiWithRawResponse(client, server, auth)

    async def update_campaign_name(
        self,
        id_: str,
        *,
        body: CampaignsNameRequest | CampaignsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_campaign_name(id_, body=body, request_options=request_options)
        )

    async def update_campaign_name1(
        self,
        id_: str,
        *,
        body: V2CampaignsNameRequest | V2CampaignsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_campaign_name1(id_, body=body, request_options=request_options)
        )

    async def update_contact_flow_name(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsNameRequest | ContactFlowsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The name of the flow. You can also create and update flows using the Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_name(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    async def update_queue_name(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesNameRequest | QueuesNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a queue. At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_queue_name(
                instance_id, queue_id, body=body, request_options=request_options
            ),
        )

    async def update_quick_connect_name(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsNameRequest | QuickConnectsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a quick connect. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_quick_connect_name(
                instance_id, quick_connect_id, body=body, request_options=request_options
            ),
        )

    async def update_routing_profile_name(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name and description of a routing profile. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_routing_profile_name(
                instance_id, routing_profile_id, body=body, request_options=request_options
            ),
        )

    async def update_user_hierarchy_group_name(
        self,
        hierarchy_group_id: str,
        instance_id: str,
        *,
        body: UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the name of the user hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_hierarchy_group_name(
                hierarchy_group_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNameApiWithRawResponse:
        return self._with_raw_response


class NameApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_campaign_name(
        self,
        id_: str,
        *,
        body: CampaignsNameRequest | CampaignsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignNameErrorBody]:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/name"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsNameRequest | CampaignsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_campaign_name_error_mapper,
            request_options=request_options,
        )

    def update_campaign_name1(
        self,
        id_: str,
        *,
        body: V2CampaignsNameRequest | V2CampaignsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignName1ErrorBody]:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/name"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsNameRequest | V2CampaignsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_campaign_name1_error_mapper,
            request_options=request_options,
        )

    def update_contact_flow_name(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsNameRequest | ContactFlowsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowNameErrorBody]:
        """The name of the flow. You can also create and update flows using the Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsNameRequest | ContactFlowsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_name_error_mapper,
            request_options=request_options,
        )

    def update_queue_name(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesNameRequest | QueuesNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQueueNameErrorBody]:
        """Updates the name and description of a queue. At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesNameRequest | QueuesNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_queue_name_error_mapper,
            request_options=request_options,
        )

    def update_quick_connect_name(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsNameRequest | QuickConnectsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQuickConnectNameErrorBody]:
        """Updates the name and description of a quick connect. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsNameRequest | QuickConnectsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_quick_connect_name_error_mapper,
            request_options=request_options,
        )

    def update_routing_profile_name(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRoutingProfileNameErrorBody]:
        """Updates the name and description of a routing profile. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_routing_profile_name_error_mapper,
            request_options=request_options,
        )

    def update_user_hierarchy_group_name(
        self,
        hierarchy_group_id: str,
        instance_id: str,
        *,
        body: UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserHierarchyGroupNameErrorBody]:
        """Updates the name of the user hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}/name"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_user_hierarchy_group_name_error_mapper,
            request_options=request_options,
        )


class AsyncNameApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_campaign_name(
        self,
        id_: str,
        *,
        body: CampaignsNameRequest | CampaignsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignNameErrorBody]:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/name"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsNameRequest | CampaignsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_campaign_name_error_mapper,
            request_options=request_options,
        )

    async def update_campaign_name1(
        self,
        id_: str,
        *,
        body: V2CampaignsNameRequest | V2CampaignsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignName1ErrorBody]:
        """Updates the name of a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/name"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsNameRequest | V2CampaignsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_campaign_name1_error_mapper,
            request_options=request_options,
        )

    async def update_contact_flow_name(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsNameRequest | ContactFlowsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowNameErrorBody]:
        """The name of the flow. You can also create and update flows using the Connect Customer Flow language.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsNameRequest | ContactFlowsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_name_error_mapper,
            request_options=request_options,
        )

    async def update_queue_name(
        self,
        instance_id: str,
        queue_id: str,
        *,
        body: QueuesNameRequest | QueuesNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQueueNameErrorBody]:
        """Updates the name and description of a queue. At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QueuesNameRequest | QueuesNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_queue_name_error_mapper,
            request_options=request_options,
        )

    async def update_quick_connect_name(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsNameRequest | QuickConnectsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQuickConnectNameErrorBody]:
        """Updates the name and description of a quick connect. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsNameRequest | QuickConnectsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_quick_connect_name_error_mapper,
            request_options=request_options,
        )

    async def update_routing_profile_name(
        self,
        instance_id: str,
        routing_profile_id: str,
        *,
        body: RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRoutingProfileNameErrorBody]:
        """Updates the name and description of a routing profile. The request accepts the following data in JSON format.
        At least Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}/name"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_routing_profile_name_error_mapper,
            request_options=request_options,
        )

    async def update_user_hierarchy_group_name(
        self,
        hierarchy_group_id: str,
        instance_id: str,
        *,
        body: UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserHierarchyGroupNameErrorBody]:
        """Updates the name of the user hierarchy group.

        Args:
            hierarchy_group_id: The identifier of the hierarchy group.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}/name"),
            path_params=[param[str]("HierarchyGroupId", hierarchy_group_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_user_hierarchy_group_name_error_mapper,
            request_options=request_options,
        )
