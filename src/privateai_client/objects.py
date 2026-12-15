from .components import request_objects as req_objects


class request_objects:
    bleep_obj = req_objects.BleepRequest
    file_uri_obj = req_objects.ProcessFileUriRequest
    file_base64_obj = req_objects.ProcessFileBase64Request
    process_text_obj = req_objects.ProcessTextRequest
    ner_text_obj = req_objects.NerTextRequest
    ner_file_base64_obj = req_objects.NERFilesBased64Request
    ner_file_uri_obj = req_objects.NERFilesUriRequest
    analyze_text_obj = req_objects.AnalyzeTextRequest
    audio_options_obj = req_objects.AudioOptions
    image_options_obj = req_objects.ImageOptions
    diarization_obj = req_objects.Diarization
    entity = req_objects.Entity
    entity_type_selector_obj = req_objects.EntityTypeSelector
    object_entity_type_selector_obj = req_objects.ObjectEntityTypeSelector
    entity_detection_obj = req_objects.EntityDetection
    object_entity_detection_obj = req_objects.ObjectEntityDetection
    file_obj = req_objects.File
    filter_selector_obj = req_objects.FilterSelector
    pdf_options_obj = req_objects.PDFOptions
    office_options_obj = req_objects.OfficeOptions
    ocr_options_obj = req_objects.OCROptions
    processed_text_obj = req_objects.ProcessedText
    reidentify_text_obj = req_objects.ReidentifyTextRequest
    timestamp_obj = req_objects.Timestamp
    relation_detection_obj = req_objects.RelationDetection
    synthetic_replacements_obj = req_objects.SyntheticReplacements
