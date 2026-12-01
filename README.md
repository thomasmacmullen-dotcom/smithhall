# First Floor: Smith Hall

**Stable development milestone: v0.10 | Lighting & Sound**

First Floor is a retro-style first-person exploration game built in Python with the Ursina engine. Inspired by narrative-driven games such as The Stanley Parable, it combines an ordinary university building with dry humor, unexpected instructions, and player-driven choices.

## The premise

Welcome to Smith Hall. Your instructions are simple: find Room 114. What happens next depends on whether you follow the narrator or explore on your own.

## Current features

- Navigable university-inspired floor plan with an east lobby, central corridor, and western wing.
- Interactive sliding doors and a furnished classroom.
- Low-poly geometry, repeating surface textures, and fluorescent-style fixtures.
- Text-based narration, objective tracking, and two branching endings.
- Ambient fluorescent and elevator sounds, footsteps, door sounds, and an ending chime.
- Restart, audio toggle, and coordinate debugging.

## Installation

The development environment used for this project is Windows, Python 3.13.7, and Ursina 8.3.0. Other environments have not been verified. A graphical desktop and a compatible graphics driver are required.

```bash
git clone https://github.com/thomasmacmullen-dotcom/smithhall.git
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
| E | Open or close a nearby door |
| Shift | Run |
| R | Restart the story |
| M | Toggle audio |
| F3 | Toggle debug display |
| Esc | Toggle mouse capture (subject to engine behavior) |

## Project structure

```text
smithhall/
├── main.py          # Player, input, audio, and narrative
├── building.py      # Geometry, doors, textures, and furniture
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

## Release status and testing

v0.10 is the current stable development baseline, not a feature-complete v1.0. The developer confirmed the original v0.10 build works locally. The GitHub asset layout has since been corrected; a fresh-clone runtime test remains recommended.

To smoke-test a fresh installation, enter Room 114, follow the narrator to Room 190, restart with R, then explore the western wing after visiting Room 114. Check door interactions, textures, footsteps, ambient audio, and the M toggle.

## Roadmap

- v0.11: Reactive narration, environmental storytelling, and additional discoveries.
- Later milestones: More room interiors, narrative branches, improved restart reliability, and automated checks.
- v1.0: A polished, complete playable experience.

## Assets and licensing

The bundled sound effects are original procedurally generated WAV files. No external audio or texture downloads are required. No explicit project license has been selected yet.

## Author

Thomas MacMullen
