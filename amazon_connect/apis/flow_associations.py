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
from ..errors.associate_flow_error import AssociateFlowErrorBody, associate_flow_error_mapper
from ..errors.disassociate_flow_error import DisassociateFlowErrorBody, disassociate_flow_error_mapper
from ..errors.get_flow_association_error import GetFlowAssociationErrorBody, get_flow_association_error_mapper
from ..models.enums.resource_type_variant_juscbe import ResourceTypeVariantJuscbeOrStr
from ..models.flow_associations_request import FlowAssociationsRequest, FlowAssociationsRequestDict
from ..models.get_flow_association_response import GetFlowAssociationResponse
from ..server.server import Server


class FlowAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FlowAssociationsWithRawResponse(client, server, auth)

    def associate_flow(
        self,
        instance_id: str,
        *,
        body: FlowAssociationsRequest | FlowAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a connect resource to a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.associate_flow(instance_id, body=body, request_options=request_options))

    def disassociate_flow(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a connect resource from a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_flow(
                instance_id, resource_id, resource_type, request_options=request_options
            ),
        )

    def get_flow_association(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFlowAssociationResponse:
        """Retrieves the flow associated for a given resource.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_flow_association(
                instance_id, resource_id, resource_type, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FlowAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncFlowAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFlowAssociationsWithRawResponse(client, server, auth)

    async def associate_flow(
        self,
        instance_id: str,
        *,
        body: FlowAssociationsRequest | FlowAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a connect resource to a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.associate_flow(instance_id, body=body, request_options=request_options)
        )

    async def disassociate_flow(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a connect resource from a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_flow(
                instance_id, resource_id, resource_type, request_options=request_options
            ),
        )

    async def get_flow_association(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFlowAssociationResponse:
        """Retrieves the flow associated for a given resource.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_flow_association(
                instance_id, resource_id, resource_type, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFlowAssociationsWithRawResponse:
        return self._with_raw_response


class FlowAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_flow(
        self,
        instance_id: str,
        *,
        body: FlowAssociationsRequest | FlowAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateFlowErrorBody]:
        """Associates a connect resource to a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/flow-associations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowAssociationsRequest | FlowAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_flow_error_mapper,
            request_options=request_options,
        )

    def disassociate_flow(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateFlowErrorBody]:
        """Disassociates a connect resource from a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/flow-associations/{InstanceId}/{ResourceId}/{ResourceType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ResourceId", resource_id),
                param[ResourceTypeVariantJuscbeOrStr]("ResourceType", resource_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_flow_error_mapper,
            request_options=request_options,
        )

    def get_flow_association(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowAssociationResponse, GetFlowAssociationErrorBody]:
        """Retrieves the flow associated for a given resource.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/flow-associations/{InstanceId}/{ResourceId}/{ResourceType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ResourceId", resource_id),
                param[ResourceTypeVariantJuscbeOrStr]("ResourceType", resource_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFlowAssociationResponse],
            error_mapper=get_flow_association_error_mapper,
            request_options=request_options,
        )


class AsyncFlowAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_flow(
        self,
        instance_id: str,
        *,
        body: FlowAssociationsRequest | FlowAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateFlowErrorBody]:
        """Associates a connect resource to a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/flow-associations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowAssociationsRequest | FlowAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_flow_error_mapper,
            request_options=request_options,
        )

    async def disassociate_flow(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateFlowErrorBody]:
        """Disassociates a connect resource from a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/flow-associations/{InstanceId}/{ResourceId}/{ResourceType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ResourceId", resource_id),
                param[ResourceTypeVariantJuscbeOrStr]("ResourceType", resource_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_flow_error_mapper,
            request_options=request_options,
        )

    async def get_flow_association(
        self,
        instance_id: str,
        resource_id: str,
        resource_type: ResourceTypeVariantJuscbeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowAssociationResponse, GetFlowAssociationErrorBody]:
        """Retrieves the flow associated for a given resource.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            resource_id: The identifier of the resource. Amazon Web Services End User Messaging SMS phone number ARN
                when using SMS_PHONE_NUMBER Amazon Web Services End User Messaging Social phone number ARN when using
                WHATSAPP_MESSAGING_PHONE_NUMBER
            resource_type: A valid resource type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/flow-associations/{InstanceId}/{ResourceId}/{ResourceType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ResourceId", resource_id),
                param[ResourceTypeVariantJuscbeOrStr]("ResourceType", resource_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFlowAssociationResponse],
            error_mapper=get_flow_association_error_mapper,
            request_options=request_options,
        )
