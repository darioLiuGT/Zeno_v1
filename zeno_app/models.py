class UploadedFile:
    def __init__(self, filename, file_path):
        self.filename = filename
        self.file_path = file_path
        

class ZenoConfig: ## 此次运行的装置 （最多次数）
    def __init__(self, max_loop):
        self.max_loop = max_loop
        
class LoopResult:
    def __init__(self, loop_numbers, draft_alt, critic, revised_alt):
        self.num_loop = loop_numbers
        self.draft_alt = draft_alt
        self.critic = critic
        self.revised_alt = revised_alt

class ZenoSession: ##一整次 运行 应该保存多次之前的file 和 output
    def __init__(self, uploaded_file, config):
        self.uploaded_file = uploaded_file
        self.config = config
        self.loop_results = []
        self.final_html = ""
    
    def add_loop_result(self, loop_result):
        self.loop_results.append(loop_result)
    
    def set_final_html(self, html):
        self.final_html = html
        
     
uploded_file = UploadedFile("test.png", "/uploads/test.png")

config = ZenoConfig(3)

session = ZenoSession(uploded_file,config)

session.set_final_html("hi")
print(session.set_final_html)


loop1 = LoopResult(
    1, 
    "hi",
    "too vague",
    "revise alt text"
)

session.add_loop_result(loop1)
print(session.loop_results)
print(len(session.loop_results))
            