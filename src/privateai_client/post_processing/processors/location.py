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
        Process LOCATION_ADDRESS entities by selectively redacting certain components.
        """
        redact_hashs = "#"
        curr_entity = entity["best_label"]

        # validate we are only processing addresses
        if curr_entity != "LOCATION_ADDRESS":
            raise ValueError(
                f"AddressComponentProcessor can't be applied to the {curr_entity} entity."
            )

        # an address without subtypes has no components to redact
        text = entity["text"]
        subtypes = entity.get("analysis_result", {}).get("subtypes", [])
        if not subtypes:
            return text

        offset = entity["location"]["stt_idx"]
        for subtype in sorted(
            subtypes,
            key=lambda s: s.get("location", {}).get("stt_idx", -1),
            reverse=True,
        ):
            if subtype["label"] in self.redact_list and "location" in subtype:
                replacement_text = (
                    redact_hashs * self.replacement_lens[subtype["label"]]
                )

                stt = subtype["location"]["stt_idx"] - offset
                end = subtype["location"]["end_idx"] - offset
                text = text[:stt] + replacement_text + text[end:]
        return text
