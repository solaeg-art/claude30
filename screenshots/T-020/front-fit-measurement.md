# Front-page narrow-phone fit: measured (lead, 2026-12-07)

Local copy of branch t-020-task009 (a2d938d) with the planner switch on, real Chromium, the design v005 narrow-phone values
applied as a test style (brand and section-bar links font-size .8rem, section-bar gap .5rem, up to 420 px). Probe: probe.js.
The brand tagline (`.brand small`) is not displayed at these widths (computed display: none), as at the original base.

| Width | Without fit: page width | With fit: page width | Brand width (without / with) | Section bar (without / with) |
| --- | --- | --- | --- | --- |
| 320 | 378 | 320 (fits) | 191 / 159 | 123 / 90 |
| 360 | 378 | 360 (fits) | 191 / 159 | 123 / 118 |
| 420 | 420 | 420 (fits) | 191 / 159 | 148 / 125 |

Screenshot: front-320-with-fit.png ("Learn", "Farm planner" and "Sign in" on screen at 320 px, no sideways scrolling).

## Bound 479.98 px (design v006): measured before packet v014 authorization (lead, 2026-12-07)

Pass-2 work (branch t-020-task009 at 1b63e92) with only the planner's narrow-phone block bound changed from `max-width:420px` to
`max-width:479.98px` (I-001's own 420 px rule untouched), planner switch on. Probe: probe2.js. Each cell: page width / right edge of "Sign in".

| Width | Chromium | Firefox |
| --- | --- | --- |
| 320 | 320 / 314 | 320 / 314 |
| 360 | 360 / 354 | 360 / 354 |
| 420 | 420 / 414 | 420 / 414 |
| 421 | 421 / 409 | 421 / 409 |
| 428 | 428 / 409 | 428 / 409 |
| 430 | 430 / 410 | 430 / 410 |
| 440 | 440 / 420 | 440 / 420 |
| 471 | 471 / 451 | 471 / 451 |
| 479 | 479 / 459 | 479 / 459 |
| 480 | 480 / 472 | 480 / 472 |
| 600 | 600 / 580 | 600 / 580 |

Every width fits (page width equals the window; "Sign in" inside it) in both engines. Before the change (pass 2, bound 420) the page was
472 px wide at 421-471 px. Screenshot: front-430-with-479-fit.png.
