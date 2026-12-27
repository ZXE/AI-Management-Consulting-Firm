# AI Management Consulting Firm

## Setup (Windows PowerShell)
1. Install uv: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`, then reopen PowerShell.
2. Extract the ZIP and `cd AI-Management-Consulting-Firm` (this is the project directory).
3. `uv venv --python 3.11`
4. `.venv\Scripts\Activate.ps1`
5. `uv sync`
6. `Copy-Item .env.example .env`, then `notepad .env` and paste your key from openrouter.ai.
7. `uv run streamlit run ui/app.py` and open http://localhost:8501

## Sample run
Click **Load sample client**, pick consulting areas (e.g. AI Strategy, Operational Excellence),
then **RUN AI CONSULTING PROJECT**. Review each result and download Markdown or PDF.
Files are also saved in `output/<timestamp>/`.

## Change the model
Edit `llm.model` in `crew.jsonc` (keep the `openrouter/` prefix). Free models change and have
rate limits; pick a current one at openrouter.ai/models.

## Limits
- Agents have no web search, so verify market and competitor claims.
- Financial figures are estimates made by a language model: recheck the arithmetic.
- The PDF is plain: tables appear as text rows, and non-Latin scripts may not render.

## Testing
A live run needs an OpenRouter key. Config loading and report generation do not.
