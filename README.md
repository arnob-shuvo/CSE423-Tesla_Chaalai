# Tesla Chaalai

A 3D battery-rickshaw driving game set on the roads of Dhaka, made with Python and OpenGL.

**CSE423 Computer Graphics Lab Project · Fall 2026 · Section 08 · Group 9**

## ✅ The submitted file

### [`SUBMITTED_GAME/CSE423_Sec08_Group9_Tesla_Chaalai.py`](SUBMITTED_GAME/CSE423_Sec08_Group9_Tesla_Chaalai.py)

This is the only file we submitted (buX project submission form, 14 Dec 2026, 2:40 AM). It has not been changed since.

🎬 **[Watch the demo video](https://drive.google.com/drive/folders/1RCbtHWSJLHwcw2OhP259L7MXMJHFR5xr?usp=sharing)** (about 15 minutes; sound and voices were added to the video afterwards)

## 📁 What is in each folder

| Folder | What it is | Submitted? |
|---|---|---|
| [`SUBMITTED_GAME`](SUBMITTED_GAME) | The final game, with the lab `OpenGL` folder it needs to run | ✅ **Yes** (the game file) |
| [`Docs`](Docs) | Project specification: [full PDF](Docs/Tesla_Chaalai_Project_Specification.pdf) and [detailed gameplay](Docs/Gameplay_Specification.md) | No, for reading |
| [`Web_Version`](Web_Version) | Extra: the same game in a browser. **[Play it here](https://tesla-chaalai.vercel.app)** | No, made later |
| [`Sound_Version`](Sound_Version) | Extra: the same game with sound effects and the demo video's voices | No, made later |
| [`Old_Versions`](Old_Versions) | Early development files, kept for history | No |

## 👥 Team

| Name | ID | Features |
|---|---|---|
| Md Asraful Islam Emon | 21301012 | 1, 2, 3 |
| Shuvo Datta | 21101241 | 4, 5, 6 |
| Nowrin Tanhiad | 23301677 | 7, 8, 9 |

## ▶️ How to run the submitted game

You need Windows and Python 3. Nothing else has to be installed.

1. On this page, click **Code → Download ZIP** and extract it.
2. Open a terminal in the extracted folder and run:

```
cd SUBMITTED_GAME
python CSE423_Sec08_Group9_Tesla_Chaalai.py
```

Keep the `OpenGL` folder next to the game file, or the game will not start.

## 🎮 Controls

| Key | Action |
|---|---|
| Enter | Start the game |
| W or ↑ | Accelerate |
| S or ↓ | Brake; keep holding to reverse |
| A D or ← → | Steer |
| Space | Hard brake |
| Q / E | Camera closer / farther |
| F | Take off / land (300 Feet only) |
| H | Horn |
| C | Change camera |
| V | Look behind |
| N | Day / night |
| M | Rain on / off |
| G | Graphics high / low (low gives more FPS) |
| P | Pause |
| R | Restart |
| X | Autopilot (cheat) |
| K / B | After level 9: next trip / go home |

To charge the battery, stop at a charging station. Charging starts by itself.

## 🗺️ Levels

1. Gramer Rasta
2. Local Bazaar
3. Uttara
4. Mirpur
5. Mohammadpur
6. Gulshan Traffic Zone
7. Badda and U-Loop
8. Progoti Soroni Roadwork
9. 300 Feet / Purbachal

<details>
<summary>Technical details</summary>

- Uses only the OpenGL/GLU/GLUT functions from the Lab 3 template, plus the depth test. No lighting, textures or blending.
- The `OpenGL` folder is the lab setup (PyOpenGL 3.1.7 with the freeglut DLL for Windows).
- Submitted file check: 432,911 bytes, MD5 `0c6eaa2b9cb0421562e5abf73871ac5c`.

</details>
