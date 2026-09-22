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
class Charge(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>charge</b> container, which is an array of one or more charges related to the transfer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of an order cancellation. This field is only applicable and returned if the charge is related to an order cancellation.
    cancellation_id: Optional[str] = None
    # The unique identifier of a case filed against an order. This field is only applicable and returned if the charge is related to a case filed against an order.
    case_id: Optional[str] = None
    # This container shows the net amount of the charge, which is the total amount of the charge minus the total amount of fees credited towards this refund as per eBay policy. It is possible for there to be multiple charges from multiple orders with one transfer. The net aggregate amount for all charges found in the <b>charges</b> array can be found in the <b>transferDetail.totalChargeNetAmount</b> container.
    charge_net_amount: Optional[Amount] = None
    # The unique identifier of an Item Not Received (INR) inquiry filed against an order. This field is only applicable and returned if the charge is related to has an INR inquiry filed against the order.
    inquiry_id: Optional[str] = None
    # The unique identifier of the order that is associated with the charge.
    order_id: Optional[str] = None
    # The unique identifier of a third-party payment dispute filed against an order. This occurs when the buyer files a dispute against the order with their payment provider, and then the dispute comes into eBay's system. This field is only applicable and returned if the charge is related to a third-party payment dispute filed against an order.
    payment_dispute_id: Optional[str] = None
    # The unique identifier of a buyer refund associated with the charge.
    refund_id: Optional[str] = None
    # The unique identifier of an order return. This field is only applicable and returned if the charge is related to an order that was returned by the buyer.
    return_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Charge:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Charge
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Charge()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "cancellationId": lambda n : setattr(self, 'cancellation_id', n.get_str_value()),
            "caseId": lambda n : setattr(self, 'case_id', n.get_str_value()),
            "chargeNetAmount": lambda n : setattr(self, 'charge_net_amount', n.get_object_value(Amount)),
            "inquiryId": lambda n : setattr(self, 'inquiry_id', n.get_str_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "paymentDisputeId": lambda n : setattr(self, 'payment_dispute_id', n.get_str_value()),
            "refundId": lambda n : setattr(self, 'refund_id', n.get_str_value()),
            "returnId": lambda n : setattr(self, 'return_id', n.get_str_value()),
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
        writer.write_str_value("cancellationId", self.cancellation_id)
        writer.write_str_value("caseId", self.case_id)
        writer.write_object_value("chargeNetAmount", self.charge_net_amount)
        writer.write_str_value("inquiryId", self.inquiry_id)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("paymentDisputeId", self.payment_dispute_id)
        writer.write_str_value("refundId", self.refund_id)
        writer.write_str_value("returnId", self.return_id)
        writer.write_additional_data_value(self.additional_data)
    

