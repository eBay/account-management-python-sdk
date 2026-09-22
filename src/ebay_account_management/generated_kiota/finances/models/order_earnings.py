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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .order_earning import OrderEarning

@dataclass
class OrderEarnings(AdditionalDataHolder, Parsable):
    """
    The base response type of the <b>getOrderEarnings</b> method, which includes pagination output fields and a collection of orders that match the request criteria.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The URI for the current page of results.
    href: Optional[str] = None
    # The maximum number of order earnings records returned in a single page of results.
    limit: Optional[int] = None
    # The URI for the next page of results. This field is only returned if there is a next page of results to retrieve.
    next: Optional[str] = None
    # The number of order earnings records skipped before returning the current page of results.
    offset: Optional[int] = None
    # The list of order earnings records returned in the current page of results. This array will be returned as empty if no orders match the request criteria.
    orders: Optional[list[OrderEarning]] = None
    # The URI for the previous page of results. This field is only returned if there is a previous page of results to retrieve.
    prev: Optional[str] = None
    # The total number of order earnings records that match the request criteria.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderEarnings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderEarnings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderEarnings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .order_earning import OrderEarning

        from .order_earning import OrderEarning

        fields: dict[str, Callable[[Any], None]] = {
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "orders": lambda n : setattr(self, 'orders', n.get_collection_of_object_values(OrderEarning)),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("href", self.href)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_collection_of_object_values("orders", self.orders)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

