# Chief of Staff • Starter
A small personal planner for VS Code. Start with a checklist, then choose a model and add microphone input. Each run starts fresh. No ChatGPT subscription or GitHub account is needed to run the ZIP.

## 1 · First run
Extract the ZIP. In VS Code choose File → Open Folder and select the folder containing chief.py. Open Terminal → New Terminal. Use Python 3.11 or 3.12 for the optional voice packages. If needed install Python from https://www.python.org/downloads/.

**Mac or Linux**
```sh
python3 -m venv .venv
source .venv/bin/activate
python chief.py
```
**Windows (Command Prompt profile in VS Code)**
```bat
py -m venv .venv
.venv\Scripts\activate.bat
python chief.py
```
Repeat the activation line in each new terminal. If Linux reports missing venv, install your distribution's python3-venv package.

Try typing `Prepare Friday demo; Call plumber; Buy groceries`. Expect three checkboxes. Practice mode is deterministic and uses no model or network.

## 2 · Choose one AI option
Use fictional notes while testing. Model output is a suggestion. The program cannot open email, access calendars or perform tasks.

**Local** • Install Ollama from https://ollama.com/download and start the app. In the activated terminal run
```sh
ollama pull llama3.2:1b
python chief.py --provider ollama --model llama3.2:1b
```
The download needs internet and disk space. Use a downloaded local model. The program addresses the local Ollama service on port 11434. If it cannot connect, check that Ollama is running with ollama list. Model quality depends on the model.

**Hugging Face** • Create your own token at https://huggingface.co/settings/tokens with permission to make calls to Inference Providers. Choose a currently served chat model at https://huggingface.co/inference/models and replace MODEL_ID with its full ID.
```sh
python chief.py --provider hf --model MODEL_ID
```
**OpenAI API** • Use your own API project at https://platform.openai.com/api-keys and replace MODEL_ID with a chat completions model available to you.
```sh
python chief.py --provider openai --model MODEL_ID
```
Cloud calls may cost money. Check pricing and usage before testing. Only type YES after reviewing the notes. At the hidden prompt enter your own key. Never put it in the code, a command, GitHub or a screenshot. The key is requested each run. Cloud providers receive the prompt and notes, including any transcript you approve. Hugging Face may route to a third party.

## 3 · Add voice if desired
In the activated environment run
```sh
python -m pip install faster-whisper sounddevice
python chief.py --voice
```
Allow microphone access. On Linux install the PortAudio runtime if needed. First use downloads the base.en model from Hugging Face. Press Enter when prompted and speak for ten seconds. Check the transcription. No audio file is intentionally saved. Add --voice to any model command to plan from speech. If audio packages fail, keep using typed input or your keyboard's dictation after reviewing its privacy settings.

## 4 · Make it yours
Edit ROLE in chief.py and repeat the same fictional exercise to compare answers. Try adding “Ask me which deadline is fixed before ranking tasks.” The assistant keeps no history file. Terminal scrollback, model services and system backups can retain information. This is a learning prototype with no OS sandbox.

For your own repository, create a fresh private repo and upload only README.md, chief.py and .gitignore. Keep keys, personal notes, recordings and virtual environments outside version control.
