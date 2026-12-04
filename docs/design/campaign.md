# Campaign design proposal

Status: **proposal, the owner picks.** Nothing here is built. Tracks issue #1.
Replaces the single-map "capture every flag" loop in [GDD.md](../../GDD.md) with a short story
campaign. Everything below is grounded in what `src/` already has: 6 soldier classes
(`SOLDIER_CLASSES`), 5 drone types (`DRONE_TYPES`), hold-the-flag objectives (`Flag`), Tiled maps
(`Map`), flag tiers (`FLAG_TIERS`), the Squad Leader's recruit-by-proximity, and the existing
effects. Undertale is an inspiration for two ideas only (choices change the ending; bosses have a
short special fight phase). Nothing of its characters, text, art, music, UI or presentation is used.

Size key used below: **S** = a few days, **M** = about a week or two, **L** = several weeks.

## 1. Campaign outline

Eight short levels, about 5-8 minutes each. Levels 1-6 each introduce one soldier class and,
for 1-5, one drone type. Levels 7-8 add no new unit; they add the story choice and the finale.
"Reuse" means the existing flag-hold loop on the existing map (cut down to a region); "new map"
means a new small Tiled map.

| # | Name | Introduces | Objective | Map idea | Story beat |
|---|---|---|---|---|---|
| 1 | Dead Air | Assault + Scarab | Free 1 soldier, hold 1 flag | Reuse: a corner of the current map | You wake in a silent relay hut. ARGUS's signal never reached you, and the first soldier you pass blinks and looks back. |
| 2 | Outpost Row | Sniper + Wasp | Hold 2 flags against fast Wasp skirmishers | Reuse: the "Outpost" tier area | Your sniper says the Wasps move like they are listening to something. They are. |
| 3 | Relay Station | Radio Operator + Spider | Hold the relay flag while Spiders flank | New map: tight corridors and a yard | The radio operator hears ARGUS's carrier tone and can tell you where its signal is strongest. |
| 4 | The Foundry | Machine Gunner + Hornet | Hold 3 flags; Hornets kite from range | New map: factory floor with cover | Hornets hold their distance and watch. ARGUS is learning how you fight. |
| 5 | Siege Road | Anti-Tank + Centipede | Hold 2 flags, then **boss 1** | Reuse: "Bastion" tier area plus a boss arena | Something long and armored blocks the only road north. |
| 6 | Scorched Yards | Grenadier | Clear drone clusters, hold 3 flags | Reuse: wide open ground, clusters of mixed drones | The grenadier says she has seen this ground before the signal took her. Not every drone here is hostile yet. |
| 7 | Hive Gate | (none) | Reach the gate, **boss 2**, first big choice | New map: hive entrance | A downed drone stops fighting and just stares at you. The squad waits for your call. |
| 8 | The Core | (none) | Cross the core, **boss 3**, ending | New map: ARGUS core | ARGUS speaks through every soldier at once. It asks what you plan to do with its hive. |

Needs new maps: 3, 4, 7, 8 (4 maps). Levels 1, 2, 5, 6 reuse the current map by region.
Levels 1-2 can double as the tutorial; the current `Tutorial` overlay stays on level 1.

## 2. Carried-squad rules

Shared by both options: soldiers you free carry to the next level with their class and current
HP; the Squad Leader's own rank buffs carry too. Today `rank_up()` is a random stat roll on each
flag capture, so carried state needs a small saved "roster" record (class, HP, name).

### Option A: Forgiving roster (recommended)
- **Cap:** 8 soldiers. Over the cap, the extra freed soldier goes home safe and is not carried.
- **Healing:** full heal between levels.
- **A soldier dies:** gone for good. Their name goes on a short "lost" list shown on the level-end
  screen.
- **Losing a run:** the Squad Leader dying restarts the current level with the roster as it was
  when the level began. No game over for the whole campaign.
- Cost: low tension; the only permanent stake is soldiers lost inside a level you then finish.
- Gain: easy to build and to balance, hard to get stuck, friendly to a short game.

