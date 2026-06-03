import pytest

from core.file.enums import (
    ArrayFileAttribute,
    FileAttribute,
    FileBelongsTo,
    FileTransferMethod,
    FileType,
)


class TestFileType:
    def test_values(self):
        assert FileType.IMAGE == "image"
        assert FileType.DOCUMENT == "document"
        assert FileType.AUDIO == "audio"
        assert FileType.VIDEO == "video"
        assert FileType.CUSTOM == "custom"

    def test_value_of_valid(self):
        assert FileType.value_of("image") == FileType.IMAGE
        assert FileType.value_of("document") == FileType.DOCUMENT
        assert FileType.value_of("audio") == FileType.AUDIO
        assert FileType.value_of("video") == FileType.VIDEO
        assert FileType.value_of("custom") == FileType.CUSTOM

    def test_value_of_invalid(self):
        with pytest.raises(ValueError, match="No matching enum"):
            FileType.value_of("nonexistent")


class TestFileTransferMethod:
    def test_values(self):
        assert FileTransferMethod.REMOTE_URL == "remote_url"
        assert FileTransferMethod.LOCAL_FILE == "local_file"
        assert FileTransferMethod.TOOL_FILE == "tool_file"

    def test_value_of_valid(self):
        assert FileTransferMethod.value_of("remote_url") == FileTransferMethod.REMOTE_URL
        assert FileTransferMethod.value_of("local_file") == FileTransferMethod.LOCAL_FILE
        assert FileTransferMethod.value_of("tool_file") == FileTransferMethod.TOOL_FILE

    def test_value_of_invalid(self):
        with pytest.raises(ValueError, match="No matching enum"):
            FileTransferMethod.value_of("invalid")


class TestFileBelongsTo:
    def test_values(self):
        assert FileBelongsTo.USER == "user"
        assert FileBelongsTo.ASSISTANT == "assistant"

    def test_value_of_valid(self):
        assert FileBelongsTo.value_of("user") == FileBelongsTo.USER
        assert FileBelongsTo.value_of("assistant") == FileBelongsTo.ASSISTANT

    def test_value_of_invalid(self):
        with pytest.raises(ValueError, match="No matching enum"):
            FileBelongsTo.value_of("unknown")


class TestFileAttribute:
    def test_values(self):
        assert FileAttribute.TYPE == "type"
        assert FileAttribute.SIZE == "size"
        assert FileAttribute.NAME == "name"
        assert FileAttribute.MIME_TYPE == "mime_type"
        assert FileAttribute.TRANSFER_METHOD == "transfer_method"
        assert FileAttribute.URL == "url"
        assert FileAttribute.EXTENSION == "extension"


class TestArrayFileAttribute:
    def test_length_value(self):
        assert ArrayFileAttribute.LENGTH == "length"
