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
    from .get_opted_in_programs.get_opted_in_programs_request_builder import Get_opted_in_programsRequestBuilder
    from .opt_in.opt_in_request_builder import Opt_inRequestBuilder
    from .opt_out.opt_out_request_builder import Opt_outRequestBuilder

class ProgramRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /program
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ProgramRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/program", path_parameters)
    
    @property
    def get_opted_in_programs(self) -> Get_opted_in_programsRequestBuilder:
        """
        The get_opted_in_programs property
        """
        from .get_opted_in_programs.get_opted_in_programs_request_builder import Get_opted_in_programsRequestBuilder

        return Get_opted_in_programsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def opt_in(self) -> Opt_inRequestBuilder:
        """
        The opt_in property
        """
        from .opt_in.opt_in_request_builder import Opt_inRequestBuilder

        return Opt_inRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def opt_out(self) -> Opt_outRequestBuilder:
        """
        The opt_out property
        """
        from .opt_out.opt_out_request_builder import Opt_outRequestBuilder

        return Opt_outRequestBuilder(self.request_adapter, self.path_parameters)
    

