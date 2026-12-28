## Load python environment if required
```
source /path/.venv/bin/activate
```

## GET API keys from providers and create the .env file
```
OPENAI_API_KEY
GOOGLE_API_KEY

import os
os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"
```

## Install dependencies
```
uv sync

uv init --no-package
uv add langchain
uv add langchain-openai
uv add langchain-ollama     #Local models
uv add langchain langchain-google-genai
uv add python-dotenv
uv add black
uv add isort
uv add dotenv
```

## Install Ollama for local models

```
ollama --help  
ollama list
ollama pull qwen4
ollama pull gpt-oss
ollama pull gemma4:latest
ollama pull gemma3:270m
ollama pull deepseek-r1

ollama serve



```


ollama launch claude --model gemma4:12b
ollama launch claude --model qwen3.5:9b         creating too much text

## Testing ollama
http://localhost:11434

## Formatting code
```
black .
isort .
```


NAME                  ID              SIZE      MODIFIED       
qwen3.5:9b            56671c2ab938    6.6 GB    7 minutes ago     
gemma4:12b            6114515d63c1    8.0 GB    15 minutes ago    #Lento
gemma3:12b            b92b218582c5    8.2 GB    59 minutes ago    
qwen3-coder:latest    06c1097efce0    18 GB     2 hours ago       
qwen3.8:latest        aaee06c39dcf    17 GB     2 hours ago       
