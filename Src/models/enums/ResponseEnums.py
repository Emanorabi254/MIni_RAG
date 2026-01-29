from enum import Enum

class ResponseSignals(Enum): # To represent all signals that will be returned to the user

    FILE_VALIDATION_SUCCESS = "file_validation_success"
    FILE_VALIDATION_FAILED = "file_validation_failed"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_SIZE_EXCEEDED = "file_size_exceeded"
    FILE_UPLOADED_SUCCESSFULLY = "file_uploaded_successfully"
    FILE_UPLOADED_FAILED = "file_upload_failed"
