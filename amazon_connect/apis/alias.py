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
from ..errors.create_contact_flow_alias_error import (
    CreateContactFlowAliasErrorBody,
    create_contact_flow_alias_error_mapper,
)
from ..errors.create_contact_flow_module_alias_error import (
    CreateContactFlowModuleAliasErrorBody,
    create_contact_flow_module_alias_error_mapper,
)
from ..errors.delete_contact_flow_alias_error import (
    DeleteContactFlowAliasErrorBody,
    delete_contact_flow_alias_error_mapper,
)
from ..errors.delete_contact_flow_module_alias_error import (
    DeleteContactFlowModuleAliasErrorBody,
    delete_contact_flow_module_alias_error_mapper,
)
from ..errors.describe_contact_flow_alias_error import (
    DescribeContactFlowAliasErrorBody,
    describe_contact_flow_alias_error_mapper,
)
from ..errors.describe_contact_flow_module_alias_error import (
    DescribeContactFlowModuleAliasErrorBody,
    describe_contact_flow_module_alias_error_mapper,
)
from ..errors.update_contact_flow_alias_error import (
    UpdateContactFlowAliasErrorBody,
    update_contact_flow_alias_error_mapper,
)
from ..errors.update_contact_flow_module_alias_error import (
    UpdateContactFlowModuleAliasErrorBody,
    update_contact_flow_module_alias_error_mapper,
)
from ..models.contact_flow_modules_alias_alias_id_request import (
    ContactFlowModulesAliasAliasIdRequest,
    ContactFlowModulesAliasAliasIdRequestDict,
)
from ..models.contact_flow_modules_alias_request import (
    ContactFlowModulesAliasRequest,
    ContactFlowModulesAliasRequestDict,
)
from ..models.contact_flows_alias_alias_id_request import (
    ContactFlowsAliasAliasIdRequest,
    ContactFlowsAliasAliasIdRequestDict,
)
from ..models.contact_flows_alias_request import ContactFlowsAliasRequest, ContactFlowsAliasRequestDict
from ..models.create_contact_flow_alias_response import CreateContactFlowAliasResponse
from ..models.create_contact_flow_module_alias_response import CreateContactFlowModuleAliasResponse
from ..models.describe_contact_flow_alias_response import DescribeContactFlowAliasResponse
from ..models.describe_contact_flow_module_alias_response import DescribeContactFlowModuleAliasResponse
from ..server.server import Server


class Alias:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AliasWithRawResponse(client, server, auth)

    def create_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowAliasResponse:
        """Creates a named alias that points to a specific version of a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow_alias(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    def create_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleAliasResponse:
        """Creates a named alias that points to a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow_module_alias(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    def delete_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an alias from a flow without deleting the version that the alias points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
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
            self._with_raw_response.delete_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, request_options=request_options
            ),
        )

    def delete_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes an alias reference, breaking the named connection to the underlying module version without affecting
        the version itself.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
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
            self._with_raw_response.delete_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, request_options=request_options
            ),
        )

    def describe_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeContactFlowAliasResponse:
        """Returns information about a specific flow alias, including the version that it points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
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
            self._with_raw_response.describe_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, request_options=request_options
            ),
        )

    def describe_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeContactFlowModuleAliasResponse:
        """Retrieves detailed information about a specific alias, including which version it currently points to and its
        metadata.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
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
            self._with_raw_response.describe_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, request_options=request_options
            ),
        )

    def update_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        body: ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the name, description, or flow version associated with an alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConditionalOperationFailedException; DuplicateResourceException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ConditionalOperationFailedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, body=body, request_options=request_options
            ),
        )

    def update_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        body: ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a specific Aliases metadata, including the version it’s tied to, it’s name, and description.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConditionalOperationFailedException; DuplicateResourceException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ConditionalOperationFailedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AliasWithRawResponse:
        return self._with_raw_response


