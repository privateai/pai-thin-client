## [4.6.0]
### Added
- Added ner_files_base64() and ner_files_uri() to client to access the NER files endpoint 
- Support for synthetic replacements in analyze/text route
- `SyntheticReplacementProcessor`: A predefined processor used to replace entities with synthetic text
- Added post-processors for age entities (`AGE`):
    * `AgeEntityBucketProcessor`: bins ages into fixed-size buckets starting at zero, e.g. `32` becomes `[30-34]` with a `bin_size` of 5.
- Added post-processors for date entities (`DATE`, `DATE_OF_DEATH`, `DOB`):
    * `DateShiftProcessor`: shifts dates forward or backward by a `relativedelta` offset.
    * `DateBucketProcessor`: bins dates by `decade`, `year` or `month`, e.g. `1990-01-01` becomes `[1990-01-01 to 1990-12-31]` when binned by year.
    * `DateComponentProcessor`: redacts selected date components (`DAY`, `MONTH`, `YEAR`), e.g. `1990-01-01` becomes `1990-01-##` when redacting the day.
- Added post-processors for location entities (`LOCATION_ADDRESS`):
    * `AddressComponentProcessor`: redacts selected parts of an address (`LOCATION_ADDRESS_STREET`, `LOCATION_CITY`, `LOCATION_STATE`, `LOCATION_COUNTRY`, `LOCATION_ZIP`) with a fixed-length mask, e.g. `123 Fake St, Atlanta, Georgia 40234` becomes `123 Fake St, ########, Georgia ######` when redacting the city and ZIP.
- Added post-processing of process text responses (`TextResponse`):
    * `process_replacements()`: applies entity processors to the `processed_text` of a `TextResponse`, updating each entity's `stt_idx_processed`/`end_idx_processed` and `processed_text` in the response. Entities without a matching processor are left unchanged.
    * `convert_to_text_response()`: converts an `AnalyzeTextResponse`, or a dict/list of dicts with a `processed_text` key, into a `TextResponse`.
    * `reidentify_process_text()`: restores the original PII in the processed text of an `AnalyzeTextResponse` or `TextResponse`.
    * `RehydratePIIProcessor`: a processor that puts the original entity text back in place of its replacement.
    * Added `can_process_text_response()` to `BaseProcessor`, which shows whether a processor supports `TextResponse` post-processing.
- Added the `convert_response` parameter to `deidentify_text()`, which also updates the `AnalyzeTextResponse` with the post-processed text and entity locations, so it can be used like a `TextResponse`.
- Added the `coreference_resolution` parameter to `ProcessSyntheticText`
- Added 2 new parameters to `AudioOptions`:
    * `distortion_steps`: specifies how the distortion will be made
    * `diarization`: options for diarization of the audio file.
- Added 4 new parameters to `PDFOptions`
    * `approach`: controls whether to process the PDF pages as images or as native PDF files.
    * `use_inline_replacement`: applicable for the enhanced PDF approach only. Determine whether text PII is replaced in place with the processed_text marker, or instead covered using a bounding box
    * `element_types_to_process`: applicable for the enhanced PDF approach only. Controls which elements in a PDF file are processed.
    * `tile_tall_pages`: Indicates if pages too tall for the OCR to read in one go (over about 2400 points, 3 Letter pages, with the default density and max_resolution) are read in strips instead of full pages.
- Added the `OfficeOptions` class to control the redaction behaviour of Office files 
- Added the `padding_ratio` parameter to `OCROptions`
- Added support of 4 new fields to the response of `file_base64_obj` and `file_uri_obj` objects:
    * `languages_detected`: a dictionary containing ISO 639-1 language labels and the likelihood of their detection in the request payload.
    * `objects`: a list of all object entities found in the provided file using object detection.
    * `objects_present`: returns True if the list of detected objects is not empty.
    * `audio_duration`: the length of the audio file in seconds.
    * `page_count`: the number of pages in the file.
- Added the new `enable_gibberish_detection` parameter to the `ner_text_obj` object
- Added 3 new parameters to the `file_uri_obj` and `file_base64_obj`:
    * `office_options`: options to process Office files, such as table and chart behaviour
    * `processed_text`: allows the user to generate redacted (default), synthetic or masked text.
    * `return_processed_text`: Controls whether the response contains the processed_text field. 
- Added the `project_id` parameter to the `reidentify_text_obj` object

### Changed
- Raised the minimum supported Python version to 3.11
- Updated dependencies: `requests` to 2.34.2, `python-dateutil` to 4.0.0, `pyxDamerauLevenshtein` to 1.11.0
- Updated the accepted languages for the `marker_language` parameter in ProcessedMarkerText
- Updated list of selectable models in `ProcessedSyntheticText`
- Removed `bin_containing_file_behaviour` from `OfficeOptions`
- Updated valid values for the `unsupported_image_behaviour` parameter in `OfficeOptions`

### Fixed


## [4.2.1]
### Added

### Changed

### Fixed
- Removed `reserve_relationships` from synthetic objects.

## [4.2.0]
### Added
- added enable_relation_extraction, within the relation_detection object

### Changed

### Fixed


## [4.1.0.1]
### Added

### Changed

### Fixed
- Added pyxDamerauLevenshtein dependency to pyproject.toml


## [4.1.0]
### Added
- Support for `analyze/text` route
- Post-processing for `analyze/text` responses
- `FuzzyMatchEntityProcessor`: A fuzzy matching processor to "BLOCK" or "ALLOW" entities based on a list of known words
- Support for Object Entity Detection config in request objects
- Added support for relation_detection in the analyze/text route, so coref can be enabled
- Updated locale field to be optional

