from __future__ import annotations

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
from ..errors.create_predefined_attribute_error import (
    CreatePredefinedAttributeErrorBody,
    create_predefined_attribute_error_mapper,
)
from ..errors.delete_predefined_attribute_error import (
    DeletePredefinedAttributeErrorBody,
    delete_predefined_attribute_error_mapper,
)
from ..errors.describe_predefined_attribute_error import (
    DescribePredefinedAttributeErrorBody,
    describe_predefined_attribute_error_mapper,
)
from ..errors.list_predefined_attributes_error import (
    ListPredefinedAttributesErrorBody,
    list_predefined_attributes_error_mapper,
)
from ..errors.update_predefined_attribute_error import (
    UpdatePredefinedAttributeErrorBody,
    update_predefined_attribute_error_mapper,
)
from ..models.describe_predefined_attribute_response import DescribePredefinedAttributeResponse
from ..models.list_predefined_attributes_response import ListPredefinedAttributesResponse
from ..models.predefined_attributes_request import PredefinedAttributesRequest, PredefinedAttributesRequestDict
from ..models.predefined_attributes_request_update_predefined_attribute import (
    PredefinedAttributesRequestUpdatePredefinedAttribute,
    PredefinedAttributesRequestUpdatePredefinedAttributeDict,
)
from ..server.server import Server


