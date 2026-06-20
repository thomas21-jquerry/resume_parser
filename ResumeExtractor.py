import json
import os
import urllib.error
import urllib.request

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

print("Extracting resume data...")

resume_text = """
Ravi Kumar
Software Engineer with 3 years experience in Python and Django.
Worked at Infosys and TCS.
B.Tech in Computer Science from VTU.
Skills: Python, Django, SQL, AWS
"""

prompt = f"""
You are an expert HR assistant.

Extract structured information from the resume below.

Return ONLY valid JSON.

Fields:
- name
- email
- phone
- experience_years
- skills
- education
- companies

Rules:
- If missing, use null or empty list
- Output must be valid JSON

Resume:
{resume_text}
"""

payload = json.dumps({
    "model": MODEL,
    "messages": [{"role": "user", "content": prompt}],
    "stream": False,
    "format": "json",
}).encode()

request = urllib.request.Request(
    f"{OLLAMA_URL}/api/chat",
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST",
)

try:
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read())
except urllib.error.URLError as exc:
    raise SystemExit(
        "Could not reach Ollama. Install and start it first:\n"
        "  1. Download from https://ollama.com/download\n"
        "  2. Run: ollama pull llama3.2\n"
        "  3. Run: ollama serve   (or open the Ollama app)\n"
        f"\nError: {exc}"
    ) from exc

result_text = result["message"]["content"]

# Strip markdown code fences if the model wraps JSON in ```json ... ```
if result_text.startswith("```"):
    result_text = result_text.split("\n", 1)[1]
    result_text = result_text.rsplit("```", 1)[0]

data = json.loads(result_text.strip())

print(json.dumps(data, indent=2))
