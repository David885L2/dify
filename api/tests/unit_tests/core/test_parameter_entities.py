from core.entities.parameter_entities import (
    AppSelectorScope,
    CommonParameterType,
    ModelSelectorScope,
    ToolSelectorScope,
)


class TestCommonParameterType:
    def test_all_values(self):
        assert CommonParameterType.SECRET_INPUT == "secret-input"
        assert CommonParameterType.TEXT_INPUT == "text-input"
        assert CommonParameterType.SELECT == "select"
        assert CommonParameterType.STRING == "string"
        assert CommonParameterType.NUMBER == "number"
        assert CommonParameterType.FILE == "file"
        assert CommonParameterType.FILES == "files"
        assert CommonParameterType.SYSTEM_FILES == "system-files"
        assert CommonParameterType.BOOLEAN == "boolean"
        assert CommonParameterType.APP_SELECTOR == "app-selector"
        assert CommonParameterType.MODEL_SELECTOR == "model-selector"
        assert CommonParameterType.TOOLS_SELECTOR == "array[tools]"

    def test_is_str_enum(self):
        assert isinstance(CommonParameterType.STRING, str)
        assert CommonParameterType.STRING == "string"


class TestAppSelectorScope:
    def test_all_values(self):
        assert AppSelectorScope.ALL == "all"
        assert AppSelectorScope.CHAT == "chat"
        assert AppSelectorScope.WORKFLOW == "workflow"
        assert AppSelectorScope.COMPLETION == "completion"


class TestModelSelectorScope:
    def test_all_values(self):
        assert ModelSelectorScope.LLM == "llm"
        assert ModelSelectorScope.TEXT_EMBEDDING == "text-embedding"
        assert ModelSelectorScope.RERANK == "rerank"
        assert ModelSelectorScope.TTS == "tts"
        assert ModelSelectorScope.SPEECH2TEXT == "speech2text"
        assert ModelSelectorScope.MODERATION == "moderation"
        assert ModelSelectorScope.VISION == "vision"


class TestToolSelectorScope:
    def test_all_values(self):
        assert ToolSelectorScope.ALL == "all"
        assert ToolSelectorScope.CUSTOM == "custom"
        assert ToolSelectorScope.BUILTIN == "builtin"
        assert ToolSelectorScope.WORKFLOW == "workflow"
