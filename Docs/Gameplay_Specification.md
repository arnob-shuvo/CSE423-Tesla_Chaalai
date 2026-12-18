# Part 2: Detailed Gameplay Specification (How Tesla Chaalai Works)

This part explains, area by area and system by system, how the finished game works: what the player does, what triggers each event, and what appears on the screen (messages, speech bubbles and animations). All on-screen lines are quoted exactly as they appear in the game.

## 1. Goal of the Game

The player drives a battery auto-rickshaw from a village road all the way to Purbachal (300 Feet), crossing nine areas of Dhaka on one continuous road. Along the way the player picks up passengers to earn money, keeps the battery charged, and keeps the rickshaw's Lifespan above zero while dealing with traffic, signals, police, angry crowds, a snatcher and live power lines. Crossing the final gate at Purbachal completes the day. The start screen shows the tagline "APNAR SHONTAN-KE TESLA DIN: NO LICENSE, NO BRAKE!" and the game begins when the player presses Enter.

## 2. Controls

The game is played entirely with the keyboard:

| Key | Action |
|---|---|
| W / Up arrow | Accelerate (in flight: climb) |
| S / Down arrow | Brake, or hold to reverse (in flight: descend) |
| A / D, Left / Right arrow | Steer left or right |
| SPACE | Hard brake |
| H | Horn ("Pip pip! Pip pip!") |
| F | Take off or land (300 Feet only) |
| C | Change camera view |
| V | Hold to look behind |
| Q / E | Move the camera closer or farther |
| N | Switch between day and night |
| M | Rain on or off |
| G | Graphics LOW (higher FPS) or HIGH |
| P | Pause |
| X | Cheat (autopilot) on or off |
| R / Enter | Restart the game |
| K / B | After finishing the day: next trip or go home |

## 3. On-Screen HUD

- Top left: a level badge with the area name, the day number, the time, money in hand, today's income, national damage ("Jatiyo Khoti") and the crash boxes.
- Top right: the rickshaw's Lifespan, the distance to the destination and the battery level.
- Bottom: a speedometer with large seven-segment digits in km/h, a P-R-N-D gear indicator (D while moving forward, R while reversing, N when stopped), a mini road showing the rickshaw's position, and the battery percentage.
- Short messages appear in the middle of the screen for every event, and the rickshaw driver also speaks in speech bubbles.

## 4. The Nine Areas

The road is continuous. Each area ends with a decorated gate made of red and yellow poles, a green banner showing the next area's name and a flower garland. Driving through the gate moves the player into the next area with the same speed and direction, so there is no loading screen. Each area has one main challenge:

1. Village Road (Gramer Rasta): a narrow road with no divider, shared by vehicles from both directions.
2. Local Bazaar: traffic signals start from this area.
3. Uttara: a political procession ("DABI MANTE HOBE") blocks the road. Message: "Samne michil! DABI MANTE HOBE - dan lane diye ghure jan". The driver says "ABAR MICHIL, MAMA! AJKE BARI FIRTE RAAT HOBE!". A hand-cart (thelagari) works as a ramp: driving up it fast makes the rickshaw jump over the procession ("Thelay chore URAAAN!"); too slow and the game says "Aste uthle laf hoy na! Pichone neme abar JORE uthun".
4. Mirpur: wrong-way battery rickshaws come straight at the player in the player's own lane. Shewrapara Metro Station (MRT Line 6) stands overhead.
5. Mohammadpur: the snatcher Fota Jahangir attacks (Section 7). Asad Gate is shown with a note about its history.
6. Gulshan Traffic Zone: entering shows a "CONGRATULATIONS! APNI OVIJAT ELAKAY ESHE PORECHEN" banner with falling confetti. The area has tall glass buildings with showrooms and name signs, the "GULSHAN-2 CIRCLE" roundabout, cross-road traffic at the intersections and AI traffic cameras.
7. Badda and U-Loop: BRAC University, and wrong-way rickshaws coming down the U-loop ramp. Near BRAC the driver says "MAMA, STUDENT HOILE BHARA HALF!".
8. Progoti Soroni Roadwork: barricades, an excavator and diversions; the player must drive around the closed part.
9. 300 Feet / Purbachal: the only area where the rickshaw can fly. High power lines hang over the road, and the final gate is the finish line.

## 5. Driving, Traffic and Crashes