class PredefinedAttributes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PredefinedAttributesWithRawResponse(client, server, auth)

    def create_predefined_attribute(
        self,
        instance_id: str,
        *,
        body: PredefinedAttributesRequest | PredefinedAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a new predefined attribute for the specified Connect Customer instance. A predefined attribute is
        made up of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas.
        Use cases Following are common uses cases for this API: Create an attribute for routing proficiency (for
        example, agent certification) that has predefined values (for example, a list of possible certifications). For
        more information, see Create predefined attributes for routing contacts to agents. Create an attribute for
        business unit name that has a list of predefined business unit names used in your organization. This is a use
        case where information for a contact varies between transfers or conferences. For more information, see Use
        contact segment attributes. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_predefined_attribute(instance_id, body=body, request_options=request_options)
        )

    def delete_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a predefined attribute from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_predefined_attribute(instance_id, name, request_options=request_options)
        )

    def describe_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePredefinedAttributeResponse:
        """Describes a predefined attribute for the specified Connect Customer instance. A predefined attribute is made
        up of a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_predefined_attribute(instance_id, name, request_options=request_options)
        )

    def list_predefined_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPredefinedAttributesResponse:
        """Lists predefined attributes for the specified Connect Customer instance. A predefined attribute is made up of
        a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_predefined_attributes(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_predefined_attribute(
        self,
        instance_id: str,
        name: str,
        *,
        body: (
            PredefinedAttributesRequestUpdatePredefinedAttribute
            | PredefinedAttributesRequestUpdatePredefinedAttributeDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a predefined attribute for the specified Connect Customer instance. A predefined attribute is made up
        of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas. Use cases
        Following are common uses cases for this API: Update routing proficiency (for example, agent certification) that
        has predefined values (for example, a list of possible certifications). For more information, see Create
        predefined attributes for routing contacts to agents. Update an attribute for business unit name that has a list
        of predefined business unit names used in your organization. This is a use case where information for a contact
        varies between transfers or conferences. For more information, see Use contact segment attributes. Endpoints:
        See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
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
            self._with_raw_response.update_predefined_attribute(
                instance_id, name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PredefinedAttributesWithRawResponse:
        return self._with_raw_response


class AsyncPredefinedAttributes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPredefinedAttributesWithRawResponse(client, server, auth)

    async def create_predefined_attribute(
        self,
        instance_id: str,
        *,
        body: PredefinedAttributesRequest | PredefinedAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a new predefined attribute for the specified Connect Customer instance. A predefined attribute is
        made up of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas.
        Use cases Following are common uses cases for this API: Create an attribute for routing proficiency (for
        example, agent certification) that has predefined values (for example, a list of possible certifications). For
        more information, see Create predefined attributes for routing contacts to agents. Create an attribute for
        business unit name that has a list of predefined business unit names used in your organization. This is a use
        case where information for a contact varies between transfers or conferences. For more information, see Use
        contact segment attributes. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_predefined_attribute(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a predefined attribute from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_predefined_attribute(
                instance_id, name, request_options=request_options
            ),
        )

    async def describe_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePredefinedAttributeResponse:
        """Describes a predefined attribute for the specified Connect Customer instance. A predefined attribute is made
        up of a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_predefined_attribute(
                instance_id, name, request_options=request_options
            ),
        )

    async def list_predefined_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPredefinedAttributesResponse:
        """Lists predefined attributes for the specified Connect Customer instance. A predefined attribute is made up of
        a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_predefined_attributes(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_predefined_attribute(
        self,
        instance_id: str,
        name: str,
        *,
        body: (
            PredefinedAttributesRequestUpdatePredefinedAttribute
            | PredefinedAttributesRequestUpdatePredefinedAttributeDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a predefined attribute for the specified Connect Customer instance. A predefined attribute is made up
        of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas. Use cases
        Following are common uses cases for this API: Update routing proficiency (for example, agent certification) that
        has predefined values (for example, a list of possible certifications). For more information, see Create
        predefined attributes for routing contacts to agents. Update an attribute for business unit name that has a list
        of predefined business unit names used in your organization. This is a use case where information for a contact
        varies between transfers or conferences. For more information, see Use contact segment attributes. Endpoints:
        See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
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
            await self._with_raw_response.update_predefined_attribute(
                instance_id, name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPredefinedAttributesWithRawResponse:
        return self._with_raw_response


class PredefinedAttributesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_predefined_attribute(
        self,
        instance_id: str,
        *,
        body: PredefinedAttributesRequest | PredefinedAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreatePredefinedAttributeErrorBody]:
        """Creates a new predefined attribute for the specified Connect Customer instance. A predefined attribute is
        made up of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas.
        Use cases Following are common uses cases for this API: Create an attribute for routing proficiency (for
        example, agent certification) that has predefined values (for example, a list of possible certifications). For
        more information, see Create predefined attributes for routing contacts to agents. Create an attribute for
        business unit name that has a list of predefined business unit names used in your organization. This is a use
        case where information for a contact varies between transfers or conferences. For more information, see Use
        contact segment attributes. Endpoints: See Connect Customer endpoints and quotas.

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
            url_template=self._server.default("/predefined-attributes/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PredefinedAttributesRequest | PredefinedAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=create_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    def delete_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePredefinedAttributeErrorBody]:
        """Deletes a predefined attribute from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    def describe_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePredefinedAttributeResponse, DescribePredefinedAttributeErrorBody]:
        """Describes a predefined attribute for the specified Connect Customer instance. A predefined attribute is made
        up of a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePredefinedAttributeResponse],
            error_mapper=describe_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    def list_predefined_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPredefinedAttributesResponse, ListPredefinedAttributesErrorBody]:
        """Lists predefined attributes for the specified Connect Customer instance. A predefined attribute is made up of
        a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/predefined-attributes/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPredefinedAttributesResponse],
            error_mapper=list_predefined_attributes_error_mapper,
            request_options=request_options,
        )

    def update_predefined_attribute(
        self,
        instance_id: str,
        name: str,
        *,
        body: (
            PredefinedAttributesRequestUpdatePredefinedAttribute
            | PredefinedAttributesRequestUpdatePredefinedAttributeDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdatePredefinedAttributeErrorBody]:
        """Updates a predefined attribute for the specified Connect Customer instance. A predefined attribute is made up
        of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas. Use cases
        Following are common uses cases for this API: Update routing proficiency (for example, agent certification) that
        has predefined values (for example, a list of possible certifications). For more information, see Create
        predefined attributes for routing contacts to agents. Update an attribute for business unit name that has a list
        of predefined business unit names used in your organization. This is a use case where information for a contact
        varies between transfers or conferences. For more information, see Use contact segment attributes. Endpoints:
        See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PredefinedAttributesRequestUpdatePredefinedAttribute
                    | PredefinedAttributesRequestUpdatePredefinedAttributeDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_predefined_attribute_error_mapper,
            request_options=request_options,
        )


class AsyncPredefinedAttributesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_predefined_attribute(
        self,
        instance_id: str,
        *,
        body: PredefinedAttributesRequest | PredefinedAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreatePredefinedAttributeErrorBody]:
        """Creates a new predefined attribute for the specified Connect Customer instance. A predefined attribute is
        made up of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas.
        Use cases Following are common uses cases for this API: Create an attribute for routing proficiency (for
        example, agent certification) that has predefined values (for example, a list of possible certifications). For
        more information, see Create predefined attributes for routing contacts to agents. Create an attribute for
        business unit name that has a list of predefined business unit names used in your organization. This is a use
        case where information for a contact varies between transfers or conferences. For more information, see Use
        contact segment attributes. Endpoints: See Connect Customer endpoints and quotas.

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
            url_template=self._server.default("/predefined-attributes/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PredefinedAttributesRequest | PredefinedAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=create_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    async def delete_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePredefinedAttributeErrorBody]:
        """Deletes a predefined attribute from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    async def describe_predefined_attribute(
        self, instance_id: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePredefinedAttributeResponse, DescribePredefinedAttributeErrorBody]:
        """Describes a predefined attribute for the specified Connect Customer instance. A predefined attribute is made
        up of a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePredefinedAttributeResponse],
            error_mapper=describe_predefined_attribute_error_mapper,
            request_options=request_options,
        )

    async def list_predefined_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPredefinedAttributesResponse, ListPredefinedAttributesErrorBody]:
        """Lists predefined attributes for the specified Connect Customer instance. A predefined attribute is made up of
        a name and a value. You can use predefined attributes for: Routing proficiency (for example, agent
        certification) that has predefined values (for example, a list of possible certifications). For more
        information, see Create predefined attributes for routing contacts to agents. Contact information that varies
        between transfers or conferences, such as the name of the business unit handling the contact. For more
        information, see Use contact segment attributes. For the predefined attributes per instance quota, see Connect
        Customer quotas. Endpoints: See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/predefined-attributes/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPredefinedAttributesResponse],
            error_mapper=list_predefined_attributes_error_mapper,
            request_options=request_options,
        )

    async def update_predefined_attribute(
        self,
        instance_id: str,
        name: str,
        *,
        body: (
            PredefinedAttributesRequestUpdatePredefinedAttribute
            | PredefinedAttributesRequestUpdatePredefinedAttributeDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdatePredefinedAttributeErrorBody]:
        """Updates a predefined attribute for the specified Connect Customer instance. A predefined attribute is made up
        of a name and a value. For the predefined attributes per instance quota, see Connect Customer quotas. Use cases
        Following are common uses cases for this API: Update routing proficiency (for example, agent certification) that
        has predefined values (for example, a list of possible certifications). For more information, see Create
        predefined attributes for routing contacts to agents. Update an attribute for business unit name that has a list
        of predefined business unit names used in your organization. This is a use case where information for a contact
        varies between transfers or conferences. For more information, see Use contact segment attributes. Endpoints:
        See Connect Customer endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            name: The name of the predefined attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/predefined-attributes/{InstanceId}/{Name}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PredefinedAttributesRequestUpdatePredefinedAttribute
                    | PredefinedAttributesRequestUpdatePredefinedAttributeDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_predefined_attribute_error_mapper,
            request_options=request_options,
        )
