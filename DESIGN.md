---
name: SmartGym
description: Adaptive home and gym workout planner paired with Indonesian daily meal recommendations in the Sodium Halo Gym Hall visual system.
world: "light-shadow-caustics-indoor-weather-sun"
colors:
  sun-amber: "#ffc24a"
  haze-amber: "#e5a32b"
  deep-amber: "#c88a1e"
  dusk-amber: "#9a6a12"
  ground-amber: "#6e4a0d"
  mirror-sun: "#ffd55a"
  silhouette-black: "#0b0b0b"
  hall-surface: "#151412"
  hall-elevated: "#1e1c19"
  hall-border: "#2e2920"
  warm-chalk: "#f4efe2"
  muted-sand: "#b5aa96"
  ink-amber: "#3b2806"
  signal-ok: "#4caf72"
  signal-danger: "#e0523a"
typography:
  display:
    fontFamily: "'Barlow Condensed', system-ui, sans-serif"
    fontSize: "4.5rem"
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "'Barlow Condensed', system-ui, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.025em"
  body:
    fontFamily: "'Public Sans', system-ui, -apple-system, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "'Public Sans', system-ui, -apple-system, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.25
rounded:
  none: "0px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
components:
  button-primary-amber:
    backgroundColor: "{colors.silhouette-black}"
    textColor: "{colors.sun-amber}"
    rounded: "{rounded.none}"
    padding: "12px 24px"
  button-primary-dark:
    backgroundColor: "{colors.sun-amber}"
    textColor: "{colors.silhouette-black}"
    rounded: "{rounded.none}"
    padding: "12px 24px"
  button-primary-dark-hover:
    backgroundColor: "{colors.mirror-sun}"
  input-field:
    backgroundColor: "{colors.silhouette-black}"
    textColor: "{colors.warm-chalk}"
    rounded: "{rounded.none}"
    padding: "10px 14px"
  card-surface:
    backgroundColor: "{colors.hall-surface}"
    textColor: "{colors.warm-chalk}"
    rounded: "{rounded.none}"
    padding: "20px"
---

# Design System: SmartGym

## Overview

**Creative North Star: "Sodium Halo Gym Hall"**

SmartGym treats daily workout planning and Indonesian nutrition tracking as an architectural sodium-lit athletic hall anchored by a stark silhouette console. Rather than relying on neon-purple gradients, floating glass cards, or generic SaaS templates, the interface divides clearly between flooded Haze Amber action regions and matte Silhouette Black operational workspaces.

On the public surface, full-bleed amber establishes athletic energy while keeping interactive controls (Home vs Gym switching, exercise movement visuals, and Indonesian meal summaries) grounded in crisp dark panels below the horizon. Inside the signed-in application, dark Hall Surface containers protect long-session readability while reserving Sun Amber strictly for primary actions, active toggles, and illuminated muscle targets.

**Key Characteristics:**
- Flooded Haze Amber atmospheric fields paired with matte Silhouette Black operational docks.
- Condensed heavy uppercase display headings balanced by crisp neutral sans body copy and tabular numerals.
- Flat zero-radius rectilinear containers defined by 1px hairline borders instead of floating drop shadows.
- Purpose-built exercise posture diagrams and front/back anatomical muscle maps illuminated in Sun Amber.

## Colors

A disciplined monochrome-amber and warm-charcoal palette calibrated for high contrast across both dark training halls and bright amber surfaces.

### Primary
- **Sun Amber** (`#ffc24a`): Primary action buttons on dark backgrounds, active toggle pills, active muscle highlights, and key calorie/streak totals.
- **Haze Amber** (`#e5a32b`): Full-bleed atmospheric surface for hero regions and high-priority operational banners.
- **Mirror Sun** (`#ffd55a`): Luminous solar disc fill and hover state for Sun Amber primary actions.

### Secondary
- **Deep Amber** (`#c88a1e`) and **Ground Amber** (`#6e4a0d`): Architectural pillar bands and subtle hairline dividers on amber regions.
- **Ink Amber** (`#3b2806`): Secondary readable body copy placed directly over Haze Amber backgrounds (tinted from the surface hue rather than neutral gray).

### Neutral
- **Silhouette Black** (`#0b0b0b`): Primary app canvas, dark session strip, input wells, and primary button fill on amber regions.
- **Hall Surface** (`#151412`): Cards, sidebar shell, and structured panels.
- **Hall Elevated** (`#1e1c19`): Secondary action buttons, hover surfaces, and equipment badges.
- **Hall Border** (`#2e2920`): 1px structural dividers and container outlines.
- **Warm Chalk** (`#f4efe2`) and **Muted Sand** (`#b5aa96`): Primary and secondary text on dark surfaces.

### Semantic
- **Signal OK** (`#4caf72`): Completed meals, completed workout sets, and positive service status.
- **Signal Danger** (`#e0523a`): Validation alerts, failed requests, and disconnect actions.

**The Horizon Split Rule.** Atmospheric Haze Amber owns persuasion headers and top-level status banners, while Silhouette Black owns dense workout cards, meal ledgers, and forms.

**The Zero-Glow Restraint Rule.** Sun Amber illumination is reserved for anatomical muscle highlights, posture diagram targets, and the primary action; decorative neon glows around buttons or borders are forbidden.

## Typography

