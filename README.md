
# IESL Randomizer (by Iper)

Have you ever dreamt of being able to randomly generate a team with your favourite IESL players? Now you can! Just choose the formation and start gambling!

## How to use

1. Go to the [releases](https://github.com/Iperforce27/IESLRandomizer/releases) tab and download the most recent one
2. Unpack the zip file
3. Run the exe
4. Input the number of players for each role, choose whether you want to randomize the staff (coach and manager)
5. Click "Randomize!"

>Note: the IESL.xlsx file and the Images folder must be in the same folder as the .exe file for it to work.

## Modding guide

You can freely change the players for the randomization

1. Delete, modify or add the row you want to the sheet of the corresponding role
2. Add or replace the image in the Images folder (the image must be in .webp format, and the name must be "{text in the image column of the sheet}.webp")

As of v26.11, images are now stored in a folder instead of a zip file, which makes it a bit easier to modify.

## Patch Logs

- **v0.1**
    1. File created
    2. Randomizes GK

- **v1**
    1. Now also randomizes DFs, MFs, FWs, CO and MG (4-3-3 formation)

- **v2**
    1. Added ability to choose a formation
    2. ~~Fixed the bug for which the same player would be picked twice in a row (hopefully)~~

- **2 v1**
    1. Script completely remade in python (should now work on every system equally)
    2. Now the same player cannot be present twice
    3. It now has a GUI and is not a command line executable
    4. Player list updated

- **v26.10 (official release)**
    1. Revamped code, now uses an xlsx file
    2. Now displays images
    3. Added little window icon

- **v26.11**
    1. Now uses a folder and not a zip file for images
    2. Images now have transparency
    3. The team window now has a new layout for better readability
    4. Can now choose the number of GKs
    5. Player list updated (IESL4)
    6. Implemented copy-paste mode