- Traffic includes cars, buses (including red double-deckers, pink buses and BRAC University buses), trucks, pickups (some are police pickups), motorcycles, CNGs, vans, rickshaws and battery autos. Each vehicle stays in its lane, slows down behind a slower vehicle, stops at red lights and for crossing pedestrians, and changes lane when there is space, turning its nose slightly while doing so.
- Wrong-way rickshaws (Mirpur and the Badda U-loop) drive towards the player in the player's own lane.
- Hitting a small vehicle breaks it: it skids away and stays tilted on the road with darker, dusty colours and smoke, and other vehicles go around it. Message: "(Vehicle) bhenge gelo! Jatiyo khoti +150, Lifespan -5%" (+300 for a car). The damage is doubled if the player was driving the wrong way. A motorcyclist shouts "EKTU LAGSE, TATE KI HOISE?".
- Hitting a bus, truck or pickup overturns the rickshaw and ends the game.
- A sharp turn at high speed shows "Sabdhan! Ulte jacchen!" and the rickshaw rolls over. Two people walk in and set it upright: "Lokjon gari soja kore dilo. Cholun!".
- Speed breakers make the rickshaw bump: "Dhopash! Speed breaker - aste chalan".
- From Level 3 an ambulance with flashing red and blue lights comes from behind: "AMBULANCE ASHCHE! Dane-baame sore jayga din". Making way gives "BHALO KAJ! Ambulance-ke jayga dilen +20 taka". Blocking it for 3 seconds gives "Ambulance atke rekhechilen! Jatiyo khoti +100", after which the ambulance changes lane by itself. Hitting it costs 10% Lifespan and adds 500 taka of damage.

## 6. Traffic Signals, Police Chase and Battery Wire Cut

- Each signal cycles green for 6 seconds, yellow for 1.5 seconds and red for 5 seconds. Signals start at different times, and a countdown number shows next to the light.
- Approaching a red light fast shows "Lal batti! Thamun - sobuj hobe 3 s pore".
- Crossing the stop line on red shows a whistle message, "Phuuurrrr! (bashi) Lal batti bhenggechen! Dane-bame kete palan!", and a traffic police officer in a green jacket, blue cap and red baton runs after the rickshaw. The camera pulls back to show the chase.
- The officer runs fast forward but moves sideways slowly, so weaving left and right shakes him off. Surviving 10 seconds shows "Dane-bame kete police-ke fanki dilen!".
- If the officer stays right behind the rickshaw for about 1.5 seconds, he catches it ("Police rickshaw dhoreche, ultate chaiche!"). The rickshaw tilts and shakes, and the player must press A and D alternately, again and again, to break free before the officer finishes pulling (about 5 seconds).
- Breaking free shows "Jhakunite police-er hat fosko gelo! Rastay pore geche - palan!" and the officer falls on the road.
- Failing shows "Police: Lal batti bhangso? Tar kati!". The officer sits behind the rickshaw and cuts the battery wire in an animation of about two seconds. The battery drops to 0 and up to 200 taka is taken as "cha-pani": "Mama tar kete dilo! Charge shesh, 200 taka cha-pani. Pedal mere charge point-e jan". The game continues at pedal speed until the next charging point.
- In Gulshan a blue board reading "AI CAMERA CHOLCHE" hangs over each signal, with cameras whose red REC light blinks. Running the red light makes the camera flash white before the police arrive. Passing under it, the driver says "AI CAMERA CHOLCHE TATE KI, AMAR TO LICENSE-I NAI!".
- At the Gulshan cross-roads, cross traffic drives across while our light is red, waits at its own stop line while our light is green, and brakes if the rickshaw is in the junction. Hitting it costs 10% Lifespan and adds 300 taka of damage.

## 7. Pedestrians, Angry Crowd and Snatching

- Pedestrians walk on the footpaths, cross the road, wait at zebra crossings until our light is red, and run across when a vehicle approaches.
- Hitting a pedestrian at more than about 6 km/h throws the person to the roadside, where they lie injured. The screen shakes and flashes red, and 1000 taka of damage is added. Message: "Pothchari ahoto hoye rastar dhare pore ache!". The pedestrian shouts "BHALO HOYE JAO MASUD!" (or "MASUD, TUMI AR BHALO HOILA NA!") and the driver answers "TORE MAIRA AMI GHUMAMU, AMAR GHUM HOY NA!" or "AMI TANTESI, DEKHTESEN NA?". If a passenger is on board, the passenger gets upset and the fare drops.
- An angry crowd then forms: "Jonota khepe geche! Palan!". Several people, some with sticks, run straight at the rickshaw from both sides, with a 2-second head start for the player. Outrunning them or surviving 10 seconds shows "Jonota-ke pichone fele palalen!".
- If anyone in the crowd reaches the rickshaw ("Jonota dhore felche, ultate chaiche!"), the player presses A and D alternately, again and again, within about 5 seconds. Breaking free shows "Jhakunite jonota chhitke porlo! Palan!". Failing lets the crowd overturn the rickshaw and the game ends with "Jonota-r hate gonopituni".

