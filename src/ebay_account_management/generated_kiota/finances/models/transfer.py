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
    from .funding_source import FundingSource
    from .transfer_detail import TransferDetail

@dataclass
class Transfer(AdditionalDataHolder, Parsable):
    """
    This type is the base response type used by <code>TRANSFER</code> transaction type that is returned in the response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides details about the seller's funding source to reimburse eBay for the transfer, such as a bank account, a credit card, or available seller payout funds.
    funding_source: Optional[FundingSource] = None
    # This timestamp indicates the date/time of the transfer. The following (UTC) format is used: <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code>. For example, <code>2020-08-04T19:09:02.768Z</code>
    transaction_date: Optional[str] = None
    # The amount of the transfer being deducted from the funding source.
    transfer_amount: Optional[Amount] = None
    # This container provides more details about the transfer, including details on the charge(s) associated with the transfer. Multiple charges can be addressed with one transfer.
    transfer_detail: Optional[TransferDetail] = None
    # The unique identifier of the <code>TRANSFER</code> transaction type. This is the same value that was passed into the end of the call URI.
    transfer_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Transfer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Transfer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Transfer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .funding_source import FundingSource
        from .transfer_detail import TransferDetail

        from .amount import Amount
        from .funding_source import FundingSource
        from .transfer_detail import TransferDetail

        fields: dict[str, Callable[[Any], None]] = {
            "fundingSource": lambda n : setattr(self, 'funding_source', n.get_object_value(FundingSource)),
            "transactionDate": lambda n : setattr(self, 'transaction_date', n.get_str_value()),
            "transferAmount": lambda n : setattr(self, 'transfer_amount', n.get_object_value(Amount)),
            "transferDetail": lambda n : setattr(self, 'transfer_detail', n.get_object_value(TransferDetail)),
            "transferId": lambda n : setattr(self, 'transfer_id', n.get_str_value()),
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
        writer.write_object_value("fundingSource", self.funding_source)
        writer.write_str_value("transactionDate", self.transaction_date)
        writer.write_object_value("transferAmount", self.transfer_amount)
        writer.write_object_value("transferDetail", self.transfer_detail)
        writer.write_str_value("transferId", self.transfer_id)
        writer.write_additional_data_value(self.additional_data)
    

