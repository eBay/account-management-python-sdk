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
    from .combined_payment_preferences_type import CombinedPaymentPreferencesType
    from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
    from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
    from .set_items_awaiting_payment_preferences_type import SetItemsAwaitingPaymentPreferencesType
    from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

@dataclass
class SetUserPreferencesRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request fields for the seller preferences configuration for eBay services.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is included if the seller wishes to allow combined invoices if the buyer has multiple unpaid orders from the same seller.
    combined_payment_preferences: Optional[CombinedPaymentPreferencesType] = None
    # This container is included if the seller wishes to set or modify the order cut-off time for same-day shipping.
    dispatch_cutoff_time_preference: Optional[DispatchCutoffTimePreferencesType] = None
    # This field is included if the seller wishes to enable or disable the setting that will automatically email the buyer with the tracking number when it becomes available.
    email_shipment_tracking_number_preference: Optional[bool] = None
    # This container is included if the seller wishes to change one or more of the end of auction email preferences.
    end_of_auction_email_preferences: Optional[EndOfAuctionEmailPreferencesType] = None
    # This boolean field is included if the seller wishes to toggle the setting that controls whether or not the seller’s new listings on the eBay UK marketplace will automatically use the Global Shipping Program for international shipping. </br><b>Note</b>: The Global Shipping Program is only available for the eBay UK marketplace, and the seller must be opted into the program, that is <code>offerGlobalShippingProgramPreference = true</code>
    global_shipping_program_listing_preference: Optional[bool] = None
    # This container is included if the seller wishes to change one or more of the items awaiting payment preferences.
    items_awaiting_payment_preferences: Optional[SetItemsAwaitingPaymentPreferencesType] = None
    # This boolean field is included if the seller wishes to toggle the setting that controls whether or not the seller is opted into the Out-of-Stock feature. With this feature, a multiple quantity fixed price listing that runs out of stock will be hidden from eBay search but kept alive. Once the sellers add quantity to the listing, the listing will become active and available again.
    out_of_stock_control_preference: Optional[bool] = None
    # This boolean field is included if the seller wishes to toggle the setting that controls whether or not the buyer is expected to provide a shipping phone number upon checkout. Some shipping carriers require the receiver's phone number.
    purchase_reminder_email_preferences: Optional[bool] = None
    # This boolean indicates whether the seller wishes to require phone numbers for shipping or not.
    required_ship_phone_number_preference: Optional[bool] = None
    # This container is included if the seller wishes to add or modify a FedEx, UPS, and/or US Post Office shipping rate type that is available to the seller. </br><b>Note</b>: This container is only applicable to the eBay US marketplace.
    shipping_carrier_rate_preferences: Optional[ShippingCarrierRatePreferencesType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SetUserPreferencesRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SetUserPreferencesRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SetUserPreferencesRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .combined_payment_preferences_type import CombinedPaymentPreferencesType
        from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
        from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
        from .set_items_awaiting_payment_preferences_type import SetItemsAwaitingPaymentPreferencesType
        from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

        from .combined_payment_preferences_type import CombinedPaymentPreferencesType
        from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
        from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
        from .set_items_awaiting_payment_preferences_type import SetItemsAwaitingPaymentPreferencesType
        from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

        fields: dict[str, Callable[[Any], None]] = {
            "combinedPaymentPreferences": lambda n : setattr(self, 'combined_payment_preferences', n.get_object_value(CombinedPaymentPreferencesType)),
            "dispatchCutoffTimePreference": lambda n : setattr(self, 'dispatch_cutoff_time_preference', n.get_object_value(DispatchCutoffTimePreferencesType)),
            "emailShipmentTrackingNumberPreference": lambda n : setattr(self, 'email_shipment_tracking_number_preference', n.get_bool_value()),
            "endOfAuctionEmailPreferences": lambda n : setattr(self, 'end_of_auction_email_preferences', n.get_object_value(EndOfAuctionEmailPreferencesType)),
            "globalShippingProgramListingPreference": lambda n : setattr(self, 'global_shipping_program_listing_preference', n.get_bool_value()),
            "itemsAwaitingPaymentPreferences": lambda n : setattr(self, 'items_awaiting_payment_preferences', n.get_object_value(SetItemsAwaitingPaymentPreferencesType)),
            "outOfStockControlPreference": lambda n : setattr(self, 'out_of_stock_control_preference', n.get_bool_value()),
            "purchaseReminderEmailPreferences": lambda n : setattr(self, 'purchase_reminder_email_preferences', n.get_bool_value()),
            "requiredShipPhoneNumberPreference": lambda n : setattr(self, 'required_ship_phone_number_preference', n.get_bool_value()),
            "shippingCarrierRatePreferences": lambda n : setattr(self, 'shipping_carrier_rate_preferences', n.get_object_value(ShippingCarrierRatePreferencesType)),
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
        writer.write_object_value("combinedPaymentPreferences", self.combined_payment_preferences)
        writer.write_object_value("dispatchCutoffTimePreference", self.dispatch_cutoff_time_preference)
        writer.write_bool_value("emailShipmentTrackingNumberPreference", self.email_shipment_tracking_number_preference)
        writer.write_object_value("endOfAuctionEmailPreferences", self.end_of_auction_email_preferences)
        writer.write_bool_value("globalShippingProgramListingPreference", self.global_shipping_program_listing_preference)
        writer.write_object_value("itemsAwaitingPaymentPreferences", self.items_awaiting_payment_preferences)
        writer.write_bool_value("outOfStockControlPreference", self.out_of_stock_control_preference)
        writer.write_bool_value("purchaseReminderEmailPreferences", self.purchase_reminder_email_preferences)
        writer.write_bool_value("requiredShipPhoneNumberPreference", self.required_ship_phone_number_preference)
        writer.write_object_value("shippingCarrierRatePreferences", self.shipping_carrier_rate_preferences)
        writer.write_additional_data_value(self.additional_data)
    

