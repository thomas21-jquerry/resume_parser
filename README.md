# Resume Extractor

Extract structured information from resume text using a local AI model (Ollama). No API keys or billing required.

## What it does

`ResumeExtractor.py` sends resume text to a local LLM and prints structured JSON with fields like:

- `name`
- `email`
- `phone`
- `experience_years`
- `skills`
- `education`
- `companies`

## Requirements

- **Python 3.9+** (macOS Command Line Tools or Python from [python.org](https://www.python.org/downloads/))
- **Ollama** — runs the AI model locally on your machine

No pip packages are required. The script uses only Python's standard library.

## Setup

### 1. Install Homebrew (optional, macOS)

If you don't have Homebrew:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

After install, add Homebrew to your PATH (Apple Silicon):

```bash
echo >> ~/.zprofile
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

Verify:

```bash
brew --version
```

### 2. Install Ollama

**Option A — Homebrew:**

```bash
brew install ollama
```

**Option B — Direct download:**

Download and install from [https://ollama.com/download](https://ollama.com/download)

### 3. Start Ollama

Start the server and keep it running in the background:

```bash
brew services start ollama
```

Or run it manually in a separate terminal:

```bash
ollama serve
```

### 4. Download a model

Pull the model once (about 2 GB):

```bash
ollama pull llama3.2
```

### 5. Run the extractor

```bash
cd ResumeExtractor
python3 ResumeExtractor.py
```

Example output:

```json
{
  "name": "Ravi Kumar",
  "email": null,
  "phone": null,
  "experience_years": 3,
  "skills": ["Python", "Django", "SQL", "AWS"],
  "education": {
    "Bachelor's": "B.Tech in Computer Science from VTU"
  },
  "companies": ["Infosys", "TCS"]
}
```

## Customization

### Use your own resume

Edit the `resume_text` variable in `ResumeExtractor.py`:

```python
resume_text = """
Your Name
Your job title and experience...
"""
```

### Change the model

Use a different Ollama model:

```bash
ollama pull mistral
export OLLAMA_MODEL="mistral"
python3 ResumeExtractor.py
```

### Change the Ollama URL

If Ollama runs on a different host or port:

```bash
export OLLAMA_URL="http://localhost:11434"
```

## Troubleshooting

### `Connection refused` / `Could not reach Ollama`

Ollama is installed but not running. Start it:

```bash
brew services start ollama
```

Or restart it:

```bash
brew services restart ollama
```

Then verify:

```bash
curl http://localhost:11434/api/tags
```

### `could not connect to ollama server` when running `ollama pull`

Start Ollama before pulling a model:

```bash
brew services start ollama
ollama pull llama3.2
```

### `command not found: brew`

Homebrew isn't on your PATH. Run:

```bash
eval "$(/opt/homebrew/bin/brew shellenv)"
```

### Slow first run

The first request loads the model into memory and can take 30–60 seconds. Later runs are faster.

## Project structure

```
ResumeExtractor/
├── ResumeExtractor.py   # Main script
└── README.md            # This file
```
