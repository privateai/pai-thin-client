from .base_processor import BaseProcessor


class AddressComponentProcessor(BaseProcessor):
    """
    Redact select parts of an address.
    """

    def __init__(self, element_list: list[str]):
        """
        Args:
            element_list: a list of the location entities to redact
        """
        super().__init__()
        self.valid_entities = [
            "LOCATION_ADDRESS_STREET",
            "LOCATION_CITY",
            "LOCATION_STATE",
            "LOCATION_COUNTRY",
            "LOCATION_ZIP",
        ]

        for element in element_list:
            if element not in self.valid_entities:
                raise ValueError(f"{element} is not a valid location component")
        self.redact_list = element_list

        # replacement config
        self.replacement_lens = {
            "LOCATION_ADDRESS_STREET": 8,
            "LOCATION_CITY": 8,
            "LOCATION_STATE": 5,
            "LOCATION_COUNTRY": 5,
            "LOCATION_ZIP": 6,
        }

    def __call__(self, entity: dict):
        """
        Process location entities by selectively redacting certain components.
        """
        redact_hashs = "#"
        curr_entity = entity["best_label"]

        # validate we are only processing locations
        valid_entities_2 = list(self.valid_entities)
        valid_entities_2.append("LOCATION_ADDRESS")
        if curr_entity not in valid_entities_2:
            raise ValueError(
                f"AddressComponentProcessor can't be applied to the {curr_entity} entity."
            )

        # start processing
        if ("analysis_result" in entity) and (curr_entity == "LOCATION_ADDRESS"):
            offset = entity["location"]["stt_idx"]
            text = entity["text"]
            for subtype in sorted(
                entity["analysis_result"]["subtypes"],
                key=lambda s: s.get("location", {}).get("stt_idx", -1),
                reverse=True,
            ):
                if subtype["label"] in self.redact_list and "location" in subtype:
                    # track subtype markers
                    marker_prefix = subtype["label"]
                    replacement_text = (
                        redact_hashs * self.replacement_lens[marker_prefix]
                    )

                    stt = subtype["location"]["stt_idx"] - offset
                    end = subtype["location"]["end_idx"] - offset
                    text = text[:stt] + f"{replacement_text}" + text[end:]
        else:
            marker_prefix = curr_entity
            replacement_text = redact_hashs * self.replacement_lens[marker_prefix]
            text = f"{replacement_text}"
        return text