**Display Font:** Barlow Condensed (fallback: system-ui, sans-serif)
**Body Font:** Public Sans (fallback: system-ui, -apple-system, sans-serif)

**Character:** Heavy condensed athletic signage headlines paired with clean geometric sans-serif copy and aligned tabular figures for calories, sets, reps, and weights.

### Hierarchy
- **Display** (800, 3rem to 4.5rem, line-height 0.95, letter-spacing -0.025em): Hero headlines and section openers, set in uppercase Barlow Condensed.
- **Headline** (800, 1.875rem to 2.25rem, line-height 1.05): Page titles and primary panel headings.
- **Title** (700, 1.125rem to 1.5rem, line-height 1.25): Meal slots, workout day titles, and chart questions.
- **Body** (400 to 600, 0.875rem to 1rem, line-height 1.5, max 65-75ch): Descriptions, meal ingredients, progression notes, and form fields.
- **Label** (600, 0.75rem, line-height 1.25): Equipment tags, dates, macro units, and navigation group headers.

**The Tabular Numerals Rule.** Every calorie counter, set-by-rep value, rest timer, weight log, and probability percentage uses `font-variant-numeric: tabular-nums` so numbers align cleanly across rows and live countdowns.

## Layout

Desktop marketing sections align to a `max-w-7xl` (`1280px`) container with generous horizontal padding (`16px` mobile, `24px` tablet, `40px` desktop), transitioning cleanly from a 12-column asymmetric hero to a 2-column architectural workflow band and a 4/8 interactive muscle explorer.

Inside the authenticated workspace, `AppShell` provides a collapsible `256px` / `76px` left navigation rail on desktop (`>= 768px`) and a sticky top bar with a slide-over drawer on mobile (`< 768px`). Dashboard uses an asymmetric `7/5` grid prioritizing today's workout and meal check-ins, while Meals (`3-column`), Workouts (`7-day tab strip + 2-column exercise grid`), and Progress (`8/4` chart + logger) adapt cleanly to single-column stacking without horizontal overflow down to `390px`.

## Elevation & Depth

Surfaces are strictly flat by default. Depth and hierarchy come from tonal stepping (`#0b0b0b` -> `#151412` -> `#1e1c19`), 1px crisp borders (`#2e2920`), and the high-contrast switch between Haze Amber and Silhouette Black rather than floating box shadows.

**The Flat-By-Default Rule.** Cards, modals, drawers, and buttons carry zero blur shadows at rest; active states shift fill and border color directly.

## Shapes

All containers, buttons, inputs, badges, and progress bars use crisp `0px` rectilinear corners (`rounded.none`) anchored by 1px solid borders, reinforcing the architectural gym-plate and scoreboard aesthetic and avoiding uniform pill shapes.

## Components

### Buttons
- **Shape:** Rectilinear (`0px` radius), minimum `44px` touch target height.
- **Primary on Dark:** `#ffc24a` fill, `#0b0b0b` bold text, `12px 24px` padding; hover shifts to `#ffd55a`.
- **Primary on Amber:** `#0b0b0b` fill, `#ffc24a` bold text, `12px 24px` padding; hover shifts to `#1e1c19`.
- **Secondary / Toggle:** `#1e1c19` or transparent fill with `1px solid #2e2920` (or `#0b0b0b` on amber), shifting border to `#ffc24a` on hover.
- **Focus:** `2px solid #ffc24a` outline (`#0b0b0b` on amber regions) with `2px` offset.

### Inputs / Fields
- **Style:** `#0b0b0b` background, `1px solid #2e2920`, `0px` radius, `10px 14px` padding, `#f4efe2` text, visible `<label>` above every control.
- **Focus:** Border shifts to `#ffc24a` paired with a 2px visible focus ring.

### Navigation
- **Style:** Grouped vertical destinations (`HARIAN`, `PELACAKAN`) in a `#151412` rail; active route uses `rgba(255, 194, 74, 0.15)` fill, full `1px solid #ffc24a` border, and `#ffc24a` text + icon so state survives icon-only collapse.

### Signature Components (`ExerciseVisual` & `MuscleMap`)
- **ExerciseVisual:** `144px` (`h-36`) or `112px` (`h-28`) `#0b0b0b` frame with a centered movement posture SVG whose active target muscle glows `#ffc24a` against `#f4efe2` body outlines, accompanied by an equipment badge (`#1e1c19`, `1px solid #3d362b`).
- **MuscleMap:** Dual front/back anatomical silhouette (`#1b1915` fill, `#3d362b` stroke) lighting active target muscle regions in `#ffc24a`.

## Do's and Don'ts

### Do:
- **Do** keep `0px` corners and 1px hairline borders consistent across cards, buttons, and inputs.
- **Do** highlight target muscles in `#ffc24a` on `#0b0b0b` frames inside `ExerciseVisual` and `MuscleMap`.
- **Do** use `#3b2806` for secondary text on Haze Amber surfaces to maintain WCAG AA contrast.
- **Do** ensure every interactive control meets a minimum `44px` tap target and displays a clear focus ring.

### Don't:
- **Don't** add pill border-radius, floating drop shadows, glassmorphism blur, or blue-purple gradients.
- **Don't** place gray text on `#e5a32b` amber backgrounds.
- **Don't** omit loading, empty, or error states on data-driven views, and never render fabricated metrics without a simulation label.
