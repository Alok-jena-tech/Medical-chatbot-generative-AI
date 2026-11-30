#End-to-end-Medical-Chatbot-Generative-AI



#How to run?
###STEPS:

Clone the repository


```bash
Project repo:https://github.com/
```
### STEP 01- Create a python environment after opeing the repository

```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

```

### STEP 02- install the requirements

```bash
pip install -r requirements.txt
```


### Create a `.env` file in the root directory and add your Pinecone & openai credentials as follows:


```ini
PINECONE_API_KEY = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
GROQ_API_KEY = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

```bash
# run the following command to store embeddings to pinecone
python store_index.py
```

```bash
# Finally run the following command
python app.py
```


Now,
```bash
open up localhost:
```
### Techstack Used:

- Python
- LangChain
- FastAPI
- GROQ
- Pinecone
