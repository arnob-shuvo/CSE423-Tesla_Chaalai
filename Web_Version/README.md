# Tesla Chaalai - Web Version (extra, not the submitted game)

**Live: https://tesla-chaalai.vercel.app**

Additional work done after submission; it is not part of the submitted project.

The submitted game file (`SUBMITTED_GAME/CSE423_Sec08_Group9_Tesla_Chaalai.py`) runs here in the browser **unchanged**.
`game.txt` is a byte-for-byte copy of it (saved as .txt only so web hosts serve it as plain text).

How it works
- `pyodide/` - Python running inside the browser (Pyodide 0.26.4).
- `glshim.py` (saved as `glshim.txt`) - a small browser version of the PyOpenGL / GLU / GLUT functions the game uses; it records what the game draws and `index.html` draws it with WebGL.
- `sound_web.txt` + `index.html` - sound effects (same design as the demo video's soundtrack) and the character voice lines in `voice/` (made with Gemini TTS), the same clips as in the demo video. A fare amount that has no clip of its own uses a version of the line without the amount. They only read the game's state from outside.

Run locally: serve this folder with any static server, e.g. `python -m http.server` inside `Web_Version/`, then open http://localhost:8000.
Controls: keyboard as in the game; on a tablet, on-screen buttons appear.
