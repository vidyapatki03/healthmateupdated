# run_fastrtc_server.py
from fastrtc import Stream

stream = Stream()
stream.ui.launch()  # Opens browser UI on localhost:7860
