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
    from .end_of_auction_logo_type_enum import EndOfAuctionLogoTypeEnum

@dataclass
class EndOfAuctionEmailPreferencesType(AdditionalDataHolder, Parsable):
    """
    This container shows the seller's preferences for the end-of-auction email sent to the winning bidder.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This boolean field indicates whether or not the seller is using a customized email to send to winning bidders.
    email_customized: Optional[bool] = None
    # This boolean field indicates whether or not the seller is using a customized logo in the emails that are sent to winning bidders.
    logo_customized: Optional[bool] = None
    # This enum indicates the type of logo that is used in the email that is sent to winning bidders. See EndOfAuctionLogoTypeEnum type for descriptions of the different logo types.
    logo_type: Optional[EndOfAuctionLogoTypeEnum] = None
    # This field shows the URL path to a seller’s custom logo image that is being used in the email sent to winning bidders. This field is only returned if the seller is using a customized logo in emails.
    logo_url: Optional[str] = None
    # This field shows the body text that is being used if the seller is sending customized emails to winning bidders. The template text has a maximum limit  of 1000 characters.
    template_text: Optional[str] = None
    # This boolean field indicates whether or not the seller is using customized text in the emails that are sent to winning bidders.
    text_customized: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EndOfAuctionEmailPreferencesType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EndOfAuctionEmailPreferencesType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EndOfAuctionEmailPreferencesType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .end_of_auction_logo_type_enum import EndOfAuctionLogoTypeEnum

        from .end_of_auction_logo_type_enum import EndOfAuctionLogoTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "emailCustomized": lambda n : setattr(self, 'email_customized', n.get_bool_value()),
            "logoCustomized": lambda n : setattr(self, 'logo_customized', n.get_bool_value()),
            "logoType": lambda n : setattr(self, 'logo_type', n.get_enum_value(EndOfAuctionLogoTypeEnum)),
            "logoUrl": lambda n : setattr(self, 'logo_url', n.get_str_value()),
            "templateText": lambda n : setattr(self, 'template_text', n.get_str_value()),
            "textCustomized": lambda n : setattr(self, 'text_customized', n.get_bool_value()),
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
        writer.write_bool_value("emailCustomized", self.email_customized)
        writer.write_bool_value("logoCustomized", self.logo_customized)
        writer.write_enum_value("logoType", self.logo_type)
        writer.write_str_value("logoUrl", self.logo_url)
        writer.write_str_value("templateText", self.template_text)
        writer.write_bool_value("textCustomized", self.text_customized)
        writer.write_additional_data_value(self.additional_data)
    

