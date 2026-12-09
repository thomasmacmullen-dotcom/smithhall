# v0.11 Beta 1

Feature freeze. Door motion is now driven by frame updates rather than delayed callbacks; closing is blocked or reversed when the player occupies the opening. Restart resets doors and elevator, closes the map, and clears air time. Fall recovery returns the player to spawn without resetting the story. Elevator interaction is restricted to the lobby side and pending calls are cancelled at an ending. The elevator indicator is attached to its world-space panel. Removed redundant wall, adjusted furniture and closed a small east-core boundary. Hidden map skips updates.

## Manual regression
- Visit all named rooms, including 120C/120F, 190 extension and both stair enclosures.
- Open/close doors repeatedly; stand in opening during closing; restart mid-slide.
- Call elevator, restart before chime, approach from rear passage.
- Verify map orientation and objective, both endings, audio mute, performance.
- Verify no unintended exterior escape; stairs remain blocked at upper landing.

No runtime or collision simulation performed. Existing schematic and stair geometry retained.
