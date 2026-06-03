Here's `get_readerCapabilites` explained clearly, using your actual schema. (Note the spelling — Zebra named it `Capabilites`, missing an "i".)

---

## What it is

`get_readerCapabilites` returns the reader's **spec sheet** — a complete list of what this hardware/firmware **can do**. One field, `capabilities`, holds ~28 sub-fields describing limits and supported features.

Send:
```json
{ "command": "get_readerCapabilites", "command_id": "abc123" }
```

---

## The analogy

Think of buying a car and reading its **spec sheet** before using it: how many seats, does it have a tow hitch, what fuel, max load. You don't *change* these — they're built into the model. You **read them so you don't ask the car to do something it physically can't** (like tow 5 tons with a hatchback).

`get_readerCapabilites` is that spec sheet for the reader.

---

## Why it's useful (the real purpose)

Different models (FX7500 / FX9600 / ATR7000) have **different hardware**. Software that assumes "every reader has 4 antennas and Wi-Fi" will break on a model that doesn't. This command lets you **adapt to each reader** instead of guessing.

Three big uses:

1. **Don't configure the impossible** — check the limit *before* you set it.
2. **Build adaptive UI/software** — show only options this reader supports.
3. **Plan installations** — know counts (antennas, GPIO) before wiring.

---

## The fields, grouped by what they tell you

### Physical I/O — "what can I wire to it?"

| Field | Example | Tells you |
|-------|---------|-----------|
| `antennas` | `[{port:1, type:INTERNAL}]` | How many antenna ports (1–8) and their type |
| `numGPIs` / `numGPOs` | `0` | How many input/output pins exist |
| `triggers` | `GPI`, `HANDHELD` | What can trigger a read |
| `appLedColors` / `maxAppLEDs` | `RED`… | LED colors and count |
| `supportedDisplayType` | `NONE` / `LCD` | Has a screen? |
| `externalSerialPort`, `keypadSupport`, `beepersSupported` | — | Other peripherals |

### Power & network — "how can I connect/power it?"

| Field | Example | Tells you |
|-------|---------|-----------|
| `supportedPowerSource` | `DC`, `POE`, `POE+`, `BATTERY` | Valid ways to power it |
| `networkInterfaces` | `ETHERNET` / `WIFI` / `BLUETOOTH`, `STATIC`/`DHCP`, `IPv4`/`IPv6`, `802.1x` | What network options exist |
| `restAPISupported` / `llrpSupported` | `true` | Which control protocols work |

### Data & connectivity — "where can it send tag data?"

| Field | Example | Tells you |
|-------|---------|-----------|
| `endpointTypesSupported` | `MQTT`, `HTTP`, `WEBSOCKET`, `AWS_IOT_CORE`, `AZURE_IOT_HUB`… | Which destinations it can stream to, with SSL/auth/batching/retention support per type |
| `messageFormatsSupported` | `JSON` | Output format |
| `supportedTagDataFormat` | `GS1`, `HEX` | Tag data encoding |
| `asyncManagementEventsSupported` | `true` | Can it push events? |

### RFID features — "what advanced reading can it do?"

| Field | Example | Tells you |
|-------|---------|-----------|
| `directionalitySupported` | `true` | Can detect entry/exit direction |
| `tagLocationingSupported` | `true` | Can locate tags (RTLS — ATR7000) |
| `rssiFilterSupported` | `true` | Can filter by signal strength |
| `maxNumPreFilters` | `0` | How many pre-select filters allowed |
| `maxNumOperationsInAccessSequence` | `0` | How many tag access ops per sequence |

### Apps & API — "what software can it run?"

| Field | Example | Tells you |
|-------|---------|-----------|
| `daAppsSupported` / `daAppPackageFormat` / `daLanguageBindings` | `true`, `DEBIAN`, `PYTHON`/`NODEJS` | Whether (and how) you can deploy user apps |
| `maxDataEndpoints` | `0` | How many data destinations allowed |
| `apiSupported.versions` | `v1` + docs link | API version it speaks |
| `clockSupport` | `true` | Has a real-time clock |

---

## Scenario: configuring a fleet of mixed readers

