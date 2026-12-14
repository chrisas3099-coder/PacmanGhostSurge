# Pacman Ghost Surge — Test Report

Tested with the timer at 3000 ms.

| # | Check | Pass / Fail | Notes |
| --- | --- | --- | --- |
| 1 | Game opens with no terminal errors | Pass | Game launched successfully with no startup errors. |
| 2 | Pacman and four original ghosts appear | Pass | Pacman appears and the game starts with four ghosts. |
| 3 | Timer fires on schedule | Pass | Ghost count increased from 4 to 8 at 3 seconds. |
| 4 | Ghosts double, not triple | Pass | Each ghost type doubled correctly: 2, 4, 8, 16, 32. |
| 5 | Each type stops at 32 | Pass | All four ghost types reached 32 without exceeding the limit before Game Over. |
| 6 | Every duplicated ghost moves | Pass | Retested after fixing movement counters. All duplicated ghosts move consistently without getting stuck. |
| 7 | Ghost count on screen matches the terminal total | Pass | Terminal total of 128 matched the on-screen ghost count. |
| 8 | Touching a ghost removes it and lowers the count | Pass | Ghosts disappear upon contact, and the ghosts removed counter increases correctly. |
| 9 | Touching a ghost does not end the game | Pass | Gameplay continued normally after Pacman removed ghosts. |
| 10 | Game Over happens at 128 ghosts and not before | Pass | Gameplay continued below 128 ghosts and Game Over triggered at exactly 128. |
| 11 | Survival time and ghosts removed show correctly | Pass | Both displays matched: 30 seconds survived and 72 ghosts removed. Text displayed without overlapping. |
| 12 | Press ENTER to restart the game | Pass | Pressing ENTER successfully restarted the game and allowed gameplay to continue. |
| 13 | Press ESCAPE to close without errors | Pass | Retested after adding exit(). Game closed without terminal errors. |
| 14 | Click the window's X to close without errors | Pass | Retested after adding exit(). Game closed without terminal errors. |
## Bug log
### Bug 1: Duplicated ghosts get stuck
- Check number: 6
- What happened: Some duplicated ghosts appeared to get stuck after leaving their starting positions.
- Error text: None
- Cause: Ghosts of the same type shared movement counters, causing incorrect movement and getting stuck against walls.
- Fix: Updated all four ghost movement loops to use individual turn and steps counters. Retested successfully.

### Bug 2: Error when pressing ESCAPE
- Check number: 13
- What happened: The game closed, but an error appeared in PowerShell.
- Error text: pygame.error: display Surface quit
- Cause: pygame.quit() shut down Pygame, but the Game Over loop continued trying to draw on the closed display.
- Fix: Added exit() immediately after pygame.quit() in the ESCAPE condition. Retested successfully.

### Bug 3: Error when clicking the window's X
- Check number: 14
- What happened: The game closed, but an error appeared in PowerShell.
- Error text: pygame.error: display Surface quit
- Cause: pygame.quit() shut down Pygame, but the Game Over loop continued trying to draw on the closed display.
- Fix: Added exit() immediately after pygame.quit() in the window close condition. Retested successfully.