import copy
import json
from typing import Callable

import pytest
import requests
from dateutil.relativedelta import relativedelta

from ..components.pai_responses import AnalyzeTextResponse, TextResponse
from ..post_processing import (
    AddressComponentProcessor,
    AgeEntityBucketProcessor,
    DateBucketProcessor,
    DateComponentProcessor,
    DateShiftProcessor,
    FuzzyMatchEntityProcessor,
    MarkerEntityProcessor,
    MaskEntityProcessor,
    RehydratePIIProcessor,
    SyntheticReplacementProcessor,
    convert_to_text_response,
    deidentify_text,
    process_replacements,
    reidentify_process_text,
)
from ..tests.test_files import test_response_body

EntityProcessor = Callable[[dict], str]


# helper functions
def assert_entity_spans_match(response: TextResponse):
    """
    Assert that each entity's processed location points to its processed text, which may be
    stored without the enclosing brackets of a marker.
    """
    for text, entities in zip(response.processed_text, response.entities):
        for entity in entities:
            location = entity["location"]
            span = text[location["stt_idx_processed"] : location["end_idx_processed"]]
            assert span in (entity["processed_text"], f"[{entity['processed_text']}]")


def make_fake_response(response_body: list[dict]) -> requests.Response:
    """
    Make a fake response that is made by the Requests library

    Arg:
        response_body: a json structured list representing a http response body from the DEID container.
    """
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps(response_body).encode("utf-8")
    return response


# convert to text response
@pytest.mark.parametrize(
    argnames=["response", "unredacted_text"],
    argvalues=[
        (
            test_response_body.processed_text_response_1,
            test_response_body.process_text_1,
        ),
        (
            AnalyzeTextResponse(
                make_fake_response(test_response_body.analyze_response_1)
            ),
            test_response_body.analyze_text_1,
        ),
    ],
)
def test_convert_to_text_response(response, unredacted_text):
    """
    Test that response conversion works as expected.
    """
    if isinstance(response, AnalyzeTextResponse):
        # insert process/text markers into the response
        entity_processors = {
            "AGE": AgeEntityBucketProcessor(bin_size=7),
            "DATE": DateBucketProcessor("month"),
            "DOB": DateComponentProcessor(redact_components=["DAY"]),
        }

        default_processor = MarkerEntityProcessor()

        deidentify_text(
            text=unredacted_text,
            response=response,
            entity_processors=entity_processors,
            default_processor=default_processor,
            convert_response=True,
        )
    # convert response, dict and list[dict] into TextResponse
    response = convert_to_text_response(response)
    assert isinstance(response, TextResponse)


@pytest.mark.parametrize(
    argnames=["response", "error_type", "error_msg"],
    argvalues=[
        (
            AnalyzeTextResponse(
                make_fake_response(test_response_body.analyze_response_1)
            ),
            KeyError,
            "This response has no key 'processed_text'.",
        ),
        (
            test_response_body.analyze_response_1,
            KeyError,
            "This dict has no key 'processed_text'.",
        ),
        (
            (
                {"test_date": 1, "process_test": "Hi my name is James"},
                ["apple", "bannas"],
            ),
            TypeError,
            "input_response is not a list or a dict.",
        ),
    ],
)
def test_convert_to_text_response_errors(response, error_type, error_msg):
    """
    Test converting response that dont meet the test_convert_to_text_response() constructor's requirements.
    """
    with pytest.raises(error_type, match=error_msg):
        convert_to_text_response(response)


# Deidentify text
def test_deidentify_text_no_entities():
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps(
        [
            {
                "entities": [],
                "entities_present": False,
                "characters_processed": 11,
            }
        ]
    ).encode("utf-8")

    text_out = deidentify_text(
        text=["My name is."],
        response=AnalyzeTextResponse(response),
        entity_processors={},
        default_processor=MarkerEntityProcessor(),
    )
    assert text_out == ["My name is."]


