1,  If the project is in GitHub or shared folder:
git clone <repo-link>
cd document-understanding

2,  Create a Virtual Environment:
python -m venv .venv

3,  Activate the Virtual Environment:
.\.venv\Scripts\Activate

##for mac/linux 
source .venv/bin/activate

4,  After activation, the terminal should show (.venv) at the beginning of the line.

5,Install Required Libraries: 
pip install --upgrade pip
pip install -r requirements.txt


6, Run the Application
From the project root (where src folder is):
python -m uvicorn src.api.app:app --reload --host 127.0.0.1 --port 8000

7, in browser LIVE
http://127.0.0.1:8000/docs




MOHD SIBTAYN RZA
sibtaynrza54017@gmail.com
9315445773
AI depeloper 
