# 💬 Simple AI Chatbot (Streamlit + Groq)

A minimal chatbot: you ask a question, the LLM (Groq / Llama 3.1) answers.
Free to build, free to host, public URL.

## Files
- `app.py` — the whole chatbot (~60 lines)
- `requirements.txt` — dependencies
- `secrets.toml.example` — where your Groq API key goes

---

## 1. Get a free Groq API key
1. Go to https://console.groq.com/keys
2. Sign up (free, no credit card)
3. Create an API key, copy it

---

## 2. Run locally (optional, to test)
```bash
pip install -r requirements.txt
```
Create a file `.streamlit/secrets.toml` next to `app.py`:
```toml
GROQ_API_KEY = "paste_your_key_here"
```
Then:
```bash
streamlit run app.py
```
Opens at http://localhost:8501

---

## 3. Deploy online for FREE (public URL)

### Easiest: Streamlit Community Cloud
1. Push these files to a **public GitHub repo**.
2. Go to https://share.streamlit.io → "New app" → pick your repo → main file `app.py`.
3. Click **Advanced settings → Secrets**, paste:
   ```toml
   GROQ_API_KEY = "paste_your_key_here"
   ```
4. Deploy. You get a public URL like `https://your-app.streamlit.app`.

### Alternative: Hugging Face Spaces
1. Create a new **Space** → SDK: **Streamlit**.
2. Upload `app.py` and `requirements.txt`.
3. In **Settings → Secrets**, add `GROQ_API_KEY`.
4. It auto-builds and gives a public URL.

---

## Notes
- Never commit your real API key. Keep it in Secrets only.
- To change the model, edit `MODEL` in `app.py`
  (e.g. `llama-3.3-70b-versatile` for a bigger model).
- To change the bot's personality, edit the `system` message in `app.py`.
