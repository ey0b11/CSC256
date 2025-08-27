CSC256 Environment Setup

 Python environment is ready  
 Flask + pytest installed via requirements.txt  
Virtual environment (.venv) created  

## Project Structure
- `app.py` → Flask test app  
- `tests/test_sanity.py` → pytest sanity check  
- `requirements.txt` → dependencies  

## Mermaid Diagram
```mermaid
graph TD
    A[Start] --> B[Setup venv]
    B --> C[Install Flask + Pytest]
    C --> D[Run Sanity Test]
    D --> E[Success ]