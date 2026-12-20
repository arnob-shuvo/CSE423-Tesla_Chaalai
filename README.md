# CSE423-Tesla_Chaalai
Tesla Chaalai - 3D battery rickshaw driving game | CSE423 Computer Graphics Lab Project, Section 08, Group 9, Fall 2026 (PyOpenGL)

## ✅ FINAL SUBMITTED VERSION
**[`Final/CSE423_Sec08_Group9_Tesla_Chaalai.py`](Final/CSE423_Sec08_Group9_Tesla_Chaalai.py)** — etai amader final, buX Project Submission form-e joma deoya file. Demo/viva-te etai chalabo.

- Submit kora hoyeche: 14 Dec 2026, 2:40 AM (Bangladesh), Shuvo Datta-r BRACU account theke
- MD5: `0c6eaa2b9cb0421562e5abf73871ac5c` · Size: 432,911 bytes
- Chalano: `python Final/CSE423_Sec08_Group9_Tesla_Chaalai.py`

## 🎬 Gameplay Demo Video
- [Google Drive folder: gameplay demonstration video](https://drive.google.com/drive/folders/1RCbtHWSJLHwcw2OhP259L7MXMJHFR5xr?usp=sharing) (about 5 minutes, submitted game file-ta autopilot (X) diye chalano)

## 🔊 Sound effect version (additional, not submitted)
[`Sound_Version/`](Sound_Version): a separate launcher that runs the submitted game unchanged and adds sound effects with pygame (`pip install pygame`, then `cd Sound_Version` and `python Tesla_Chaalai_Sound.py`).

## 🌐 Play in the browser (additional, not submitted)
**Live: https://tesla-chaalai.vercel.app** (no install; works on laptop, phone, iPad)

This is an extra web version made after submission. It is **not** part of the submitted project. It runs the submitted game file **unchanged** in the browser (Pyodide + a small WebGL stand-in for the OpenGL/GLU/GLUT calls), and adds sound effects and character voice lines. Code: [`Web_Version/`](Web_Version) (deployed on Vercel from this folder).

## 📄 Project Specification
- [`Docs/Tesla_Chaalai_Project_Specification.pdf`](Docs/Tesla_Chaalai_Project_Specification.pdf) — full spec doc (Part 1 + Part 2)
- [`Docs/Gameplay_Specification.md`](Docs/Gameplay_Specification.md) — Part 2: detailed gameplay specification (how every part of the game works)

Repo-r baki file (`CSE423_Tesla_Chaalai.py`, `Shuvo_Datta_Feature_4-6.py`) purono version, final na.

## Team
- Shuvo Datta (21101241) - Feature 4, 5, 6
- Md Asraful Islam Emon (21301012) - Feature 1, 2, 3
- Nowrin Tanhiad (23301677) - Feature 7, 8, 9

## Chalano (run)
Lab-er `OpenGL` setup folder-ta ekhon repo-tei ache: [`Final/OpenGL/`](Final/OpenGL) (PyOpenGL 3.1.7, Windows-er freeglut DLL soho). Alada kore kichu install korte hobe na, shudhu Python 3 lagbe.

1. Repo download koro (Code → Download ZIP), extract koro.
2. `Final` folder-e jao, jekhane game file ar `OpenGL` folder pashapashi ache.
3. Chalao:
```
cd Final
python CSE423_Sec08_Group9_Tesla_Chaalai.py
```
`OpenGL` folder-ta game file-er ek-i folder-e thakte hobe, na hole `import OpenGL` kaj korbe na.

## Controls
| Key | Kaj |
|---|---|
| Enter | khela shuru / porer level |
| W / Up | jore |
| S / Down | brake (thamle dhore rakhle pichone, ~12 km/h) |
| Space | shokto brake |
| A D / Left Right | ghora |
| C | camera bodlao: pichon theke / chalok-er chokh / jatri-r seat (passenger seat) / upor theke |
| V | pichone dekho |
| P | thamao |
| R | abar shuru |
| X | cheat (auto chalano) |
| E | charging |
| F | ura / landing |
| H | horn |
| G | graphics HIGH / LOW (LOW-e beshi FPS) |
| K | level 9 jitar por: arek khep (porer din: Din 2 bikel, Din 3 raat) |
| B | level 9 jitar por: bari firi (ajker hishab) |

## Levels
1 Gramer Rasta, 2 Local Bazaar, 3 Uttara, 4 Mirpur, 5 Mohammadpur, 6 Gulshan Traffic Zone, 7 Badda and U-Loop, 8 Progoti Soroni Roadwork, 9 300 Feet / Purbachal

## Ki ki ache (short)
- Speedometer (km/h), din/bikel/raat (raate street light, headlight, jola janala)
- Traffic (bus, BRTC dotola, mohila bus, auto, ulta dike rickshaw), signal, police, jonota
- Pothchari-ke dhakka dile pore jaoya animation + chalok-er dialogue
- Elakar nijer chehara: bazar-er dokan, Mirpur metro + Shewrapara station, Gulshan-2 circle,
  Mohammadpur goli, BRAC campus + main entrance, Badda U-loop, 300 Feet underpass

## Niyom
- Shudhu Lab 3 template-er OpenGL/GLU/GLUT function (depth test chalu; lighting/texture/blending nei)
- Font: shudhu GLUT_BITMAP_HELVETICA_18
