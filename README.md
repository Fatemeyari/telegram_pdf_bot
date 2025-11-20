System Dependencies (PDF to Image)

This project uses pdf2image to convert PDF pages into images.
pdf2image requires Poppler, which is a system-level dependency (not a Python package).

Install Poppler on Ubuntu / Debian:

sudo apt update
sudo apt install -y poppler-utils

Notes:
- Do NOT add Poppler to requirements.txt (it is not a Python library).
- If Poppler is missing, you will see this error:
  "Unable to get page count. Is poppler installed and in your PATH?"
