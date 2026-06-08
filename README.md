# KivCyNes
------------------------------------------
AUTHOR

### Sk Sahil (sahil-pixel)
GitHub: https://github.com/Sahil-pixel

------------------------------------------

Kivy Based NES Emulator 
KivCyNes – Kivy NES Emulator (Android Ready)

A Kivy-based NES emulator frontend using the Cynes emulator core, with a custom Python-for-Android recipe for building native .so bindings via CMake + pybind11.
https://github.com/Youlixx/cynes

------------------------------------------------------------

FEATURES

- NES emulation using custom Cynes C++ core
- Touch-based virtual gamepad (Kivy UI)
- Real-time framebuffer rendering using NumPy → Kivy Texture
- 60 FPS game loop
- Android support via Buildozer + python-for-android recipe
- Custom native build system using CMake + pybind11

------------------------------------------------------------

PROJECT STRUCTURE
```
KivCyNes/
├── main.py                  (Kivy emulator frontend)
├── buildozer.spec          (Android build config)
├── nes_reciepe/            (custom p4a recipe)
│   └── cynes_recipe.py              
├── assets/
│   └── ROMS (.nes files)



```
HOW IT WORKS
```
NES ROM
↓
Cynes C++ Emulator (CPU + PPU + APU)
↓
Python binding (emulator.so)
↓
NumPy framebuffer (RGB array)
↓
Kivy Texture rendering
↓
Screen output (Android / Desktop)

------------------------------------------------------------

INPUT FLOW

Touch Buttons → Bitmask Controller → NES Input Register

------------------------------------------------------------
```
INSTALLATION (DESKTOP)

pip install kivy numpy

git clone https://github.com/Sahil-pixel/KivCyNes
cd KivCyNes
python main.py

------------------------------------------------------------

ANDROID BUILD (BUILDOSER)

Install dependencies:

pip install buildozer python-for-android cython
sudo apt install -y git zip unzip openjdk-17-jdk

Build APK:

buildozer android debug

------------------------------------------------------------

BUILDOSER CONFIGURATION

requirements = python3,kivy,numpy,cynes
android.archs = arm64-v8a
android.minapi = 24
p4a.local_recipes = ./nes_reciepe

------------------------------------------------------------

CUSTOM CYNES RECIPE

This recipe builds the Cynes C++ emulator for Android.

Output:
emulator.so → cynes/emulator.so

------------------------------------------------------------

CONTROLS
```
Left   → <
Right  → >
Up     → U
Down   → D
A      → Button A
B      → Button B
START  → Start
SELECT → Select
```
------------------------------------------------------------

DEMO VIDEO

## 📺 Demo Video

[![Watch Demo](https://img.youtube.com/vi/C7leS62fs4w/0.jpg)](https://youtube.com/shorts/C7leS62fs4w?si=bp2l9hPheYjVnbbS)

------------------------------------------------------------

KNOWN ISSUES

- Audio (APU) not fully synced yet
- Frame timing depends on device performance
- Touch layout scaling may vary
- No save/load state system yet

------------------------------------------------------------

FUTURE IMPROVEMENTS

- NES APU audio synchronization
- Save / load states
- Bluetooth controller support
- DPI-aware UI scaling


------------------------------------------------------------

ADVANCED NOTES

Cynes requires:
- C++ core
- CMake build system
- pybind11 bindings
- Android NDK compilation

------------------------------------------------------------


------------------------------------------------------------
