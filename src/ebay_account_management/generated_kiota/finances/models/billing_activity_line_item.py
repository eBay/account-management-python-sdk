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
    from .discount_detail import DiscountDetail

@dataclass
class BillingActivityLineItem(AdditionalDataHolder, Parsable):
    """
    This type defines the fees, credits, and promotional offers applied to a seller's account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the amount of the fee or credit. The value and currency are always returned. If the buyer is in one country and purchases from an eBay marketplace that uses a different currency, the response also includes the converted-from and converted-to fields, along with the exchange rate.
    amount: Optional[Amount] = None
    # This timestamp indicates the date/time when eBay processed the transaction.
    billing_transaction_date: Optional[str] = None
    # This field provides a unique identifier of the billing transaction. If a seller wants to view details on a specific billing transaction, they can use the <b>actvityId</b> filter and pass in a specific <b>billingTransactionId</b> value.
    billing_transaction_id: Optional[str] = None
    # The value returned in this field will indicate if the billing transaction is a debit against the seller's account, or a credit. A debit is much more prevalent than a credit, but sometimes a listing fee will get reversed and they will get a credit for this fee. Possible values:<br><ul><li><code>DEBIT</code></li><li><code>CREDIT</code></li></ul>
    booking_entry: Optional[str] = None
    # This field describes the type of fee associated with the transaction. An example value is  <code>FinalValueFeeFixedFeePerOrder</code>.
    fee_type: Optional[str] = None
    # This field contains the human-readable description of the fee type associated with the transaction. For example, <code>Final Value Fee</code>.
    fee_type_description: Optional[str] = None
    # The unique identifier of the eBay listing associated with the billing transaction. This field is returned if the fee is associated with a listing.
    listing_id: Optional[str] = None
    # The unique identifier of the eBay order associated with the billing transaction. This field is returned if the fee is associated with an order.
    order_id: Optional[str] = None
    # A list of seller promotional offers applicable for the billing transaction.
    promotional_offers: Optional[list[DiscountDetail]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BillingActivityLineItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BillingActivityLineItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BillingActivityLineItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .discount_detail import DiscountDetail

        from .amount import Amount
        from .discount_detail import DiscountDetail

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "billingTransactionDate": lambda n : setattr(self, 'billing_transaction_date', n.get_str_value()),
            "billingTransactionId": lambda n : setattr(self, 'billing_transaction_id', n.get_str_value()),
            "bookingEntry": lambda n : setattr(self, 'booking_entry', n.get_str_value()),
            "feeType": lambda n : setattr(self, 'fee_type', n.get_str_value()),
            "feeTypeDescription": lambda n : setattr(self, 'fee_type_description', n.get_str_value()),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "promotionalOffers": lambda n : setattr(self, 'promotional_offers', n.get_collection_of_object_values(DiscountDetail)),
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
        writer.write_object_value("amount", self.amount)
        writer.write_str_value("billingTransactionDate", self.billing_transaction_date)
        writer.write_str_value("billingTransactionId", self.billing_transaction_id)
        writer.write_str_value("bookingEntry", self.booking_entry)
        writer.write_str_value("feeType", self.fee_type)
        writer.write_str_value("feeTypeDescription", self.fee_type_description)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_str_value("orderId", self.order_id)
        writer.write_collection_of_object_values("promotionalOffers", self.promotional_offers)
        writer.write_additional_data_value(self.additional_data)
    

