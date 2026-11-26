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
    from .marketplace_id_enum import MarketplaceIdEnum
    from .subscription_type_enum import SubscriptionTypeEnum
    from .time_duration import TimeDuration

@dataclass
class Subscription(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>getSubscription</strong> response container, which defines the subscription types and levels for the seller account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The marketplace with which the subscription is associated.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # The subscription ID.
    subscription_id: Optional[str] = None
    # The subscription level. For example, subscription levels for an eBay store include Starter, Basic, Featured, Anchor, and Enterprise levels.
    subscription_level: Optional[str] = None
    # The kind of entity with which the subscription is associated, such as an eBay store.
    subscription_type: Optional[SubscriptionTypeEnum] = None
    # The term of the subscription plan (typically in months).
    term: Optional[TimeDuration] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Subscription:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Subscription
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Subscription()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketplace_id_enum import MarketplaceIdEnum
        from .subscription_type_enum import SubscriptionTypeEnum
        from .time_duration import TimeDuration

        from .marketplace_id_enum import MarketplaceIdEnum
        from .subscription_type_enum import SubscriptionTypeEnum
        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "subscriptionId": lambda n : setattr(self, 'subscription_id', n.get_str_value()),
            "subscriptionLevel": lambda n : setattr(self, 'subscription_level', n.get_str_value()),
            "subscriptionType": lambda n : setattr(self, 'subscription_type', n.get_enum_value(SubscriptionTypeEnum)),
            "term": lambda n : setattr(self, 'term', n.get_object_value(TimeDuration)),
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
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("subscriptionId", self.subscription_id)
        writer.write_str_value("subscriptionLevel", self.subscription_level)
        writer.write_enum_value("subscriptionType", self.subscription_type)
        writer.write_object_value("term", self.term)
        writer.write_additional_data_value(self.additional_data)
    

