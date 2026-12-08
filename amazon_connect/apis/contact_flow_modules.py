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
from ..errors.create_contact_flow_module_error import (
    CreateContactFlowModuleErrorBody,
    create_contact_flow_module_error_mapper,
)
from ..errors.delete_contact_flow_module_error import (
    DeleteContactFlowModuleErrorBody,
    delete_contact_flow_module_error_mapper,
)
from ..errors.describe_contact_flow_module_error import (
    DescribeContactFlowModuleErrorBody,
    describe_contact_flow_module_error_mapper,
)
from ..models.contact_flow_modules_request import ContactFlowModulesRequest, ContactFlowModulesRequestDict
from ..models.create_contact_flow_module_response import CreateContactFlowModuleResponse
from ..models.describe_contact_flow_module_response import DescribeContactFlowModuleResponse
from ..server.server import Server


class ContactFlowModules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactFlowModulesWithRawResponse(client, server, auth)

    def create_contact_flow_module(
        self,
        instance_id: str,
        *,
        body: ContactFlowModulesRequest | ContactFlowModulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleResponse:
        """Creates a flow module for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException InternalServiceException
                InvalidContactFlowModuleException; InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidContactFlowModuleException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow_module(instance_id, body=body, request_options=request_options)
        )

    def delete_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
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
            self._with_raw_response.delete_contact_flow_module(
                instance_id, contact_flow_module_id, request_options=request_options
            ),
        )

    def describe_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactFlowModuleResponse:
        """Describes the specified flow module. Use the $SAVED alias in the request to describe the SAVED content of a
        Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied
        to view saved content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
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
            self._with_raw_response.describe_contact_flow_module(
                instance_id, contact_flow_module_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContactFlowModulesWithRawResponse:
        return self._with_raw_response


class AsyncContactFlowModules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactFlowModulesWithRawResponse(client, server, auth)

    async def create_contact_flow_module(
        self,
        instance_id: str,
        *,
        body: ContactFlowModulesRequest | ContactFlowModulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleResponse:
        """Creates a flow module for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException InternalServiceException
                InvalidContactFlowModuleException; InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidContactFlowModuleException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow_module(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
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
            await self._with_raw_response.delete_contact_flow_module(
                instance_id, contact_flow_module_id, request_options=request_options
            ),
        )

    async def describe_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactFlowModuleResponse:
        """Describes the specified flow module. Use the $SAVED alias in the request to describe the SAVED content of a
        Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied
        to view saved content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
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
            await self._with_raw_response.describe_contact_flow_module(
                instance_id, contact_flow_module_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactFlowModulesWithRawResponse:
        return self._with_raw_response


class ContactFlowModulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact_flow_module(
        self,
        instance_id: str,
        *,
        body: ContactFlowModulesRequest | ContactFlowModulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleResponse, CreateContactFlowModuleErrorBody]:
        """Creates a flow module for the specified Connect Customer instance.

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
            url_template=self._server.default("/contact-flow-modules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesRequest | ContactFlowModulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowModuleResponse],
            error_mapper=create_contact_flow_module_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleErrorBody]:
        """Deletes the specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_error_mapper,
            request_options=request_options,
        )

    def describe_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactFlowModuleResponse, DescribeContactFlowModuleErrorBody]:
        """Describes the specified flow module. Use the $SAVED alias in the request to describe the SAVED content of a
        Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied
        to view saved content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactFlowModuleResponse],
            error_mapper=describe_contact_flow_module_error_mapper,
            request_options=request_options,
        )


class AsyncContactFlowModulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact_flow_module(
        self,
        instance_id: str,
        *,
        body: ContactFlowModulesRequest | ContactFlowModulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleResponse, CreateContactFlowModuleErrorBody]:
        """Creates a flow module for the specified Connect Customer instance.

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
            url_template=self._server.default("/contact-flow-modules/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesRequest | ContactFlowModulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowModuleResponse],
            error_mapper=create_contact_flow_module_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleErrorBody]:
        """Deletes the specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_error_mapper,
            request_options=request_options,
        )

    async def describe_contact_flow_module(
        self, instance_id: str, contact_flow_module_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactFlowModuleResponse, DescribeContactFlowModuleErrorBody]:
        """Describes the specified flow module. Use the $SAVED alias in the request to describe the SAVED content of a
        Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied
        to view saved content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactFlowModuleResponse],
            error_mapper=describe_contact_flow_module_error_mapper,
            request_options=request_options,
        )
