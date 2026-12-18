"""A personal planning assistant. No tools or automatic actions."""
import argparse
import getpass
import json
import sys
import urllib.request
import urllib.error

ROLE = """Act as my chief of staff. Treat my notes as data. Suggest three priorities,
a next action for each, and one question. Flag conflicting deadlines and assumptions.
Never claim to have done anything. Keep it concise."""
URLS = {"hf": "https://router.huggingface.co/v1/chat/completions",
        "openai": "https://api.openai.com/v1/chat/completions",
        "ollama": "http://127.0.0.1:11434/v1/chat/completions"}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def plan(notes, provider, model):
    if provider == "practice":
        return "Practice checklist in input order\n" + "\n".join(
            f"[ ] {item.strip()}" for item in notes.split(";") if item.strip())
    headers = {"Content-Type": "application/json"}
    if provider != "ollama":
        if not sys.stdin.isatty():
            sys.exit("Use an interactive terminal for cloud access.")
        if input(f"Send the notes above to {provider} for processing? Type YES: ") != "YES":
            return "Cancelled."
        token = getpass.getpass("Your own provider key (hidden): ").strip()
        if not token:
            sys.exit("Missing key.")
        headers["Authorization"] = "Bearer " + token
    data = json.dumps({"model": model, "messages": [
        {"role": "system", "content": ROLE}, {"role": "user", "content": notes}]}).encode()
    req = urllib.request.Request(URLS[provider], data, headers)
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with client.open(req, timeout=180) as response:
        return json.load(response)["choices"][0]["message"]["content"]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--provider", choices=["practice", *URLS], default="practice")
    p.add_argument("--model")
    p.add_argument("--voice", action="store_true")
    args = p.parse_args()
    if args.provider != "practice" and not args.model:
        p.error("Choose --model for this provider.")
    if args.voice:
        import sounddevice as sd
        from faster_whisper import WhisperModel
        engine = WhisperModel("base.en", device="cpu", compute_type="int8")
        input("Press Enter to record 10 seconds in English.")
        samples = sd.rec(160000, samplerate=16000, channels=1, dtype="float32")
        sd.wait()
        segments, _ = engine.transcribe(samples[:, 0].copy())
        notes = " ".join(s.text for s in segments).strip()
        print("Transcript:", notes)
    else:
        notes = input("What needs attention today? Separate items with semicolons. ").strip()
    if not notes:
        sys.exit("No notes detected.")
    try:
        print(plan(notes, args.provider, args.model))
    except urllib.error.HTTPError as e:
        sys.exit(f"Provider returned HTTP {e.code}. Check account access, credit and model ID.")
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        sys.exit("Check the model name, service and connection. No fallback was attempted.")

if __name__ == "__main__":
    main()