class AsyncAlias:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAliasWithRawResponse(client, server, auth)

    async def create_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowAliasResponse:
        """Creates a named alias that points to a specific version of a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow_alias(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    async def create_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleAliasResponse:
        """Creates a named alias that points to a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow_module_alias(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    async def delete_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an alias from a flow without deleting the version that the alias points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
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
            await self._with_raw_response.delete_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, request_options=request_options
            ),
        )

    async def delete_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes an alias reference, breaking the named connection to the underlying module version without affecting
        the version itself.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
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
            await self._with_raw_response.delete_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, request_options=request_options
            ),
        )

    async def describe_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeContactFlowAliasResponse:
        """Returns information about a specific flow alias, including the version that it points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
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
            await self._with_raw_response.describe_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, request_options=request_options
            ),
        )

    async def describe_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeContactFlowModuleAliasResponse:
        """Retrieves detailed information about a specific alias, including which version it currently points to and its
        metadata.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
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
            await self._with_raw_response.describe_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, request_options=request_options
            ),
        )

    async def update_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        body: ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the name, description, or flow version associated with an alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConditionalOperationFailedException; DuplicateResourceException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ConditionalOperationFailedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_alias(
                instance_id, contact_flow_id, alias_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        body: ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a specific Aliases metadata, including the version it’s tied to, it’s name, and description.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConditionalOperationFailedException; DuplicateResourceException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | ConditionalOperationFailedException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_module_alias(
                instance_id, contact_flow_module_id, alias_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAliasWithRawResponse:
        return self._with_raw_response


class AliasWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowAliasResponse, CreateContactFlowAliasErrorBody]:
        """Creates a named alias that points to a specific version of a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowAliasResponse],
            error_mapper=create_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    def create_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleAliasResponse, CreateContactFlowModuleAliasErrorBody]:
        """Creates a named alias that points to a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowModuleAliasResponse],
            error_mapper=create_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowAliasErrorBody]:
        """Deletes an alias from a flow without deleting the version that the alias points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleAliasErrorBody]:
        """Removes an alias reference, breaking the named connection to the underlying module version without affecting
        the version itself.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    def describe_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeContactFlowAliasResponse, DescribeContactFlowAliasErrorBody]:
        """Returns information about a specific flow alias, including the version that it points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactFlowAliasResponse],
            error_mapper=describe_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    def describe_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeContactFlowModuleAliasResponse, DescribeContactFlowModuleAliasErrorBody]:
        """Retrieves detailed information about a specific alias, including which version it currently points to and its
        metadata.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactFlowModuleAliasResponse],
            error_mapper=describe_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    def update_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        body: ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowAliasErrorBody]:
        """Updates the name, description, or flow version associated with an alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    def update_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        body: ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleAliasErrorBody]:
        """Updates a specific Aliases metadata, including the version it’s tied to, it’s name, and description.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )


class AsyncAliasWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowAliasResponse, CreateContactFlowAliasErrorBody]:
        """Creates a named alias that points to a specific version of a flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowAliasResponse],
            error_mapper=create_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def create_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleAliasResponse, CreateContactFlowModuleAliasErrorBody]:
        """Creates a named alias that points to a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowModuleAliasResponse],
            error_mapper=create_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowAliasErrorBody]:
        """Deletes an alias from a flow without deleting the version that the alias points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleAliasErrorBody]:
        """Removes an alias reference, breaking the named connection to the underlying module version without affecting
        the version itself.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    async def describe_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeContactFlowAliasResponse, DescribeContactFlowAliasErrorBody]:
        """Returns information about a specific flow alias, including the version that it points to.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactFlowAliasResponse],
            error_mapper=describe_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def describe_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeContactFlowModuleAliasResponse, DescribeContactFlowModuleAliasErrorBody]:
        """Retrieves detailed information about a specific alias, including which version it currently points to and its
        metadata.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactFlowModuleAliasResponse],
            error_mapper=describe_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )

    async def update_contact_flow_alias(
        self,
        instance_id: str,
        contact_flow_id: str,
        alias_id: str,
        *,
        body: ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowAliasErrorBody]:
        """Updates the name, description, or flow version associated with an alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_alias_error_mapper,
            request_options=request_options,
        )

    async def update_contact_flow_module_alias(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        alias_id: str,
        *,
        body: ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleAliasErrorBody]:
        """Updates a specific Aliases metadata, including the version it’s tied to, it’s name, and description.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            alias_id: The identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[str]("AliasId", alias_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_alias_error_mapper,
            request_options=request_options,
        )