def test_deidentify_text_with_default_entities():
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps(
        [
            {
                "entities": [
                    {
                        "text": "John",
                        "location": {"stt_idx": 11, "end_idx": 15},
                        "best_label": "NAME_GIVEN",
                        "labels": {
                            "NAME": 0.9030465483665466,
                            "NAME_GIVEN": 0.8891170620918274,
                        },
                    }
                ],
                "entities_present": True,
                "characters_processed": 16,
            }
        ]
    ).encode("utf-8")

    text_out = deidentify_text(
        text=["My name is John."],
        response=AnalyzeTextResponse(response),
        entity_processors={},
        default_processor=MarkerEntityProcessor(),
    )
    assert text_out == ["My name is [NAME_GIVEN_1]."]


def test_deidentify_text_with_fuzzy_matching():
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps(
        [
            {
                "entities": [
                    {
                        "text": "John",
                        "location": {"stt_idx": 11, "end_idx": 15},
                        "best_label": "NAME_GIVEN",
                        "labels": {
                            "NAME": 0.9030465483665466,
                            "NAME_GIVEN": 0.8891170620918274,
                        },
                    }
                ],
                "entities_present": True,
                "characters_processed": 16,
            }
        ]
    ).encode("utf-8")

    text_out = deidentify_text(
        text=["My name is John."],
        response=AnalyzeTextResponse(response),
        entity_processors={
            "NAME_GIVEN": FuzzyMatchEntityProcessor(
                known_words_list=("Josh",),
                threshold=2,
                strategy="BLOCK",
                process_type="MASK",
            )
        },
        default_processor=MarkerEntityProcessor(),
    )
    assert text_out == ["My name is ####."]


# Mask processors
def test_mask_processor():
    entity_text = "John"
    entity = {
        "text": entity_text,
        "location": {"stt_idx": 11, "end_idx": 15},
        "best_label": "NAME_GIVEN",
    }
    processor = MaskEntityProcessor(masking_character="^")
    masked_entity = processor(entity)
    assert masked_entity == "^" * len(entity_text)


# Marker processor
def test_marker_processor():
    entity_1 = {
        "text": "John",
        "best_label": "NAME_GIVEN",
    }

    entity_2 = {
        "text": "France",
        "best_label": "LOCATION_COUNTRY",
    }

    entity_3 = {
        "text": "Josh",
        "best_label": "NAME_GIVEN",
    }
    processor = MarkerEntityProcessor()
    markers = [processor(e) for e in [entity_1, entity_2, entity_3]]
    assert markers == ["[NAME_GIVEN_1]", "[LOCATION_COUNTRY_1]", "[NAME_GIVEN_2]"]


# Fuzzy match processor
@pytest.mark.parametrize(
    argnames=[
        "entity_text",
        "known_words_list",
        "threshold",
        "strategy",
        "process_type",
        "masking_character",
        "ignore_casing",
        "processed_text",
    ],
    argvalues=[
        ("Josh", ["John", "Peter"], 2, "BLOCK", "MASK", "#", True, "####"),
        ("Ian", ["John", "Peter"], 2, "BLOCK", "MASK", "#", True, "Ian"),
        ("Josh", ["John", "Peter"], 2, "ALLOW", "MASK", "#", True, "Josh"),
        ("Ian", ["John", "Peter"], 2, "ALLOW", "MASK", "#", True, "###"),
        ("Josh", ["John", "Peter"], 2, "BLOCK", "MARKER", "#", True, "[NAME_GIVEN_1]"),
        ("Josh", ["JOSH", "Peter"], 2, "BLOCK", "MARKER", "#", False, "Josh"),
    ],
)
def test_fuzzy_match_entity_processor(
    entity_text,
    known_words_list,
    threshold,
    strategy,
    process_type,
    masking_character,
    ignore_casing,
    processed_text,
):
    processor = FuzzyMatchEntityProcessor(
        known_words_list=known_words_list,
        threshold=threshold,
        strategy=strategy,
        process_type=process_type,
        masking_character=masking_character,
        ignore_casing=ignore_casing,
    )
    entity = {"text": entity_text, "best_label": "NAME_GIVEN"}
    assert processor(entity) == processed_text