### Option B: Hard campaign
- **Cap:** 6 soldiers. **Healing:** 50% of missing HP between levels; Radio Operators heal a bit
  more.
- **A soldier dies:** gone for good, and the Squad Leader takes a morale hit (a small max-HP
  penalty for the next level).
- **Losing a run:** 3 "retries" per campaign. When they run out, the campaign ends and you start
  over from level 1.
- Cost: much harder to balance (the current numbers are not balanced, see GDD), and a full
  restart can feel punishing in a 6-8 level game. Needs a save file.
- Gain: losing soldiers really hurts, matching the owner's "losing them matters".

Owner picks: A, B, or A with the retries from B.

## 3. Branching and endings

Both options use one tiny saved record (a few counters and named flags) written at level end.

### Option A: Reprogram vs destroy (recommended)
- **The choice:** from level 3 on, a drone that is badly damaged goes "stunned" for a few seconds.
  Standing next to it and holding the interact key for about 2 seconds **reprograms** it: it
  fights for you for the rest of that level. Shooting it instead **destroys** it. Reprogramming is
  slower and risky; destroying is the default.
- **Tracked as:** `reprogrammed` and `destroyed` counters, plus two story flags set at the
  level 7 gate and the level 8 core (spare ARGUS's hive or not). About 4 values in total.
- **Endings (3):**
  1. **Silence:** you mostly destroyed. ARGUS falls and the hive dies with it. Soldiers wake, but
     the world is quiet and you are the last one who knew the drones.
  2. **New Signal:** you mostly reprogrammed. You take ARGUS's channel and the hive follows you.
     Humanity is freed, and it is unclear whether you are still just one of them.
  3. **Split Channel:** a mix. The hive splits; some drones stay loyal to you, some go feral.
     An open ending.
- Cost: new "stunned" drone state, a hold-to-interact input, and allied drones (a drone faction
  swap that keeps the no-friendly-fire rule). Size **M**. Three ending cards plus level-8 variants.
- Gain: fits the mind-control premise directly (you free minds; the question is whether to free
  the drones' too), changes how you play every level, and is cheap to track.

### Option B: Who you free
- **The choice:** at four forks (levels 3, 5, 6, 7) two soldiers are in danger at once and you
  can reach only one in time. Each is a named character with a one-line memory.
- **Tracked as:** a set of named soldiers freed and still alive at the end.
- **Endings (3):** based on which named soldiers are alive: "Everyone home", "Costly victory",
  "Alone" (nobody left).
- Cost: needs a timed "rescue" mechanic and hand-written named characters; each fork is its own
  scripted event. Size **M-L**, mostly writing and level scripting.
- Gain: stronger attachment to the squad, and it pairs well with squad Option B.

Owner picks: A, B, or A plus one named-soldier fork as a light extra.

## 4. Bosses

All three are built from existing art; the sheets only need scaling (Centipede head and segments,
Hornet, Scarab). ARGUS's body would be a plain shape plus a scaled Scarab sprite unless the owner
approves new art later.

1. **The Long Warden** (level 5): a giant Centipede, about 4x the head size, body segments
   trailing behind it. It charges and sweeps its body across the arena.
2. **The Conductor** (level 7): a large Hornet that stays out of reach and directs waves of Wasps
   over the drones' own radio. Killing Wasps does not hurt it; breaking its signal does.
3. **ARGUS Eye** (level 8): a stationary scaled-up drone body with ring-shaped shot patterns; the
   ending choice is made during its last phase (finish it, or reprogram it).

### Fight mechanic, Option 1: Pattern phase (recommended)
- **How it starts:** when the boss drops to 66% and 33% HP it locks the arena in a glowing ring and
  starts a phase. Between phases it is a normal fight with the squad.
- **Controls:** the same as the rest of the game (WASD to move). The leader dodges telegraphed
  shot lanes and rings (the existing plasma dot sprite plus simple shapes). The squad is frozen and
  invulnerable during the phase, so only the leader's movement matters.
- **Length:** about 8 seconds per phase, 2 phases per boss.
- **Reward:** after surviving a phase the boss is stunned for 5 seconds and takes double damage.
- **Fit:** reuses movement and the existing projectile and effect code; nothing new to learn.
- Cost: a pattern system (lanes, rings, timers) per boss. Size **M**.
- Gain: reads clearly as a different phase, and uses the same skill as the rest of the game.

![Pattern phase mockup](img/boss-pattern-phase.png)

### Fight mechanic, Option 2: Weak-point timing phase
- **How it starts:** at the same HP thresholds the boss freezes and exposes one glowing weak point.
- **Controls:** the leader aims with the mouse as usual; a timing bar sweeps across the bottom.
  Click when the marker is in the green zone. Three hits in a row end the phase.
- **Length:** about 10 seconds. Missing makes the boss fire a small volley at the leader.
- **Squad link:** each soldier class in your squad widens the green zone (Sniper wide, Grenadier a
  bit, others small), so the carried squad matters in the fight.
- **Fit:** needs a bar UI and a "boss exposes a segment" state; less movement, more precision.
- Cost: new UI and a new input style; mouse-only phases feel different from the rest of the game.
  Size **M**.
- Gain: ties the carried squad into bosses directly.

![Timing phase mockup](img/boss-timing-phase.png)

Owner picks: Option 1, Option 2, or Option 1 for bosses 1-2 and Option 2 for the finale.

## 5. Story delivery

- **Option A: Between-level cards (recommended).** A short briefing before and a debrief after each
  level, 2-3 lines each, on the existing panel frame (`ui/panel-frames.png`) with the level name.
  The level-end screen also lists the squad and the lost soldiers. Cost: **S**.
- **Option B: In-level radio lines.** Small non-pausing text boxes at the top of the screen, from the
  radio operator or a freed soldier, 1-2 per level. Cost: **S-M** (trigger points per level).
- **Tone:** tense and dry, human voices against a cold machine. Soldiers speak a single line when
  freed. No story walls; each level has at most about 3 short lines of story.
- **Recommendation:** A for everything, plus B for just the two boss levels and the choices.

Owner picks: A, B, or both.

## 6. Scope estimate and build order

| Piece | Size |
|---|---|
| Campaign state: level list, level-end screen, carried roster (squad Option A) | M |
| Squad Option B on top (retries, morale, partial heal) | +S |
| 4 new small maps (levels 3, 4, 7, 8) | M |
| Story cards (story Option A) | S |
| Reprogram and destroy mechanic (branching Option A) | M |
| Named-soldier forks (branching Option B) | M-L |
| Boss 1 with a fight mechanic (either option) | M |
| Bosses 2 and 3 | M each |
| Endings: three cards plus the finale variants | S-M |

Totals: the recommended path (squad A, branching A, bosses Option 1, story A) is **L**
(roughly 6-8 weeks of part-time work). The cheapest complete version (squad A, no branching,
one boss, cards) is **M**.

### Suggested first playable slice
1. **Slice 1 (M):** levels 1 and 2 on the existing map, a level-end screen, the carried roster
   (squad Option A), and story cards. This tests the biggest change, the campaign loop, with no
   new maps.
2. **Slice 2 (M):** the Long Warden on level 5 with the chosen fight mechanic, so the owner can
   play the boss feel before more levels are built.
3. **Slice 3 (M):** the reprogram and destroy mechanic on levels 3-4 with the counters.
4. **Slice 4 (L):** the remaining levels, bosses 2-3, and the endings.

## Open questions for the owner
- Squad rules: A, B, or A with retries?
- Branching: reprogram vs destroy, who you free, or both?
- Boss mechanic: pattern phase, timing phase, or a mix?
- Is ending 2 ("you take ARGUS's channel") acceptable tone-wise, or should the player always stay
  clearly the hero?
- Are 8 levels the right length, or cut to 6 (drop levels 4 and 6)?

The mockups are generated by `scripts/make_campaign_mockups.py` from the game's own sprites.