### Changed
- Updated the valid_coreference_resolutions list to accept "model_prediction", instead of "model", as expected by the process/text endpoint

### Fixed


## [4.0.0]

### Added
- Added ocr options to requests
### Changed

### Fixed

## [4.0.0a1]

### Added
- New option for coreference_resolution in 4.0.0

### Changed
- Bumped requests from 2.31.0 to 2.32.3
- Removed reference to the app version from client uris
- Updated README to include coreference_resolution
- Changed references of HIPPA to HIPAA_SAFE_HARBOR

### Fixed

## [3.9.0]

### Added
- Added NER route support
- Added `image_options` support
    - Using `image_options_obj`, the `masking_method` can be set to `blur` or `blackbox`.

### Changed

### Fixed

## [3.8.2] - 2024-06-26

### Added
- Added pptx, ppt and dcm as valid_content_types.

### Changed

### Fixed

## [3.8.1] - 2024-04-16

### Added
- Added marker_langauge options to processed text to enable new features in 3.8

### Changed

### Fixed

## [3.8.0] - 2024-03-27

### Added
- Added support for the "enable_pdf_text_layer" PDFOption

### Changed

### Fixed

## [3.7.2] - 2024-03-04

### Added

### Changed
- Minor formatting

### Fixed
- Added "UNIQUE_HASHED_ENTITY_TYPE" to valid marker patterns

## [3.7.1] - 2024-02-01

### Added
- Added "ALLOW_TEXT" as a valid type to filter objects

### Changed

### Fixed

## [3.7.0] - 2024-02-01

### Added

### Changed

### Fixed
- Removed unused imports from the client

## [3.6.3] - 2024-01-18

### Added
* Added support of 2 new paramters in `audio_options_obj` and `bleep_obj` objects:
    * `bleep_gain` - Sets the gain level, in decibels (dB), for the bleep sound within the audio segment. 
    * `bleep_frequency` - Configures the frequency of the sine wave used for the bleep sound in an audio segment.

### Changed
* Updated formatting of CHANGELOG.md

### Fixed
* Updated links in CONTRIBUTING.md

## [3.6.2] - 2024-01-15

### Added
* Created CONTRIBUTING.md to help developers with making modifications to this repo

### Changed

### Fixed
* Typo for standard_high_multilingual model selection
* Code format

## [3.6.1] - 2024-01-11

### Added
* Added changelog to increase visibility of changes

### Changed

### Fixed
* Removed empty attributes from the request as some pydantic model changes will no longer accept them as valid request objects

## [3.6.0] - 2023-12-22

### Added
* Added proper dependencies for installing the client. 

### Changed
* Updated the accuracys of EntityDetection to include high_automatic and standard_high_automatic. The default accuracy is now high_automatic

### Fixed

## [3.5.0] - 2023-11-14
> NOTE: the versions of the client have been altered to match the version of Private AI's deidentification it should be used with. This change will only reflect the first 2 points of the release (in this case 3.5) while the third point will indicate changes to the client.

### Added
* Added warning indicator if the version of the container doesn't match the version of the client

### Changed

### Fixed
* Fixed bug with reidentify_text where the incorrect object could be returned

## [1.3.3] - 2023-11-14

### Added
* Added reidentify_sensitive_labels attribute to the ReidentifyTextRequest object with the default set to True. If set to False, sensitive information (like credit card info) will not get reidentified in a reidentify request.
* Added best_labels to a processed text response object that returns an aggregation of all best_labels found in a process text operation.
* Added enable_non_max_suppression to the EntityDetection request object

### Changed
* ProcessText objects will no longer contain entity_detection or processed_text by default. To maintain the previous behaviour, they can be added explicitly (eg. req = process_text_obj(text=[], entity_detection=entity_detection_obj, processed_text=processed_text_obj))

### Fixed
* bug fix with the reidentify_text function where passing in a dictionary instead of a request object would call the wrong function

## [1.3.2] - 2023-09-11

### Added
* Added new "max_resolution" PDF parameter, introduced in 3.3.3

### Changed
* Expanded the File request object list of file types to match what is supported in the deid service
* Changed audio start and end paddings to floats & default values to 0.5, the new default from releases 3.4 and on

### Fixed

## [1.3.1] 2023-08-08

### Added

### Changed
* Updated get_reidentify_entities to work with file responses.

### Fixed

## [1.3.0] - 2023-08-02

### Added
* The client accepts url as an argument. the original initialization arguments (scheme, host, port) are still accepted. 
* Added get_diagnostic() to client to access the diagnostics endpoint 
* Response objects that include processed text have 2 new functions: get_reidentify_entities() which returns a list of Entity objects containing entities used and their original text, and get_reidentify_request which will return a reidentify request object, ready to use with the reidentify endpoint.

### Changed
* Requests made with the client that return a  Non-200 response now raise an HTTP Error.

### Fixed
* Fixed issue where retreiving the properties of the response body (eg. processed_text) would not return a list if there was only one entry in the response
* Bug fix with block filter objects where entity_type couldn't be set

## [1.2.0] - 2023-06-01

### Added
* Added request objects and functions to for the reidentify endpoint

### Changed

### Fixed
* Bug fix for processed_text objects. Object can now be set to the appropriate type (MARKER, MASK or SYNTHETIC)

## [1.1.0] - 2023-05-16

### Added
* Added the capability to add authorization to the header of all requests for the client. 

### Changed

### Fixed
* Fixed a bug with the metrics endpoint

## [1.0.5] - 2023-04-19

### Added

### Changed
* README updated with more detailed examples

### Fixed

## [1.0.4] - 2023-04-19

### Added

### Changed
* README updated with examples

### Fixed

## [1.0.3] - 2023-04-19

### Added
* Initial client release

### Changed

### Fixed