Fota Jahangir, the snatcher, appears once in Mohammadpur:

1. "Pichone bike-e duijon... Fota Jahangir ashche!" A motorcycle with two riders speeds up from behind.
2. "Fota Jahangir auto thamaise!" It cuts in front and forces the rickshaw to stop, raising dust as it brakes.
3. "Apnar cheharay ekta chor chor bhab ache!", then "Fota Jahangir: Ja ache bair kor! Chupchap bair kor!", followed by two punches ("DHISHUM!") with screen shake.
4. He takes half of the player's money: "Ordhek raikha gelam, mama. Amrao manush. Bike-e dhakka dile ferot!". If the pocket is empty, he takes nothing and says "Dhur mia! Khali pocket-e auto chalan ken?".
5. He escapes on the bike. If the player catches up and hits the bike, the money comes back: "Taka uddhar! (amount) taka ferot, Fota Jahangir bike niye pore gelo!", and the bike falls and skids. Otherwise: "Fota Jahangir taka niye palalo!".

## 8. Passengers and Fares

- When the rickshaw is empty, a green pad appears ahead with a person waiting under a sign reading "MAMA, JABEN?". Stopping on the pad for about 1.3 seconds lets the passenger walk over and get in. Driving past the pad loses the passenger.
- Market-returning aunt (60 to 90 taka). Boarding: "Mama, begun niya jaitesi, aste chalaio!". Good trip: "Nao (fare) taka. Sabdhane chalaio.". Bumpy trip: "Begun pore gese! (fare) taka-i dilam."
- Late office worker (80 to 120 taka). Boarding: "Taratari! Boss khaiya felbo!". Good trip: "Time-moto! Ei nen (fare) taka!". Bumpy trip: "Aajkeo late... nen (fare) taka."
- University student (40 to 60 taka). Boarding: "Mama, half bhara, student!". Good trip: "Ei nen (fare) taka, half bhara.". Bumpy trip: "Eto jhakuni! (fare) taka-i den."
- Government officer (100 to 160 taka). Boarding: "Cholen. Tension nai, file-o dhire chole.". Good trip: "Ei nen (fare) taka. Ghush na, khushi hoye dilam.". Bumpy trip: "Tadonto committee hobe. Apatoto (fare) taka."
- Each passenger has a drop-off pad further ahead and a time limit. Stopping on the drop-off pad ends the trip and the passenger walks away.
- Fare rule: every crash during the trip cuts the fare by 20%, arriving late halves it, and a trip with no crash that arrives on time earns a 20 taka tip. Passing the drop-off point gives "Namar jayga periye gelen! Bhara nai!" and no fare.

## 9. Battery and Charging

- The battery drains faster at higher speed. At 20% the game warns "Battery 20%! Samner oboidho charging point-e thamun". At 0% it shows "Charge shesh, pedal mere cholche auto..." and the rickshaw moves only at pedal speed.
- Charging needs no key. Slowing down on the roadside charging pad makes the rickshaw stop by itself.
- A cable extends from the charging box to the rickshaw in about one second and sparks appear. Message: "Oboidho line theke charge nicche, ashpashe load-shedding!". Floating text reads "AMAR CHARGE, APNAR ELAKAR LOADSHEDDING!", and the lights in the nearby buildings go dark.
- The charging board reads "BIL DIBE JONOGON".
- Both the battery and the Lifespan refill, and a cut battery wire is repaired. When full: "Charge full, elakay bidyut firlo!". Driving away detaches the cable automatically.

## 10. Flight Mode (300 Feet / Purbachal Only)

