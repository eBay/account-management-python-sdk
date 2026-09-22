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
    from .amount import Amount

@dataclass
class OrderSummary(AdditionalDataHolder, Parsable):
    """
    This type provides order cost details, including line item subtotal, shipping and handling, seller-collected taxes, and any seller applied discounts. Always provided in the listing currency.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The total amount of item-level promotions or discounts offered by the seller for a sale (order).
    discounts: Optional[Amount] = None
    # The sum of the listing price(s) for all items in the order, before applying any seller discounts.
    item_subtotal: Optional[Amount] = None
    # The total amount of <a href="https://www.ebay.com/help/selling/fees-credits-invoices/taxes-import-charges?id=4121" target="_blank">tax collected by the seller</a> on all sold items for the order.
    seller_collected_taxes: Optional[Amount] = None
    # The total amount collected from the buyer to cover shipping and handling for all items in the order.
    shipping_and_handling_costs: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "discounts": lambda n : setattr(self, 'discounts', n.get_object_value(Amount)),
            "itemSubtotal": lambda n : setattr(self, 'item_subtotal', n.get_object_value(Amount)),
            "sellerCollectedTaxes": lambda n : setattr(self, 'seller_collected_taxes', n.get_object_value(Amount)),
            "shippingAndHandlingCosts": lambda n : setattr(self, 'shipping_and_handling_costs', n.get_object_value(Amount)),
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
        writer.write_object_value("discounts", self.discounts)
        writer.write_object_value("itemSubtotal", self.item_subtotal)
        writer.write_object_value("sellerCollectedTaxes", self.seller_collected_taxes)
        writer.write_object_value("shippingAndHandlingCosts", self.shipping_and_handling_costs)
        writer.write_additional_data_value(self.additional_data)
    

