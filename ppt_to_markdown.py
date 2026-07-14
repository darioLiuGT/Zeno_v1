from pathlib import Path

from markitdown import MarkItDown
from openai import OpenAI


ppt_path = Path(
    "/Users/liushuyuan/Desktop/Dario/Georgia Tech Doc/School/WithThad/Zeno/L2A - Stochastic Approximation, Robbins-Monro, and SGD (Matt Feiszli) - BJG 081222 2.pptx"
)

output_path = Path(
    "/Users/liushuyuan/Desktop/Dario/Georgia Tech Doc/"
    "School/WithThad/Zeno/ppt_output.md"
)

if not ppt_path.exists():
    raise FileNotFoundError(f"找不到 PPT 文件：{ppt_path}")

client = OpenAI()

converter = MarkItDown(
    llm_client=client,
    llm_model="gpt-4o",
    llm_prompt=(
        "Describe each PowerPoint image, diagram, chart, screenshot, and visual "
        "in precise Markdown. Extract visible labels and text. Explain the "
        "relationships among visual elements. For charts, identify axes, "
        "legends, trends, comparisons, and important values. Do not invent "
        "information that is not visible."
    ),
)

result = converter.convert_local(str(ppt_path))

output_path.write_text(
    result.text_content,
    encoding="utf-8",
)

print(f"Conversion complete: {output_path}")