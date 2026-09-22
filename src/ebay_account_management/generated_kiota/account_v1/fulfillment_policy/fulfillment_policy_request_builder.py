# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.error import Error
    from ..models.fulfillment_policy_response import FulfillmentPolicyResponse
    from .empty_path_segment_request_builder import EmptyPathSegmentRequestBuilder
    from .get_by_policy_name.get_by_policy_name_request_builder import Get_by_policy_nameRequestBuilder
    from .item.with_fulfillment_policy_item_request_builder import WithFulfillmentPolicyItemRequestBuilder

class Fulfillment_policyRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /fulfillment_policy
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Fulfillment_policyRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/fulfillment_policy?marketplace_id={marketplace_id}", path_parameters)
    
    def by_fulfillment_policy_id(self,fulfillment_policy_id: str) -> WithFulfillmentPolicyItemRequestBuilder:
        """
        Gets an item from the ebay_account_management.generated_kiota.account_v1.fulfillment_policy.item collection
        param fulfillment_policy_id: This path parameter specifies the ID of the fulfillment policy you want to retrieve.<br><br> This ID can be retrieved for a fulfillment policy by using the <a href="/develop/api/sell/account_api_v1#sell-account_api_v1-fulfillment_policy-getfulfillmentpolicies" target="_blank ">getFulfillmentPolicies</a> method.
        Returns: WithFulfillmentPolicyItemRequestBuilder
        """
        if fulfillment_policy_id is None:
            raise TypeError("fulfillment_policy_id cannot be null.")
        from .item.with_fulfillment_policy_item_request_builder import WithFulfillmentPolicyItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["fulfillmentPolicyId"] = fulfillment_policy_id
        return WithFulfillmentPolicyItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Fulfillment_policyRequestBuilderGetQueryParameters]] = None) -> Optional[FulfillmentPolicyResponse]:
        """
        This method retrieves all the fulfillment policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[FulfillmentPolicyResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.fulfillment_policy_response import FulfillmentPolicyResponse

        return await self.request_adapter.send_async(request_info, FulfillmentPolicyResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Fulfillment_policyRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves all the fulfillment policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Fulfillment_policyRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Fulfillment_policyRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Fulfillment_policyRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def empty_path_segment(self) -> EmptyPathSegmentRequestBuilder:
        """
        The EmptyPathSegment property
        """
        from .empty_path_segment_request_builder import EmptyPathSegmentRequestBuilder

        return EmptyPathSegmentRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_by_policy_name(self) -> Get_by_policy_nameRequestBuilder:
        """
        The get_by_policy_name property
        """
        from .get_by_policy_name.get_by_policy_name_request_builder import Get_by_policy_nameRequestBuilder

        return Get_by_policy_nameRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Fulfillment_policyRequestBuilderGetQueryParameters():
        """
        This method retrieves all the fulfillment policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        """
        # This query parameter specifies the eBay marketplace of the policies you want to retrieve. For implementation help, refer to eBay API documentation at https://developer.ebay.com/develop/api/sell/account_api_v1#sell-account_api_v1-fulfillment_policy-getfulfillmentpolicies.marketplaceidenum
        marketplace_id: Optional[str] = None

    
    @dataclass
    class Fulfillment_policyRequestBuilderGetRequestConfiguration(RequestConfiguration[Fulfillment_policyRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