> You manage software controlling **both** FX7500s (fewer antennas, no RTLS) and ATR7000s (up to 8/locationing). A user opens the "configure antennas" screen.
>
> Your app calls `get_readerCapabilites` first:
>
> - **ATR7000 returns:** `antennas` with 8 ports, `tagLocationingSupported: true`
>   → your UI shows **8 antenna toggles** and enables the **Locationing** feature.
> - **FX7500 returns:** fewer ports, `tagLocationingSupported: false`
>   → your UI shows only the available ports and **hides Locationing**.
>
> Without this call, you'd show "antenna 8" on a reader that has fewer — and `set_mode` would fail. Capabilities lets **one app correctly manage different models**.

---

## How it pairs with other commands

```mermaid
flowchart LR
    C["get_readerCapabilites<br/>what's possible"] --> M["set_mode<br/>use antennas within limit"]
    C --> G["set_gpo<br/>only if numGPOs > 0"]
    C --> E["set endpoint<br/>only types in endpointTypesSupported"]
    C --> A["install_user_app<br/>only if daAppsSupported"]
```

You read capabilities **once**, then every `set_*` you send stays inside what the reader allows.

---

## Important: read-only, and it never changes

| | |
|---|---|
| Can you change these values? | **No** — they're fixed hardware/firmware facts |
| Does it have side effects? | No — pure read |
| How often does it change? | Almost never (only a firmware update could add/remove a capability) |

Contrast with the family:
- `get_version` = **what it is** (model, firmware) — changes on update
- `get_status` = **how it's doing right now** — changes every second
- `get_readerCapabilites` = **what it can do** — essentially constant

---

**One line:** `get_readerCapabilites` is the reader's **spec sheet** — a read-only list of every feature and limit (antennas, GPIO, power, network, endpoints, RFID features, app support) so your software knows what's possible and never tries to configure something the hardware can't do.

That completes the **A. Access & Identity** family. Want me to move on to **B. RFID Operation** (`get_mode` / `set_mode` / `start` / `stop`) next?


For `get_readerCapabilites` — the answer is essentially **none**. There is **no command** that can change these values.

## Why capabilities can't be changed

`get_readerCapabilites` reports **physical hardware facts** baked into the reader model. They're like a car's spec sheet — you can't issue a command to give a 2-antenna reader a 3rd antenna, or add a serial port that isn't physically there.

```text
get_readerCapabilites → tells you what the hardware HAS
No set_* command can add hardware that doesn't exist
```

| Capability | Why no command can change it |
|------------|------------------------------|
| `antennas` (count/type) | Physical ports built into the device |
| `numGPIs` / `numGPOs` | Physical pins on the hardware |
| `supportedPowerSource` (DC/PoE) | Determined by the hardware design |
| `externalSerialPort`, `keypadSupport`, `beepersSupported` | The accessory either exists in hardware or doesn't |
| `rssiFilterSupported`, `directionalitySupported`, `tagLocationingSupported` | Built-in feature support |
| `daAppsSupported`, `daLanguageBindings` | Platform capability of the model |
| `restAPISupported`, `llrpSupported` | Protocol support compiled into firmware |

## The one exception: firmware updates

The **only** thing that could ever change a capability is a **firmware upgrade** (`set_os`) — and only if Zebra adds or enables a feature in new firmware. Even then:
- It can't add **physical** hardware (antennas, pins, serial ports stay the same).
- It might flip a **software** capability (e.g. support a new endpoint type or API version).

```mermaid
flowchart LR
    C["get_readerCapabilites"] -->|read-only| V["values are fixed"]
    F["set_os (firmware update)"] -.->|rare, software features only| V
```

## The key distinction

This is the difference between **capability** and **configuration**:

| | `get_readerCapabilites` | The `set_*` commands |
|---|------------------------|----------------------|
| Reports | What the reader **CAN** do (the limit) | What the reader is **currently set** to do |
| Changeable? | **No** (hardware fact) | Yes |
| Example | "Supports up to 8 antennas" | `set_mode` → "use antennas 1 and 2" |
| Example | "`numGPOs: 4`" | `set_gpo` → "turn GPO pin 2 on" |
| Example | "`daAppsSupported: true`" | `install_user_app` → actually install an app |

**You don't change capabilities — you work *within* them.** Capabilities define the box; `set_*` commands move things around *inside* the box.

## Example

```text
get_readerCapabilites → numGPOs: 4   (this reader HAS 4 output pins — fixed)

You cannot make it 5 with any command.

But you CAN use them:
set_gpo → turn pins 1 and 3 ON   (configuration, within the limit of 4)
```

**One line:** `get_readerCapabilites` is **read-only and unchangeable** (except possibly a software feature via a firmware update). It defines the *limits*; you don't edit those limits — you use `set_*` commands to operate *within* them.