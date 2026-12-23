# Tesla Chaalai: sound effect version (additional)

This is **not** the submitted version. The submitted game is [`SUBMITTED_GAME/CSE423_Sec08_Group9_Tesla_Chaalai.py`](../SUBMITTED_GAME), unchanged.

`Tesla_Chaalai_Sound.py` imports the submitted file as it is and plays sound effects with pygame while the game runs:
motor hum that follows the speed, rain, police siren, ambulance siren, horn, coin, crash, bubble pop, passenger bell,
level chime, live-wire zap, take-off whoosh, win and game-over tunes, and the illegal charging sound (plug, hum, unplug). These effects are generated in code.

It also plays the same Bangla voice lines as the demo video (passengers, fares, "Mama, jaben?", police, Fota Jahangir, the driver...).
The voice files are read from `../Web_Version/voice`, so keep the repo folders together
(or copy that `voice` folder next to `Tesla_Chaalai_Sound.py`).

No line of the submitted game is changed, and no OpenGL function is added.

## Run
```
pip install pygame
cd Sound_Version
python Tesla_Chaalai_Sound.py
```
It finds the game file and the lab `OpenGL` folder in `../SUBMITTED_GAME`. Without pygame the game still runs, just without sound.
