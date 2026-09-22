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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_payments_program_type_item_request_builder import WithPayments_program_typeItemRequestBuilder

class WithMarketplace_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /payments_program/{marketplace_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithMarketplace_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/payments_program/{marketplace_id}", path_parameters)
    
    def by_payments_program_type(self,payments_program_type: str) -> WithPayments_program_typeItemRequestBuilder:
        """
        Gets an item from the ebay_account_management.generated_kiota.account_v1.payments_program.item.item collection
        param payments_program_type: This path parameter specifies the payments program whose status is returned by the call.
        Returns: WithPayments_program_typeItemRequestBuilder
        """
        if payments_program_type is None:
            raise TypeError("payments_program_type cannot be null.")
        from .item.with_payments_program_type_item_request_builder import WithPayments_program_typeItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["payments_program_type"] = payments_program_type
        return WithPayments_program_typeItemRequestBuilder(self.request_adapter, url_tpl_params)
    

