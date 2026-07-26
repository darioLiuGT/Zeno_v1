import json
import os

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from engine import AgentBridge
from models import PromptRequest, UploadedFile

app = Flask(__name__)

BASE_DIR = os.path.dirname(__file__)
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
ALLOWED_EXTENSIONS = {"ppt", "pptx", "pdf"}
AGENT_OPTIONS = [
    {"key": "chatgpt", "label": "ChatGPT"},
    {"key": "claude", "label": "Claude"},
    {"key": "gemini", "label": "Gemini"},
]

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def is_allowed_file(filename):
    if "." not in filename:
        return False

    extension = filename.rsplit(".", 1)[1].lower()
    return extension in ALLOWED_EXTENSIONS


def build_selected_agents(form):
    selected_agents = []

    for agent in AGENT_OPTIONS:
        checkbox_name = f"use_{agent['key']}"
        shots_name = f"shots_{agent['key']}"
        if form.get(checkbox_name):
            shots_text = form.get(shots_name, "1").strip() or "1"
            try:
                shots = int(shots_text)
            except ValueError:
                shots = 1

            selected_agents.append(
                {
                    "name": agent["key"],
                    "label": agent["label"],
                    "shots": max(1, shots),
                }
            )

    return selected_agents


@app.route("/", methods=["GET", "POST"])
def home():
    form_data = {
        "prompt_text": "",
        "output_mode": "html",
        "gate_agent": "",
        "selected_agents": [],
    }

    if request.method == "POST":
        uploaded = request.files.get("source_file")
        prompt_text = request.form.get("prompt_text", "").strip()
        output_mode = request.form.get("output_mode", "html")
        gate_agent = request.form.get("gate_agent", "").strip()
        selected_agents = build_selected_agents(request.form)

        form_data["prompt_text"] = prompt_text
        form_data["output_mode"] = output_mode
        form_data["gate_agent"] = gate_agent
        form_data["selected_agents"] = [agent["name"] for agent in selected_agents]

        if uploaded is None or uploaded.filename == "":
            return render_template(
                "index.html",
                error_message="Please upload a PPT, PPTX, or PDF file.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        if not is_allowed_file(uploaded.filename):
            return render_template(
                "index.html",
                error_message="Only .ppt, .pptx, and .pdf files are allowed in this UI version.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        if not prompt_text:
            return render_template(
                "index.html",
                error_message="Please paste the prompt you want to send to the agent.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        if not selected_agents:
            return render_template(
                "index.html",
                error_message="Select at least one agent before processing.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        if len(selected_agents) > 1 and not gate_agent:
            return render_template(
                "index.html",
                error_message="Choose a gate model when you use more than one agent.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        selected_agent_names = {agent["name"] for agent in selected_agents}
        if gate_agent and gate_agent not in selected_agent_names:
            return render_template(
                "index.html",
                error_message="The gate model must be one of the selected agents.",
                form_data=form_data,
                agent_options=AGENT_OPTIONS,
            )

        safe_filename = secure_filename(uploaded.filename)
        saved_path = os.path.join(UPLOAD_FOLDER, safe_filename)
        uploaded.save(saved_path)

        uploaded_file = UploadedFile(
            filename=uploaded.filename,
            file_path=saved_path,
            content_type=uploaded.content_type or "application/octet-stream",
        )
        prompt_request = PromptRequest(
            uploaded_file,
            prompt_text,
            output_mode,
            selected_agents,
            gate_agent,
        )

        bridge = AgentBridge()
        result = bridge.run(prompt_request)

        payload_json = json.dumps(result.integration_payload, indent=2)
        return render_template(
            "results.html",
            prompt_request=prompt_request,
            result=result,
            payload_json=payload_json,
        )

    return render_template(
        "index.html",
        form_data=form_data,
        agent_options=AGENT_OPTIONS,
    )


if __name__ == "__main__":
    app.run(debug=True)
