# F. PHYSICAL I/O (lights & pins)

## The core concept

This family is about the reader's **physical signals** — lights people can see and electrical pins that wire to other equipment. It's how the reader **communicates with the outside world physically** (not over the network): blink a light, sound a relay, sense a sensor.

**Analogy:** The reader is a machine on a factory line. The **LEDs** are its status lights (like a printer's green/red light). The **GPIO pins** are its electrical wires to other machines — an input wire that senses "a box arrived," and an output wire that triggers "open the gate / sound the buzzer."

Two sub-groups:
- **LEDs** (humans see): `app-led`, `stack-led`
- **GPIO** (machines wire to): `GPI` = input (reader senses), `GPO` = output (reader sends)

## Part 1 — LEDs (visual indicators)

### `get_appled` / `set_appled` — the application LED

A single status LED your software controls.

Read returns `status` (e.g. `DEFAULT`). Set body:
```json
{ "color": "amber", "flash": true, "seconds": 60 }
```

| Field | Meaning |
|-------|---------|
| `color` | LED color (e.g. amber) |
| `flash` | Blink (true) or solid (false) |
| `seconds` | How long to show it |

**Why useful:** Give a human an at-a-glance status — flash amber while processing, solid green when a tag is accepted.

### `get_stackled` / `set_stackled` — the stack (tower) light

The bigger **stack light** (red/amber/green tower lamp common on machinery).

Read returns `status`, `color`, `brightness`, `flash`, `seconds`, `seconds_remaining`. Set body:
```json
{ "color": "red", "brightness": "high", "flash": true, "seconds": 30 }
```

| Field | Options |
|-------|---------|
| `color` | red, amber, green, blue, off |
| `brightness` | low, med, high (default low) |
| `flash` | true/false |
| `seconds` | duration (0 = indefinite) |

**Why useful:** Visible from across a warehouse — solid green = system OK, flashing red = error/alert. Operators react without looking at a screen.

## Part 2 — GPIO (electrical pins)

GPIO = **General Purpose Input/Output** — physical pins you wire to other equipment. Each pin is simply **HIGH** (on/voltage) or **LOW** (off/no voltage).

### `get_gpi_status` — read INPUTS (read-only)

**GPI = General Purpose Input.** The reader **senses** signals coming *in* from external devices (motion sensor, light barrier, button).

Returns each input pin's state:
```json
{ "1": "HIGH", "2": "LOW", "3": "HIGH", "4": "LOW" }
```

**Why useful:** External hardware tells the reader something. Classic use: a motion sensor at a dock door goes `HIGH` when a pallet approaches -> triggers the reader to `start` reading. **Input only — there is no `set_gpi`** (you can't "set" what a sensor reports).

### `get_gpostatus` / `set_gpo` — control OUTPUTS

**GPO = General Purpose Output.** The reader **sends** a signal *out* to drive external equipment (light, buzzer, gate relay).

Read returns each output pin's state (`HIGH`/`LOW`). Set body:
```json
{ "port": 3, "state": true }
```

| Field | Meaning |
|-------|---------|
| `port` | Which output pin (1-4) |
| `state` | true = HIGH (on), false = LOW (off) |

**Why useful:** The reader acts on the physical world. Classic use: when a valid tag is read -> set GPO port 2 `HIGH` -> opens a gate or sounds a beep.

**Pin counts per model:** FX7500 = 3 GPO, FX9600 = 4 GPO, ATR7000 = 3 GPO, FXR90 = 4 GPO. Check `get_readerCapabilites` (`numGPIs`/`numGPOs`) for the exact count.

## Input vs Output (the key distinction)

| | GPI (Input) | GPO (Output) |
|---|------------|--------------|
| Direction | Signal comes **IN** to reader | Signal goes **OUT** from reader |
| Reader's role | **Senses** / listens | **Drives** / controls |
| Example | Motion sensor, button | Light, buzzer, gate relay |
| Commands | `get_gpi_status` (read only) | `get_gpostatus` (read), `set_gpo` (write) |
| Can you set it? | No — external input | Yes — `set_gpo` |

## Scenario — automated dock door

1. A pallet approaches. A motion sensor wired to GPI pin 1 goes `HIGH`.
2. Software polls `get_gpi_status` -> sees `{"1": "HIGH"}` -> triggers the reader to `start`.
3. The reader reads the pallet's tags. `set_stackled` -> solid green (success).
4. On a valid read, `set_gpo` `{port:2, state:true}` -> opens the gate.
5. If an unexpected/invalid tag -> `set_stackled` flashing red + `set_appled` amber alert.
6. After the pallet passes, `set_gpo` `{port:2, state:false}` -> gate closes.

The reader senses the world (GPI), reacts (read tags), and acts on the world (GPO + LEDs) — a complete physical automation loop, no human needed.

## Read vs change in this family

| Command | Changeable? | Setter |
|---------|:---:|--------|
| `get_appled` | yes | `set_appled` |
| `get_stackled` | yes | `set_stackled` |
| `get_gpostatus` | yes | `set_gpo` |
| `get_gpi_status` | no — read-only (external input) | — |

## Why this family matters (one line each)

| Command | Why you care |
|---------|--------------|
| `get/set_appled` | Software **status light** for humans |
| `get/set_stackled` | Big **tower light** visible across a room |
| `get_gpi_status` | **Sense** external triggers (sensors/buttons) |
| `get_gpostatus` / `set_gpo` | **Drive** external devices (gates, buzzers, lights) |

**Family summary:** Physical I/O lets the reader **show status with lights** and **interact with external hardware through pins** — sensing triggers (GPI) and controlling equipment (GPO) — turning the reader into part of a real physical automation system, independent of the network.