@pytest.mark.parametrize(
    argnames=[
        "known_words_list",
        "threshold",
        "strategy",
        "process_type",
        "masking_character",
        "ignore_casing",
        "error_str",
    ],
    argvalues=[
        (
            {"NAME": ["JOHN"]},
            2,
            "BLOCK",
            "MASK",
            "#",
            True,
            "Invalid value for known_words_list. Accepted are list, tuple or set of strings.",
        ),
        (
            ["John", 25],
            2,
            "BLOCK",
            "MASK",
            "#",
            True,
            "Invalid value for known_words_list. Accepted are list, tuple or set of strings.",
        ),
        (
            ["John", "Peter"],
            "two",
            "BLOCK",
            "MASK",
            "#",
            True,
            "Invalid value for threshold. Accepted value is a positive integer.",
        ),
        (
            ["John", "Peter"],
            0,
            "BLOCK",
            "MASK",
            "#",
            True,
            "Invalid value for threshold. Accepted value is a positive integer.",
        ),
        (
            ["John", "Peter"],
            2,
            "ENABLE",
            "MASK",
            "#",
            True,
            "Invalid value for strategy. Accepted values: 'BLOCK' and 'ALLOW'",
        ),
        (
            ["John", "Peter"],
            2,
            "ALLOW",
            "HIDE",
            "#",
            True,
            "Invalid value for process_type. Accepted values: 'MARKER' and 'MASK'",
        ),
        (
            ["John", "Peter"],
            2,
            "BLOCK",
            "MARKER",
            [],
            True,
            "Invalid value for masking_character. Accepted value is a valid string",
        ),
        (
            ["JOSH", "Peter"],
            2,
            "BLOCK",
            "MARKER",
            "#",
            "ignore",
            "Invalid value for ignore_casing. Accepted values: True and False",
        ),
    ],
)
def test_fuzzy_match_processor_invalid_attrs(
    known_words_list,
    threshold,
    strategy,
    process_type,
    masking_character,
    ignore_casing,
    error_str,
):
    with pytest.raises(ValueError, match=error_str):
        FuzzyMatchEntityProcessor(
            known_words_list=known_words_list,
            threshold=threshold,
            strategy=strategy,
            process_type=process_type,
            masking_character=masking_character,
            ignore_casing=ignore_casing,
        )


# Synthetic replacement processor
def test_synthetic_replacement_processor():
    entity = {
        "text": "John",
        "best_label": "NAME_GIVEN",
        "synthetic_text": "Michael",
    }
    processor = SyntheticReplacementProcessor()
    assert processor(entity) == "Michael"


def test_synthetic_replacement_processor_missing_synthetic_text():
    entity = {
        "text": "John",
        "best_label": "NAME_GIVEN",
    }
    processor = SyntheticReplacementProcessor()
    with pytest.raises(ValueError, match="does not have a `synthetic_text` field"):
        processor(entity)


