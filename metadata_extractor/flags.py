#adding a interpretetion layer on top of the extractor-let me know if any other flags need to be added
def generate_flags(metadata: dict) -> list[str]:
    flags = []

    detected_type = metadata.get("detected_type")
    status = metadata.get("status")
    fmt = metadata.get("format")
    exif = metadata.get("exif")
    size_bytes = metadata.get("size_bytes", 0)

    # 1. File type mismatch / unknown
    if detected_type == "unknown":
        flags.append("unsupported_file_type")

    # 2. Corrupt or partial file
    if status != "ok":
        flags.append("corrupt_or_partial_file")

    # 3. JPEG without EXIF
    if fmt == "JPEG" and not exif:
        flags.append("jpeg_without_exif")

    # 4. Non-camera image
    if fmt == "PNG" or (fmt == "JPEG" and not exif):
        flags.append("non_camera_image")

    # 5. EXIF stripped or missing
    if fmt == "JPEG" and exif is None:
        flags.append("exif_stripped_or_missing")

    # 6. Suspicious metadata absence
    minimal_metadata = (
        not exif
        and "width" in metadata
        and "height" in metadata
        and len(metadata.keys()) <= 6
    )
    if minimal_metadata:
        flags.append("suspicious_metadata_absence")

    # 7. Possible duplicate document (future DB check)
    # Placeholder – logic comes when hash DB exists
    if "sha256_prefix" in metadata:
        flags.append("possible_duplicate_document")

    # 8. Unusual file size
    if size_bytes < 5_000 or size_bytes > 20_000_000:
        flags.append("unusual_file_size")

    # 9. Metadata low confidence
    if (
        fmt == "JPEG"
        and not exif
        or detected_type == "unknown"
        or status != "ok"
    ):
        flags.append("metadata_low_confidence")

    # 10. File type mismatch (extension vs content)
    # This flag is reserved for when filename is provided
    # Currently added as conceptual support
    flags.append("file_type_mismatch")

    return list(set(flags))  # remove duplicates
