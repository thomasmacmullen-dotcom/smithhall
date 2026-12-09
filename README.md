# First Floor: Smith Hall

**Development release candidate: v0.11 RC1 | The Complete First Floor**

The stable `main` branch remains v0.10 until RC1 is accepted.

First Floor is a retro-style first-person exploration game built in Python with the Ursina engine. Inspired by narrative-driven games such as The Stanley Parable, it combines an ordinary university building with dry humor, unexpected instructions, and player-driven choices.

## The premise

Welcome to Smith Hall. Your instructions are simple: find Room 114. What happens next depends on whether you follow the narrator or explore on your own.

## Current features

- Navigable university-inspired floor plan with an east lobby, central corridor, and western wing.
- 21 interactive sliding doors, furnished classrooms, computer lab, offices, storage, restroom and conference room.
- Low-poly geometry, repeating surface textures, and fluorescent-style fixtures.
- Text-based narration, objective tracking, and two branching endings.
- Ambient fluorescent and elevator sounds, footsteps, door sounds, and an ending chime.
- Restart, audio toggle, F2 schematic map with objective highlighting, and F3 coordinate debugging.
- Two accessible stair enclosures and a decorative elevator with call light and arrival chime; no inter-floor travel yet.
- Door obstruction safeguards and fall recovery.

## Installation

The development environment used for this project is Windows, Python 3.13.7, and Ursina 8.3.0. Other environments have not been verified. A graphical desktop and a compatible graphics driver are required.

```bash
git clone --branch development https://github.com/thomasmacmullen-dotcom/smithhall.git
cd smithhall
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux, the equivalent activation command is `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python main.py
```

Run from the repository root. Keep the bundled `textures/` and `sounds/` directories intact. In PyCharm, select the virtual environment as the project interpreter and the repository root as the working directory.

## Controls

| Control | Action |
| --- | --- |
| W, A, S, D | Move |
| Mouse | Look around |
| E | Open or close a nearby door, or call the elevator |
| Shift | Run |
| R | Restart the story |
| M | Toggle audio |
| F2 | Toggle schematic floor map |
| F3 | Toggle debug display |
| Esc | Toggle mouse capture (subject to engine behavior) |

## Project structure

```text
smithhall/
├── main.py          # Player, input, audio, and narrative
├── building.py      # Geometry, doors and textures
├── floorplan.py     # Room bounds and narrative triggers
├── furniture.py     # Room furnishings
├── navigation_map.py # Schematic map
├── vertical_transport.py # Elevator call controller
├── CHANGELOG.md
├── RELEASE_CHECKLIST.md
├── RELEASE_NOTES.md
├── textures/        # Bundled PNG textures
├── sounds/          # Bundled WAV sound effects
├── requirements.txt
├── .gitignore
└── README.md
```

## Development history

| Version | Milestone |
| --- | --- |
| v0.5 | Working corridor and interactive doors |
| v0.6 | Expanded floor plan |
| v0.7 | Classroom furniture and hallway details |
| v0.8 | Branching narrative and two endings |
| v0.9 | Surface textures |
| v0.10 | Lighting and sound |
| v0.11 RC1 | Expanded first floor, map, collision safeguards and visual polish |

## Release status and testing

RC1 is a feature-frozen candidate based on Beta 2 Hotfix 5 (commit 436a09f7498b9876ae6f167b147af808714b7574). Local testing reported 24/24 Beta 1 checks and 18/18 Hotfix 5 checks passed. RC1 itself still requires fresh-install regression testing. See RELEASE_CHECKLIST.md.

## Roadmap

- v0.11: Publish the first-floor edition after RC1 acceptance.
- v0.12: Planned basement expansion, including IT support and server-room environments.
- Later: Additional floors and narrative branches.
- v1.0: A polished, complete playable experience.

## Assets and licensing

The bundled sound effects are original procedurally generated WAV files. No external audio or texture downloads are required. No explicit project license has been selected yet.

## Author

Thomas MacMullen