def test_deidentify_text_with_synthetic_replacements():
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps(
        [
            {
                "entities": [
                    {
                        "text": "John",
                        "location": {"stt_idx": 11, "end_idx": 15},
                        "best_label": "NAME_GIVEN",
                        "labels": {
                            "NAME_GIVEN": 0.9202193021774292,
                            "NAME": 0.9011530876159668,
                        },
                        "coreference_id": "0a82c40c-77cc-42a1-8c3b-5006ddcdc668",
                        "synthetic_text": "Ezekiel",
                    },
                    {
                        "text": "France",
                        "location": {"stt_idx": 27, "end_idx": 33},
                        "best_label": "LOCATION_COUNTRY",
                        "labels": {
                            "LOCATION_COUNTRY": 0.9462521076202393,
                            "LOCATION": 0.9141559600830078,
                        },
                        "coreference_id": "90f6c359-fdbf-4214-a40d-7952a95b7dd5",
                    },
                ],
                "entities_present": True,
                "characters_processed": 34,
                "languages_detected": {"en": 0.9607678651809692},
            }
        ]
    ).encode("utf-8")

    text_out = deidentify_text(
        text=["My name is John. I live in France."],
        response=AnalyzeTextResponse(response),
        entity_processors={"NAME_GIVEN": SyntheticReplacementProcessor()},
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == ["My name is Ezekiel. I live in ######."]


# Age Bucketing Entity
@pytest.mark.parametrize(
    argnames=["entity", "bucket_size", "text_processed"],
    argvalues=[
        (
            test_response_body.age_repsonse_1[0]["entities"][0],
            5,
            "[30-34]",
        ),
        (
            test_response_body.age_repsonse_1[0]["entities"][0],
            2,
            "[32-33]",
        ),
        (
            test_response_body.age_repsonse_1[0]["entities"][0],
            3,
            "[30-32]",
        ),
        (
            test_response_body.age_repsonse_2[0]["entities"][0],
            3,
            "[%-%]",
        ),
    ],
)
def test_age_bucket_processor(
    entity: list[dict], bucket_size: int, text_processed: str
):
    """
    Testing the age bucketing post-processor.

    Args:
        entity: a list of entities found by the DEID container.
        bucket_size: the size of a bucket in years
        text_processed: the expected output text from the AgeEntityBucketProcessor() function
    """
    processor = AgeEntityBucketProcessor(bin_size=bucket_size)
    assert processor(entity) == text_processed


def test_deidentify_text_with_age_bucketing():
    """
    Test de-identifying text and age bucketing post-processors.
    """
    response = make_fake_response(test_response_body.age_repsonse_1)

    text_out = deidentify_text(
        text=["A 32-year old wants to travel."],
        response=AnalyzeTextResponse(response),
        entity_processors={"AGE": AgeEntityBucketProcessor(bin_size=5)},
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == ["A [30-34]-year old wants to travel."]


# Date Shifting Entity
@pytest.mark.parametrize(
    argnames=["entity", "date_offset", "operator", "text_processed"],
    argvalues=[
        (
            test_response_body.date_response_1[0]["entities"][0],
            relativedelta(days=1),
            "add",
            "[1990-01-02]",
        ),
        (
            test_response_body.date_response_1[0]["entities"][0],
            relativedelta(days=1),
            "subtract",
            "[1989-12-31]",
        ),
    ],
)
def test_date_shifting_processor(
    entity: list[dict], date_offset: relativedelta, operator: str, text_processed: str
):
    """
    Testing the date shifting post-processor.

    Args:
        entity: a list of entities found by the DEID container.
        date_offset: the amount of time to change the date by.
        operator: whether to 'add' or 'subtract' the date offset.
        text_processed: the expected output text from the DateShiftProcessor() function
    """
    processor = DateShiftProcessor(date_offset, operator)
    assert processor(entity) == text_processed


def test_date_shifting_processor_wrong_arg():
    """
    Test passing the date shifting post-processor an incorrect argument.
    """
    offset = relativedelta(months=3)
    # checking error handling
    error_msg = (
        "The operation minus does not exist. Unable to initialize DateShiftProcessor."
    )
    with pytest.raises(ValueError, match=error_msg):
        DateShiftProcessor(offset, "minus")


def test_deidentify_text_with_date_shifting():
    """
    Test de-identifying text and date shifting post-processors.
    """
    response = make_fake_response(test_response_body.date_response_1)

    text_out = deidentify_text(
        text=["today is 1990-01-01."],
        response=AnalyzeTextResponse(response),
        entity_processors={
            "DOB": DateShiftProcessor(date_offset=relativedelta(months=3)),
            "DATE": DateShiftProcessor(date_offset=relativedelta(months=3)),
        },
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == ["today is [1990-04-01]."]


# Date Bucketing Entity
@pytest.mark.parametrize(
    argnames=["entity", "date_bin", "text_processed"],
    argvalues=[
        (
            test_response_body.date_response_1[0]["entities"][0],
            "decade",
            "[1990-01-01 to 1999-12-31]",
        ),
        (
            test_response_body.date_response_1[0]["entities"][0],
            "year",
            "[1990-01-01 to 1990-12-31]",
        ),
        (
            test_response_body.date_response_1[0]["entities"][0],
            "month",
            "[1990-01-01 to 1990-01-31]",
        ),
    ],
)
def test_date_bucketing_processor(
    entity: list[dict], date_bin: str, text_processed: str
):
    """
    Testing the date bucketing post-processor.

    Args:
        entity: a list of entities found by the DEID container.
        date_bin: a time horizon to bucket dates into, such as month, year, decade.
        text_processed: the expected output text from the DateBucketProcessor() function
    """
    processor = DateBucketProcessor(date_bin)
    assert processor(entity) == text_processed


def test_date_bucketing_processor_wrong_arg():
    """
    Test passing the date bucketing post-processor an incorrect argument.
    """
    # checking error handling
    error_msg = "ate_bin value: millennia is not a valid value. Unable to initialize DateBucketProcessor."
    with pytest.raises(ValueError, match=error_msg):
        DateBucketProcessor("millennia")


def test_deidentify_text_with_date_bucketing():
    """
    Test de-identifying text and date bucketing post-processors.
    """
    response = make_fake_response(test_response_body.date_response_1)

    text_out = deidentify_text(
        text=["today is 1990-01-01."],
        response=AnalyzeTextResponse(response),
        entity_processors={
            "DOB": DateBucketProcessor(date_bin="year"),
            "DATE": DateBucketProcessor(date_bin="year"),
        },
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == ["today is [1990-01-01 to 1990-12-31]."]


# Selective Date Component Redaction Entity
@pytest.mark.parametrize(
    argnames=["entity", "redact_date_comps", "text_processed"],
    argvalues=[
        (
            test_response_body.date_response_1[0]["entities"][0],
            ["DAY"],
            "1990-01-01",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["DAY"],
            "1990-01-##",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["MONTH"],
            "1990-##-01",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["YEAR"],
            "####-01-01",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["DAY", "MONTH"],
            "1990-##-##",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["DAY", "YEAR"],
            "####-01-##",
        ),
        (
            test_response_body.date_response_2[0]["entities"][0],
            ["DAY", "MONTH", "YEAR"],
            "####-##-##",
        ),
    ],
)
def test_date_component_processor(
    entity: list[dict], redact_date_comps: list[str], text_processed: str
):
    """
    Testing the selective date redaction post-processor.

    Args:
        entity: a list of entities found by the DEID container.
        redact_date_comps: a list of date components to redact.
        text_processed: the expected output text from the DateComponentProcessor() function
    """
    processor = DateComponentProcessor(redact_date_comps)
    assert processor(entity) == text_processed


def test_deidentify_text_with_date_comp_redaction():
    """
    Test de-identifying text and selective date redation post-processors.
    """
    response = make_fake_response(test_response_body.date_response_2)

    text_out = deidentify_text(
        text=["today is 1990-01-01."],
        response=AnalyzeTextResponse(response),
        entity_processors={
            "DATE": DateComponentProcessor(redact_components=["DAY"]),
            "DOB": DateComponentProcessor(redact_components=["DAY"]),
        },
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == ["today is 1990-01-##."]


# Selective Address Component Redaction Entity
# each redacted component is replaced by a fixed-length run of "#"
ADDRESS_STREET_MASK = "########"
ADDRESS_CITY_MASK = "########"
ADDRESS_STATE_MASK = "#####"
ADDRESS_COUNTRY_MASK = "#####"
ADDRESS_ZIP_MASK = "######"


@pytest.mark.parametrize(
    argnames=["redact_components", "text_processed"],
    argvalues=[
        (
            ["LOCATION_ADDRESS_STREET"],
            f"{ADDRESS_STREET_MASK}, Atlanta, Georgia 40234",
        ),
        (["LOCATION_CITY"], f"123 Fake St, {ADDRESS_CITY_MASK}, Georgia 40234"),
        (["LOCATION_STATE"], f"123 Fake St, Atlanta, {ADDRESS_STATE_MASK} 40234"),
        (["LOCATION_ZIP"], f"123 Fake St, Atlanta, Georgia {ADDRESS_ZIP_MASK}"),
        (
            ["LOCATION_CITY", "LOCATION_ZIP"],
            f"123 Fake St, {ADDRESS_CITY_MASK}, Georgia {ADDRESS_ZIP_MASK}",
        ),
        (
            [
                "LOCATION_ADDRESS_STREET",
                "LOCATION_CITY",
                "LOCATION_STATE",
                "LOCATION_ZIP",
            ],
            f"{ADDRESS_STREET_MASK}, {ADDRESS_CITY_MASK}, {ADDRESS_STATE_MASK} {ADDRESS_ZIP_MASK}",
        ),
        # LOCATION_COUNTRY is valid but absent from the address, so nothing changes
        (["LOCATION_COUNTRY"], "123 Fake St, Atlanta, Georgia 40234"),
        ([], "123 Fake St, Atlanta, Georgia 40234"),
    ],
)
def test_address_component_processor(redact_components: list[str], text_processed: str):
    """
    Testing the selective address component redaction post-processor.

    Args:
        redact_components: a list of address components to redact.
        text_processed: the expected output text from the AddressComponentProcessor() function
    """
    entity = test_response_body.address_response_1[0]["entities"][0]
    processor = AddressComponentProcessor(redact_components)
    assert processor(entity) == text_processed


def test_address_component_processor_skips_subtypes_without_location():
    """
    Subtypes without a location can't be replaced in place, so they are left untouched.
    """
    entity = copy.deepcopy(test_response_body.address_response_1[0]["entities"][0])
    for subtype in entity["analysis_result"]["subtypes"]:
        if subtype["label"] == "LOCATION_CITY":
            del subtype["location"]

    processor = AddressComponentProcessor(["LOCATION_CITY", "LOCATION_ZIP"])
    assert processor(entity) == f"123 Fake St, Atlanta, Georgia {ADDRESS_ZIP_MASK}"


@pytest.mark.parametrize(
    argnames=["label", "text", "text_processed"],
    argvalues=[
        ("LOCATION_ADDRESS_STREET", "123 Fake St", ADDRESS_STREET_MASK),
        ("LOCATION_CITY", "Atlanta", ADDRESS_CITY_MASK),
        ("LOCATION_STATE", "Georgia", ADDRESS_STATE_MASK),
        ("LOCATION_COUNTRY", "USA", ADDRESS_COUNTRY_MASK),
        ("LOCATION_ZIP", "40234", ADDRESS_ZIP_MASK),
    ],
)
def test_address_component_processor_standalone_entity(
    label: str, text: str, text_processed: str
):
    """
    Location component entities found outside a full address are replaced with their mask.
    """
    processor = AddressComponentProcessor(["LOCATION_CITY"])
    assert processor({"best_label": label, "text": text}) == text_processed


@pytest.mark.xfail(
    raises=KeyError,
    strict=True,
    reason="LOCATION_ADDRESS has no entry in replacement_lens",
)
def test_address_component_processor_address_without_analysis_result():
    """
    An address without an analysis_result has no subtypes to redact individually.
    """
    processor = AddressComponentProcessor(["LOCATION_CITY"])
    processor(
        {
            "best_label": "LOCATION_ADDRESS",
            "text": "123 Fake St, Atlanta, Georgia 40234",
        }
    )


def test_address_component_processor_repeated_calls():
    """
    Replacements are not numbered, so the same address always produces the same output.
    """
    entity = test_response_body.address_response_1[0]["entities"][0]
    processor = AddressComponentProcessor(["LOCATION_CITY", "LOCATION_ZIP"])
    expected = f"123 Fake St, {ADDRESS_CITY_MASK}, Georgia {ADDRESS_ZIP_MASK}"

    assert processor(entity) == expected
    assert processor(entity) == expected
    assert (
        processor({"best_label": "LOCATION_CITY", "text": "Atlanta"})
        == ADDRESS_CITY_MASK
    )


def test_address_component_processor_does_not_require_coreference_id():
    """
    The processor doesn't track coreference, so entities without a coreference_id work.
    """
    entity = test_response_body.address_response_1[0]["entities"][0]
    assert "coreference_id" not in entity
    processor = AddressComponentProcessor(["LOCATION_ZIP"])
    assert processor(entity) == f"123 Fake St, Atlanta, Georgia {ADDRESS_ZIP_MASK}"


@pytest.mark.parametrize(
    argnames="redact_components",
    argvalues=[
        ["LOCATION_ADDRESS"],
        ["LOCATION"],
        ["CITY"],
        ["LOCATION_CITY", "DAY"],
    ],
)
def test_address_component_processor_invalid_component(redact_components: list[str]):
    """
    Only address subcomponents can be selected for redaction.
    """
    with pytest.raises(ValueError, match="is not a valid location component"):
        AddressComponentProcessor(redact_components)


@pytest.mark.parametrize(argnames="label", argvalues=["NAME", "DOB", "LOCATION"])
def test_address_component_processor_wrong_entity(label: str):
    """
    The processor refuses to process non-address entities.
    """
    processor = AddressComponentProcessor(["LOCATION_CITY"])
    with pytest.raises(ValueError, match="can't be applied to the"):
        processor({"best_label": label, "text": "Bob"})


def test_deidentify_text_with_address_comp_redaction():
    """
    Test de-identifying text and selective address redaction post-processors.
    """
    response = make_fake_response(test_response_body.address_response_1)

    text_out = deidentify_text(
        text=["I live at 123 Fake St, Atlanta, Georgia 40234."],
        response=AnalyzeTextResponse(response),
        entity_processors={
            "LOCATION_ADDRESS": AddressComponentProcessor(
                ["LOCATION_ADDRESS_STREET", "LOCATION_ZIP"]
            ),
        },
        default_processor=MaskEntityProcessor(),
    )
    assert text_out == [
        f"I live at {ADDRESS_STREET_MASK}, Atlanta, Georgia {ADDRESS_ZIP_MASK}."
    ]


# Re-process Redacted Text from TextProcess
@pytest.mark.parametrize(
    argnames=["response_json", "entity_processors", "text_processed"],
    argvalues=[
        (
            [test_response_body.processed_text_response_3[9]],
            {"DOB": DateBucketProcessor(date_bin="year")},
            "Caller: My date of birth is [1988-01-01 to 1988-12-31]. And my medicaid card expires on [DATE_1]",
        ),
        (
            [test_response_body.processed_text_response_3[9]],
            {
                "DOB": DateBucketProcessor(date_bin="year"),
                "DATE": DateComponentProcessor(redact_components=["DAY"]),
            },
            "Caller: My date of birth is [1988-01-01 to 1988-12-31]. And my medicaid card expires on 2024-06-##",
        ),
        (
            [test_response_body.processed_text_response_3[21]],
            {"AGE": AgeEntityBucketProcessor(bin_size=5)},
            "Caller: I'm [35-39] and have no major medical concerns. I just have a [CONDITION_3].",
        ),
        (
            # SyntheticReplacementProcessor can't process TextResponses, so DATE is left as-is
            [test_response_body.processed_text_response_3[9]],
            {
                "DOB": DateBucketProcessor(date_bin="year"),
                "DATE": SyntheticReplacementProcessor(),
            },
            "Caller: My date of birth is [1988-01-01 to 1988-12-31]. And my medicaid card expires on [DATE_1]",
        ),
        (
            # Post-process redacted text by reinserting PII
            [test_response_body.processed_text_response_3[0]],
            {"OCCUPATION": RehydratePIIProcessor()},
            "Operator: Thanks for calling [ORGANIZATION_1], my name is [NAME_1]. May I ask who I'm speaking with today?",
        ),
    ],
)
def test_post_redacted_text(
    response_json: list[dict],
    entity_processors: dict[str, EntityProcessor],
    text_processed: str,
):
    """
    Test post-processing of TextResponses.

    Args:
        response_json: a json structured list representing a http response body from the DEID container.
        entity_processors: a dictionary associating entity processors with entities.
        text_processed: the expected output text from the post_redacted_text() function
    """
    process_text_response = TextResponse(make_fake_response(response_json))
    response_before = copy.deepcopy(process_text_response)

    # start post-processing of the text response
    reprocessed_redaction = process_replacements(
        process_text_response, entity_processors
    )

    # test the transformations were done correctly
    assert text_processed == reprocessed_redaction[0]
    # also ensure that the response changed
    assert process_text_response.processed_text != response_before.processed_text
    assert process_text_response.entities != response_before.entities
    # ensure entity locations point to their (bracket-less) processed text
    assert_entity_spans_match(process_text_response)


@pytest.mark.parametrize(
    argnames=["response_json", "entity_processors", "texts_processed"],
    argvalues=[
        (
            # full process/text response (list of text blocks with text span locations)
            test_response_body.processed_text_response_3,
            {
                "OCCUPATION": RehydratePIIProcessor(),
                "DOB": DateBucketProcessor(date_bin="year"),
                "AGE": AgeEntityBucketProcessor(bin_size=5),
            },
            {
                0: "Operator: Thanks for calling [ORGANIZATION_1], my name is [NAME_1]. May I ask who I'm speaking with today?",
                9: "Caller: My date of birth is [1988-01-01 to 1988-12-31]. And my medicaid card expires on [DATE_1]",
                21: "Caller: I'm [35-39] and have no major medical concerns. I just have a [CONDITION_3].",
            },
        ),
        (
            # process/files/base64 response (single object with PDF bounding box locations),
            # wrapped in a list as when loading a saved response into a TextResponse
            [test_response_body.processed_file_base64_response_1],
            {
                "AGE": AgeEntityBucketProcessor(bin_size=5),
                "DOB": DateBucketProcessor(date_bin="year"),
                "NAME_MEDICAL_PROFESSIONAL": RehydratePIIProcessor(),
            },
            {
                0: "Patient [NAME_1] is [40-44] years old, born [1981-01-01 to 1981-12-31]. Seen by Dr. Smith on [DATE_1].",
            },
        ),
    ],
    ids=["process_text", "process_files_base64"],
)
def test_post_redacted_text_endpoint_responses(
    response_json: list[dict],
    entity_processors: dict[str, EntityProcessor],
    texts_processed: dict[int, str],
):
    """
    Test post-processing of full responses returned by the process/text and process/files/base64 endpoints.

    Args:
        response_json: a json structured list representing a http response body from the DEID container.
        entity_processors: a dictionary associating entity processors with entities.
        texts_processed: the expected output text from the post_redacted_text() function, keyed by text block index.
    """
    response = TextResponse(make_fake_response(response_json))
    response_before = copy.deepcopy(response)

    # start post-processing of the response
    reprocessed_redaction = process_replacements(response, entity_processors)

    # test the transformations were done correctly
    assert len(reprocessed_redaction) == len(response_json)
    for blk_idx, text_processed in texts_processed.items():
        assert reprocessed_redaction[blk_idx] == text_processed
    # also ensure that the response changed
    assert response.processed_text == reprocessed_redaction
    assert response.processed_text != response_before.processed_text
    assert response.entities != response_before.entities
    # ensure entity locations point to their (bracket-less) processed text
    assert_entity_spans_match(response)


# Rehydrate PII into Text
@pytest.mark.parametrize(
    argnames=["response", "text_processed"],
    argvalues=[
        (
            test_response_body.processed_text_response_1,
            test_response_body.process_text_1[0],
        ),
        (
            test_response_body.processed_text_response_2,
            test_response_body.process_text_1[0],
        ),
    ],
)
def test_rehydrate_PII_text(response: list[dict], text_processed: str):
    """
    Test for placing PII data back into a redacted text using the process/text endpoint response (TextResponse).

    Args:
        response: a json structured list representing a http response body from the DEID container.
        text_processed: the expected output text from the reidentify_process_text() function
    """
    process_text_response = make_fake_response(response)

    text_out = reidentify_process_text(response=TextResponse(process_text_response))
    assert text_out == [text_processed]


@pytest.mark.parametrize(
    argnames=["text", "response_json", "entity_processors", "default_processor"],
    argvalues=[
        (
            test_response_body.analyze_text_1,
            test_response_body.analyze_response_1,
            {"AGE": AgeEntityBucketProcessor(bin_size=5)},
            MaskEntityProcessor(),
        ),
        (
            test_response_body.analyze_text_1,
            test_response_body.analyze_response_1,
            {
                "AGE": AgeEntityBucketProcessor(bin_size=7),
                "DATE": DateBucketProcessor("month"),
                "DOB": DateComponentProcessor(redact_components=["DAY"]),
            },
            MarkerEntityProcessor(),
        ),
    ],
)
def test_analyze_deidentify_rehydrate_PII(
    text: list[str],
    response_json: list[dict],
    entity_processors: dict[str, EntityProcessor],
    default_processor: EntityProcessor,
):
    """
    Test redacting text using the analyze/text endpoint response (AnalyzeResponse) and rehydrating
    the redacted processed text in the converted AnalyzeResponse back into the original text.

    Args:
        text: the original text that needs to be redacted.
        response_json: a json response returned by the analyze/text endpoint.
        entity_processors: a dictionary associating entity processors with entities.
        default_processor: the processor to use if an entity doesn't have an explicit entity processor associated
            with it.
    """
    response = AnalyzeTextResponse(make_fake_response(response_json))

    redacted_text_out = deidentify_text(
        text=text,
        response=response,
        entity_processors=entity_processors,
        default_processor=default_processor,
        convert_response=True,
    )

    assert_entity_spans_match(response.to_text_response())
    rehydrated_text_out = reidentify_process_text(response)

    assert text == rehydrated_text_out
    assert isinstance(redacted_text_out, list) and all(
        isinstance(text_blk, str) for text_blk in redacted_text_out
    )
