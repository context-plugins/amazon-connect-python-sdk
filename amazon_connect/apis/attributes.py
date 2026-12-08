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
from ..errors.create_data_table_attribute_error import (
    CreateDataTableAttributeErrorBody,
    create_data_table_attribute_error_mapper,
)
from ..errors.delete_data_table_attribute_error import (
    DeleteDataTableAttributeErrorBody,
    delete_data_table_attribute_error_mapper,
)
from ..errors.describe_data_table_attribute_error import (
    DescribeDataTableAttributeErrorBody,
    describe_data_table_attribute_error_mapper,
)
from ..errors.describe_instance_attribute_error import (
    DescribeInstanceAttributeErrorBody,
    describe_instance_attribute_error_mapper,
)
from ..errors.list_data_table_attributes_error import (
    ListDataTableAttributesErrorBody,
    list_data_table_attributes_error_mapper,
)
from ..errors.list_instance_attributes_error import (
    ListInstanceAttributesErrorBody,
    list_instance_attributes_error_mapper,
)
from ..errors.list_object_type_attributes_error import (
    ListObjectTypeAttributesErrorBody,
    list_object_type_attributes_error_mapper,
)
from ..errors.update_data_table_attribute_error import (
    UpdateDataTableAttributeErrorBody,
    update_data_table_attribute_error_mapper,
)
from ..errors.update_instance_attribute_error import (
    UpdateInstanceAttributeErrorBody,
    update_instance_attribute_error_mapper,
)
from ..models.create_data_table_attribute_response import CreateDataTableAttributeResponse
from ..models.data_tables_attributes_attribute_name_request import (
    DataTablesAttributesAttributeNameRequest,
    DataTablesAttributesAttributeNameRequestDict,
)
from ..models.data_tables_attributes_request import DataTablesAttributesRequest, DataTablesAttributesRequestDict
from ..models.data_tables_attributes_request_list_data_table_attributes import (
    DataTablesAttributesRequestListDataTableAttributes,
    DataTablesAttributesRequestListDataTableAttributesDict,
)
from ..models.delete_data_table_attribute_response import DeleteDataTableAttributeResponse
from ..models.describe_data_table_attribute_response import DescribeDataTableAttributeResponse
from ..models.describe_instance_attribute_response import DescribeInstanceAttributeResponse
from ..models.enums.attribute_type_variant_vqqckn import AttributeTypeVariantVqqcknOrStr
from ..models.instance_attribute_request import InstanceAttributeRequest, InstanceAttributeRequestDict
from ..models.list_data_table_attributes_response import ListDataTableAttributesResponse
from ..models.list_instance_attributes_response import ListInstanceAttributesResponse
from ..models.list_object_type_attributes_response import ListObjectTypeAttributesResponse
from ..models.update_data_table_attribute_response import UpdateDataTableAttributeResponse
from ..server.server import Server


