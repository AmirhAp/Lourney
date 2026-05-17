from enum import StrEnum


class RoadmapStatus(StrEnum):
    SAVED = "saved"
    PROCESSING = "processing"
    PROCESSED = "processed"
    FAILED = "failed"
