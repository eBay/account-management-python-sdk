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
    from .buyer_with_id import BuyerWithId
    from .earnings_summary import EarningsSummary
    from .order_summary import OrderSummary

@dataclass
class OrderEarning(AdditionalDataHolder, Parsable):
    """
    This type defines the earnings details for a single order. It includes information associated with the order, such as an informatiuon about the buyer, an order summary, and an order earnings summary.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Information about the buyer associated with the order. Includes buyer name and public user id.
    buyer: Optional[BuyerWithId] = None
    # The date the order was created and payment was successful.
    order_creation_date: Optional[str] = None
    # This container defines a summarized view of earnings information derived from one order. It provides aggregated financial values for order earnings, gross amount, expenses, and refunds. Order earnings includes earnings after deducting expenses and refunds from the gross amount.
    order_earnings_summary: Optional[EarningsSummary] = None
    # The unique identifier of the order.
    order_id: Optional[str] = None
    # The date when the order was last modified.
    order_last_modified_date: Optional[str] = None
    # The container for order cost details, including line item subtotal, shipping and handling, seller-collected taxes, and any seller applied discounts. Always provided in the listing currency.
    order_summary: Optional[OrderSummary] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderEarning:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderEarning
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderEarning()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .buyer_with_id import BuyerWithId
        from .earnings_summary import EarningsSummary
        from .order_summary import OrderSummary

        from .buyer_with_id import BuyerWithId
        from .earnings_summary import EarningsSummary
        from .order_summary import OrderSummary

        fields: dict[str, Callable[[Any], None]] = {
            "buyer": lambda n : setattr(self, 'buyer', n.get_object_value(BuyerWithId)),
            "orderCreationDate": lambda n : setattr(self, 'order_creation_date', n.get_str_value()),
            "orderEarningsSummary": lambda n : setattr(self, 'order_earnings_summary', n.get_object_value(EarningsSummary)),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "orderLastModifiedDate": lambda n : setattr(self, 'order_last_modified_date', n.get_str_value()),
            "orderSummary": lambda n : setattr(self, 'order_summary', n.get_object_value(OrderSummary)),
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
        writer.write_object_value("buyer", self.buyer)
        writer.write_str_value("orderCreationDate", self.order_creation_date)
        writer.write_object_value("orderEarningsSummary", self.order_earnings_summary)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("orderLastModifiedDate", self.order_last_modified_date)
        writer.write_object_value("orderSummary", self.order_summary)
        writer.write_additional_data_value(self.additional_data)
    