- The player presses F. Flying needs Level 9, at least 35% battery, at least 15 km/h, and the rickshaw must not be under the underpass ring. If a condition fails, a message explains why, for example "Urte holo battery 35% lagbe".
- Take-off animation: the wheels fold inward, wings come out, the two rear thrusters show flames and the nose lifts up. Message: "TAKEOFF! Tesla urche!".
- In the air, W climbs, S descends and A or D steers. The rickshaw's shadow follows on the ground, the camera pulls back, and the battery drains faster.
- Before a high power line the game warns "Samne bidyut-er tar! W chepe upore uthun!". Touching a line gives an electric shock, the rickshaw falls to the ground and the game is over.
- Pressing F again lands the rickshaw ("Landing...", then "Shundor landing!"). With low battery it lands by itself: "Battery kom! Joruri landing".

## 11. Power-Line Hazards and Shock

- Each area has a fallen live wire across one lane: "SABDHAN! SAMNE CHHERA TAR - pash diye jan".
- Driving over it shows "Chhera tar-e shock! 11000 volt (Lifespan -20%)" with sparks, lightning and heavy shaking, and adds 500 taka of damage. The rickshaw is pushed out of the wire area and the game continues unless the Lifespan reaches 0.
- High wires matter only while flying; touching one in flight ends the game (Section 10).

## 12. Lifespan, Damage and Game Over

The table below lists how each event changes the Lifespan and the national damage:

| Event | Lifespan | National damage |
|---|---|---|
| Hitting a small vehicle | -5% | +150 (car +300), doubled when driving the wrong way |
| General crash (barricade, ambulance, cross traffic) | -10%, crash count +1 | Depends on the object (300 to 500) |
| Live-wire shock on the road | -20% | +500 |
| Hitting a pedestrian | No change | +1000 |
| Blocking an ambulance for 3 seconds | No change | +100 |
| Hitting a bus, truck or pickup | Game over | +2000 |
| Charging | Refills | No change |

The game is over when the Lifespan reaches 0, after 10 crashes, after hitting a bus, truck or pickup, when the crowd overturns the rickshaw, or when the rickshaw touches a high wire while flying. The game-over screen shows "LICENSE CHARA EMONI HOY, MAMA!" with the reason, and R restarts the game.

## 13. Finishing the Day: K (Next Trip) and B (Go Home)

Crossing the final gate at Purbachal shows "PURBACHAL POUCHHE GECHI!" and "DIN (n) SHESH", with six cards for today's income, money in hand, passengers carried, national damage, time taken and crashes.

- K, "arek khep" (next trip): the next day starts again from the village road. Money is kept, the battery is full and today's income resets. A banner shows for 5 seconds, for example "DIN 2 - BIKEL, Traffic beshi, police aro druto!". Each new day is harder, with more vehicles, faster police and faster battery drain. The time of day rotates: Day 1 morning, Day 2 afternoon, Day 3 night, then it repeats.
- B, "bari firi" (go home): shows "BARI FIRLAM!" and "AJKER HISHAB", the final summary of the day. Enter or R starts a brand-new game.

## 14. Camera Views

- C cycles four views: behind the rickshaw (chase view), the driver's eyes, the passenger seat and a top view.
- Holding V looks backward. A rickshaw has no rear-view mirror, so this works like the driver turning his head to look behind.
- Q and E move the chase camera closer or farther.
- The camera adjusts by itself during a police chase, during flight and on the Badda U-loop, and all camera movement is smooth.

## 15. Day, Afternoon, Night and Rain

- Morning: normal bright colours and a blue sky.
- Afternoon (Day 2): warm orange light and an orange sky.
- Night (Day 3, or N at any time): everything turns dark blue, street lights and shop lights stay bright, the sky is dark, and the rickshaw's headlight casts a cone of light on the road ahead.
- Rain (M): "BRISHTI SHURU! Rasta pichchhil, aste chalan", and the driver says "BRISHTI-TE O TESLA CHOLE, MAMA!". Rain falls continuously around the camera, slants more at higher speed, splashes on the road and turns the colours greyish. Pressing M again shows "BRISHTI THAMLO". Night and rain can be on together.

## 16. Cheat Mode (X)

Pressing X turns on autopilot ("Cheat: auto chalano CHALU"). The rickshaw then drives by itself: it keeps to its lane, avoids vehicles, stops at red lights, picks up and drops passengers, goes to a charging point when the battery is low, chases Fota Jahangir to recover the money, and flies in Level 9. Penalties are switched off: no police chase, pedestrians jump aside and live wires give no shock. This mode is meant for quickly demonstrating every level.
