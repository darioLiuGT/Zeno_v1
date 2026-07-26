class UploadedFile:
    def __init__(self, filename, file_path, content_type):
        self.filename = filename
        self.file_path = file_path
        self.content_type = content_type


class PromptRequest:
    def __init__(
        self,
        uploaded_file,
        prompt_text,
        output_mode,
        selected_agents,
        gate_agent,
    ):
        self.uploaded_file = uploaded_file
        self.prompt_text = prompt_text
        self.output_mode = output_mode
        self.selected_agents = selected_agents
        self.gate_agent = gate_agent


class AgentResult:
    def __init__(
        self,
        status,
        raw_output,
        preview_html,
        integration_payload,
        bridge_label,
        note,
    ):
        self.status = status
        self.raw_output = raw_output
        self.preview_html = preview_html
        self.integration_payload = integration_payload
        self.bridge_label = bridge_label
        self.note = note
