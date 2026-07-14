from models import UploadedFile, ZenoConfig, ZenoSession
from engine import ZenoEngine

uploaded_file = UploadedFile("test.png", "/uploads/test.png")
config = ZenoConfig(3)
session = ZenoSession(uploaded_file, config)

engine = ZenoEngine()
session = engine.run(session)

print(len(session.loop_results))
print(session.final_html)