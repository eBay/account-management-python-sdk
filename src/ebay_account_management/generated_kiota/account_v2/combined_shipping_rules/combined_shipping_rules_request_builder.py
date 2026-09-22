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
    from ..models.get_combined_shipping_rules_public_api_response import GetCombinedShippingRulesPublicApiResponse
    from .create_calculated_shipping_rules.create_calculated_shipping_rules_request_builder import Create_calculated_shipping_rulesRequestBuilder
    from .create_flat_shipping_rules.create_flat_shipping_rules_request_builder import Create_flat_shipping_rulesRequestBuilder
    from .create_promotional_shipping_rule.create_promotional_shipping_rule_request_builder import Create_promotional_shipping_ruleRequestBuilder
    from .update_calculated_shipping_rules.update_calculated_shipping_rules_request_builder import Update_calculated_shipping_rulesRequestBuilder
    from .update_combined_payments.update_combined_payments_request_builder import Update_combined_paymentsRequestBuilder
    from .update_flat_shipping_rules.update_flat_shipping_rules_request_builder import Update_flat_shipping_rulesRequestBuilder
    from .update_promotional_shipping_rule.update_promotional_shipping_rule_request_builder import Update_promotional_shipping_ruleRequestBuilder

class Combined_shipping_rulesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /combined_shipping_rules
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Combined_shipping_rulesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/combined_shipping_rules", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[GetCombinedShippingRulesPublicApiResponse]:
        """
        This method retrieves all existing combined shipping rule configurations defined by the authenticated seller, including calculated, flat, and promotional types.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetCombinedShippingRulesPublicApiResponse]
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
        from ..models.get_combined_shipping_rules_public_api_response import GetCombinedShippingRulesPublicApiResponse

        return await self.request_adapter.send_async(request_info, GetCombinedShippingRulesPublicApiResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves all existing combined shipping rule configurations defined by the authenticated seller, including calculated, flat, and promotional types.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Combined_shipping_rulesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Combined_shipping_rulesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Combined_shipping_rulesRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def create_calculated_shipping_rules(self) -> Create_calculated_shipping_rulesRequestBuilder:
        """
        The create_calculated_shipping_rules property
        """
        from .create_calculated_shipping_rules.create_calculated_shipping_rules_request_builder import Create_calculated_shipping_rulesRequestBuilder

        return Create_calculated_shipping_rulesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def create_flat_shipping_rules(self) -> Create_flat_shipping_rulesRequestBuilder:
        """
        The create_flat_shipping_rules property
        """
        from .create_flat_shipping_rules.create_flat_shipping_rules_request_builder import Create_flat_shipping_rulesRequestBuilder

        return Create_flat_shipping_rulesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def create_promotional_shipping_rule(self) -> Create_promotional_shipping_ruleRequestBuilder:
        """
        The create_promotional_shipping_rule property
        """
        from .create_promotional_shipping_rule.create_promotional_shipping_rule_request_builder import Create_promotional_shipping_ruleRequestBuilder

        return Create_promotional_shipping_ruleRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_calculated_shipping_rules(self) -> Update_calculated_shipping_rulesRequestBuilder:
        """
        The update_calculated_shipping_rules property
        """
        from .update_calculated_shipping_rules.update_calculated_shipping_rules_request_builder import Update_calculated_shipping_rulesRequestBuilder

        return Update_calculated_shipping_rulesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_combined_payments(self) -> Update_combined_paymentsRequestBuilder:
        """
        The update_combined_payments property
        """
        from .update_combined_payments.update_combined_payments_request_builder import Update_combined_paymentsRequestBuilder

        return Update_combined_paymentsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_flat_shipping_rules(self) -> Update_flat_shipping_rulesRequestBuilder:
        """
        The update_flat_shipping_rules property
        """
        from .update_flat_shipping_rules.update_flat_shipping_rules_request_builder import Update_flat_shipping_rulesRequestBuilder

        return Update_flat_shipping_rulesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_promotional_shipping_rule(self) -> Update_promotional_shipping_ruleRequestBuilder:
        """
        The update_promotional_shipping_rule property
        """
        from .update_promotional_shipping_rule.update_promotional_shipping_rule_request_builder import Update_promotional_shipping_ruleRequestBuilder

        return Update_promotional_shipping_ruleRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Combined_shipping_rulesRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