class Attributes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttributesWithRawResponse(client, server, auth)

    def create_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesAttributesRequest | DataTablesAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataTableAttributeResponse:
        """Adds an attribute to an existing data table. Creating a new primary attribute uses the empty value for the
        specified value type for all existing records. This should not affect uniqueness of published data tables since
        the existing primary values will already be unique. Creating attributes does not create any values. System
        managed tables may not allow customers to create new attributes.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_data_table_attribute(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    def delete_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDataTableAttributeResponse:
        """Deletes an attribute and all its values from a data table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table.
            attribute_name: The name of the attribute to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_table_attribute(
                instance_id, data_table_id, attribute_name, request_options=request_options
            ),
        )

    def describe_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDataTableAttributeResponse:
        """Returns detailed information for a specific data table attribute including its configuration, validation
        rules, and metadata. "Describe" is a deprecated term but is allowed to maintain consistency with existing
        operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The name of the attribute to retrieve detailed information for.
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
            self._with_raw_response.describe_data_table_attribute(
                instance_id, data_table_id, attribute_name, request_options=request_options
            ),
        )

    def describe_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInstanceAttributeResponse:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        instance attribute.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_instance_attribute(
                instance_id, attribute_type, request_options=request_options
            ),
        )

    def list_data_table_attributes(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            DataTablesAttributesRequestListDataTableAttributes
            | DataTablesAttributesRequestListDataTableAttributesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataTableAttributesResponse:
        """Returns all attributes for a specified data table. A maximum of 100 attributes per data table is allowed.
        Customers can request an increase by using Amazon Web Services Service Quotas. The response can be filtered by
        specific attribute IDs for CloudFormation integration.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose attributes should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table attributes to return in one page of results.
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
            self._with_raw_response.list_data_table_attributes(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def list_instance_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstanceAttributesResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of all
        attribute types for the given instance.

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
            self._with_raw_response.list_instance_attributes(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_object_type_attributes(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListObjectTypeAttributesResponse:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            object_type_name: The name of the profile object type.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_object_type_attributes(
                domain_name,
                object_type_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        body: DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataTableAttributeResponse:
        """Updates all properties for an attribute using all properties from CreateDataTableAttribute. There are no
        other granular update endpoints. It does not act as a patch operation - all properties must be provided. System
        managed attributes are not mutable by customers. Changing an attribute's validation does not invalidate existing
        values since validation only runs when values are created or updated.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The current name of the attribute to update. Used as an identifier since attribute names can
                be changed.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidParameterException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_table_attribute(
                instance_id, data_table_id, attribute_name, body=body, request_options=request_options
            ),
        )

    def update_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        body: InstanceAttributeRequest | InstanceAttributeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Updates the value for the
        specified attribute type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute. Only allowlisted customers can consume USE_CUSTOM_TTS_VOICES. To
                access this feature, contact Amazon Web Services Support for allowlisting. If you set the attribute type
                as MESSAGE_STREAMING, you need to update the Lex bot alias resource based policy to include the
                lex:RecognizeMessageAsync action for the connect instance ARN resource. If you set the attribute type
                AUTO_MUTE_AGENT_ON_HOLD to true, the system automatically mutes agents while they're on hold and unmutes
                them when they resume the contact. Agents can't change their mute state while on hold.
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
            self._with_raw_response.update_instance_attribute(
                instance_id, attribute_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AttributesWithRawResponse:
        return self._with_raw_response


class AsyncAttributes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttributesWithRawResponse(client, server, auth)

    async def create_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesAttributesRequest | DataTablesAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataTableAttributeResponse:
        """Adds an attribute to an existing data table. Creating a new primary attribute uses the empty value for the
        specified value type for all existing records. This should not affect uniqueness of published data tables since
        the existing primary values will already be unique. Creating attributes does not create any values. System
        managed tables may not allow customers to create new attributes.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_data_table_attribute(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    async def delete_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDataTableAttributeResponse:
        """Deletes an attribute and all its values from a data table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table.
            attribute_name: The name of the attribute to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_table_attribute(
                instance_id, data_table_id, attribute_name, request_options=request_options
            ),
        )

    async def describe_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDataTableAttributeResponse:
        """Returns detailed information for a specific data table attribute including its configuration, validation
        rules, and metadata. "Describe" is a deprecated term but is allowed to maintain consistency with existing
        operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The name of the attribute to retrieve detailed information for.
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
            await self._with_raw_response.describe_data_table_attribute(
                instance_id, data_table_id, attribute_name, request_options=request_options
            ),
        )

    async def describe_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInstanceAttributeResponse:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        instance attribute.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_attribute(
                instance_id, attribute_type, request_options=request_options
            ),
        )

    async def list_data_table_attributes(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            DataTablesAttributesRequestListDataTableAttributes
            | DataTablesAttributesRequestListDataTableAttributesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataTableAttributesResponse:
        """Returns all attributes for a specified data table. A maximum of 100 attributes per data table is allowed.
        Customers can request an increase by using Amazon Web Services Service Quotas. The response can be filtered by
        specific attribute IDs for CloudFormation integration.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose attributes should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table attributes to return in one page of results.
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
            await self._with_raw_response.list_data_table_attributes(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_instance_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstanceAttributesResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of all
        attribute types for the given instance.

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
            await self._with_raw_response.list_instance_attributes(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_object_type_attributes(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListObjectTypeAttributesResponse:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            object_type_name: The name of the profile object type.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_object_type_attributes(
                domain_name,
                object_type_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        body: DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataTableAttributeResponse:
        """Updates all properties for an attribute using all properties from CreateDataTableAttribute. There are no
        other granular update endpoints. It does not act as a patch operation - all properties must be provided. System
        managed attributes are not mutable by customers. Changing an attribute's validation does not invalidate existing
        values since validation only runs when values are created or updated.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The current name of the attribute to update. Used as an identifier since attribute names can
                be changed.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidParameterException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_table_attribute(
                instance_id, data_table_id, attribute_name, body=body, request_options=request_options
            ),
        )

    async def update_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        body: InstanceAttributeRequest | InstanceAttributeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Updates the value for the
        specified attribute type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute. Only allowlisted customers can consume USE_CUSTOM_TTS_VOICES. To
                access this feature, contact Amazon Web Services Support for allowlisting. If you set the attribute type
                as MESSAGE_STREAMING, you need to update the Lex bot alias resource based policy to include the
                lex:RecognizeMessageAsync action for the connect instance ARN resource. If you set the attribute type
                AUTO_MUTE_AGENT_ON_HOLD to true, the system automatically mutes agents while they're on hold and unmutes
                them when they resume the contact. Agents can't change their mute state while on hold.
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
            await self._with_raw_response.update_instance_attribute(
                instance_id, attribute_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAttributesWithRawResponse:
        return self._with_raw_response


class AttributesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesAttributesRequest | DataTablesAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataTableAttributeResponse, CreateDataTableAttributeErrorBody]:
        """Adds an attribute to an existing data table. Creating a new primary attribute uses the empty value for the
        specified value type for all existing records. This should not affect uniqueness of published data tables since
        the existing primary values will already be unique. Creating attributes does not create any values. System
        managed tables may not allow customers to create new attributes.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesAttributesRequest | DataTablesAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataTableAttributeResponse],
            error_mapper=create_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    def delete_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDataTableAttributeResponse, DeleteDataTableAttributeErrorBody]:
        """Deletes an attribute and all its values from a data table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table.
            attribute_name: The name of the attribute to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataTableAttributeResponse],
            error_mapper=delete_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    def describe_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDataTableAttributeResponse, DescribeDataTableAttributeErrorBody]:
        """Returns detailed information for a specific data table attribute including its configuration, validation
        rules, and metadata. "Describe" is a deprecated term but is allowed to maintain consistency with existing
        operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The name of the attribute to retrieve detailed information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDataTableAttributeResponse],
            error_mapper=describe_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    def describe_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceAttributeResponse, DescribeInstanceAttributeErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        instance attribute.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/attribute/{AttributeType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttributeTypeVariantVqqcknOrStr]("AttributeType", attribute_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInstanceAttributeResponse],
            error_mapper=describe_instance_attribute_error_mapper,
            request_options=request_options,
        )

    def list_data_table_attributes(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            DataTablesAttributesRequestListDataTableAttributes
            | DataTablesAttributesRequestListDataTableAttributesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTableAttributesResponse, ListDataTableAttributesErrorBody]:
        """Returns all attributes for a specified data table. A maximum of 100 attributes per data table is allowed.
        Customers can request an increase by using Amazon Web Services Service Quotas. The response can be filtered by
        specific attribute IDs for CloudFormation integration.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose attributes should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table attributes to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataTablesAttributesRequestListDataTableAttributes
                    | DataTablesAttributesRequestListDataTableAttributesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataTableAttributesResponse],
            error_mapper=list_data_table_attributes_error_mapper,
            request_options=request_options,
        )

    def list_instance_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceAttributesResponse, ListInstanceAttributesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of all
        attribute types for the given instance.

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
            url_template=self._server.default("/instance/{InstanceId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstanceAttributesResponse],
            error_mapper=list_instance_attributes_error_mapper,
            request_options=request_options,
        )

    def list_object_type_attributes(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListObjectTypeAttributesResponse, ListObjectTypeAttributesErrorBody]:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            object_type_name: The name of the profile object type.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}/attributes"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListObjectTypeAttributesResponse],
            error_mapper=list_object_type_attributes_error_mapper,
            request_options=request_options,
        )

    def update_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        body: DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTableAttributeResponse, UpdateDataTableAttributeErrorBody]:
        """Updates all properties for an attribute using all properties from CreateDataTableAttribute. There are no
        other granular update endpoints. It does not act as a patch operation - all properties must be provided. System
        managed attributes are not mutable by customers. Changing an attribute's validation does not invalidate existing
        values since validation only runs when values are created or updated.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The current name of the attribute to update. Used as an identifier since attribute names can
                be changed.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataTableAttributeResponse],
            error_mapper=update_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    def update_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        body: InstanceAttributeRequest | InstanceAttributeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInstanceAttributeErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Updates the value for the
        specified attribute type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute. Only allowlisted customers can consume USE_CUSTOM_TTS_VOICES. To
                access this feature, contact Amazon Web Services Support for allowlisting. If you set the attribute type
                as MESSAGE_STREAMING, you need to update the Lex bot alias resource based policy to include the
                lex:RecognizeMessageAsync action for the connect instance ARN resource. If you set the attribute type
                AUTO_MUTE_AGENT_ON_HOLD to true, the system automatically mutes agents while they're on hold and unmutes
                them when they resume the contact. Agents can't change their mute state while on hold.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/attribute/{AttributeType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttributeTypeVariantVqqcknOrStr]("AttributeType", attribute_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceAttributeRequest | InstanceAttributeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_instance_attribute_error_mapper,
            request_options=request_options,
        )


class AsyncAttributesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesAttributesRequest | DataTablesAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataTableAttributeResponse, CreateDataTableAttributeErrorBody]:
        """Adds an attribute to an existing data table. Creating a new primary attribute uses the empty value for the
        specified value type for all existing records. This should not affect uniqueness of published data tables since
        the existing primary values will already be unique. Creating attributes does not create any values. System
        managed tables may not allow customers to create new attributes.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesAttributesRequest | DataTablesAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataTableAttributeResponse],
            error_mapper=create_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    async def delete_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDataTableAttributeResponse, DeleteDataTableAttributeErrorBody]:
        """Deletes an attribute and all its values from a data table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table.
            attribute_name: The name of the attribute to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataTableAttributeResponse],
            error_mapper=delete_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    async def describe_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDataTableAttributeResponse, DescribeDataTableAttributeErrorBody]:
        """Returns detailed information for a specific data table attribute including its configuration, validation
        rules, and metadata. "Describe" is a deprecated term but is allowed to maintain consistency with existing
        operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The name of the attribute to retrieve detailed information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDataTableAttributeResponse],
            error_mapper=describe_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceAttributeResponse, DescribeInstanceAttributeErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        instance attribute.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/attribute/{AttributeType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttributeTypeVariantVqqcknOrStr]("AttributeType", attribute_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInstanceAttributeResponse],
            error_mapper=describe_instance_attribute_error_mapper,
            request_options=request_options,
        )

    async def list_data_table_attributes(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            DataTablesAttributesRequestListDataTableAttributes
            | DataTablesAttributesRequestListDataTableAttributesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTableAttributesResponse, ListDataTableAttributesErrorBody]:
        """Returns all attributes for a specified data table. A maximum of 100 attributes per data table is allowed.
        Customers can request an increase by using Amazon Web Services Service Quotas. The response can be filtered by
        specific attribute IDs for CloudFormation integration.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose attributes should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table attributes to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataTablesAttributesRequestListDataTableAttributes
                    | DataTablesAttributesRequestListDataTableAttributesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataTableAttributesResponse],
            error_mapper=list_data_table_attributes_error_mapper,
            request_options=request_options,
        )

    async def list_instance_attributes(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceAttributesResponse, ListInstanceAttributesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns a paginated list of all
        attribute types for the given instance.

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
            url_template=self._server.default("/instance/{InstanceId}/attributes"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstanceAttributesResponse],
            error_mapper=list_instance_attributes_error_mapper,
            request_options=request_options,
        )

    async def list_object_type_attributes(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListObjectTypeAttributesResponse, ListObjectTypeAttributesErrorBody]:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            object_type_name: The name of the profile object type.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}/attributes"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListObjectTypeAttributesResponse],
            error_mapper=list_object_type_attributes_error_mapper,
            request_options=request_options,
        )

    async def update_data_table_attribute(
        self,
        instance_id: str,
        data_table_id: str,
        attribute_name: str,
        *,
        body: DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTableAttributeResponse, UpdateDataTableAttributeErrorBody]:
        """Updates all properties for an attribute using all properties from CreateDataTableAttribute. There are no
        other granular update endpoints. It does not act as a patch operation - all properties must be provided. System
        managed attributes are not mutable by customers. Changing an attribute's validation does not invalidate existing
        values since validation only runs when values are created or updated.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            attribute_name: The current name of the attribute to update. Used as an identifier since attribute names can
                be changed.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("DataTableId", data_table_id),
                param[str]("AttributeName", attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataTableAttributeResponse],
            error_mapper=update_data_table_attribute_error_mapper,
            request_options=request_options,
        )

    async def update_instance_attribute(
        self,
        instance_id: str,
        attribute_type: AttributeTypeVariantVqqcknOrStr,
        *,
        body: InstanceAttributeRequest | InstanceAttributeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateInstanceAttributeErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Updates the value for the
        specified attribute type.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            attribute_type: The type of attribute. Only allowlisted customers can consume USE_CUSTOM_TTS_VOICES. To
                access this feature, contact Amazon Web Services Support for allowlisting. If you set the attribute type
                as MESSAGE_STREAMING, you need to update the Lex bot alias resource based policy to include the
                lex:RecognizeMessageAsync action for the connect instance ARN resource. If you set the attribute type
                AUTO_MUTE_AGENT_ON_HOLD to true, the system automatically mutes agents while they're on hold and unmutes
                them when they resume the contact. Agents can't change their mute state while on hold.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/attribute/{AttributeType}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[AttributeTypeVariantVqqcknOrStr]("AttributeType", attribute_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceAttributeRequest | InstanceAttributeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_instance_attribute_error_mapper,
            request_options=request_options,
        )
