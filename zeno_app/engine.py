from models import ZenoConfig, ZenoSession, LoopResult

from models import LoopResult

class ZenoEngine:
    def run(self, session):
        max_loop = session.config.max_loop

        for i in range(1, max_loop + 1):
            draft_alt = f"draft {i}"
            critique = f"too vague in loop {i}"
            revised = f"revised {i}"

            loop_result = LoopResult(i, draft_alt, critique, revised)
            session.add_loop_result(loop_result)

        if session.loop_results:
            last_result = session.loop_results[-1]
            html = f"<img src='{session.uploaded_file.file_path}' alt='{last_result.revised_alt}'>"
            session.set_final_html(html)

        return session