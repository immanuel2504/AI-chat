# D. REGULATORY / REGION

## The core concept first: why "region" even exists

RFID readers transmit **radio waves**. Radio spectrum is **government-regulated** — every country decides which **frequencies** and **power levels** are legal. The US (FCC), Europe (ETSI), India, China, etc. all have **different rules**.

A reader sold worldwide must be told **"which country am I operating in?"** so it transmits only on **legal frequencies at legal power**. Using the wrong region is **illegal** (you'd interfere with other licensed equipment) and the reader simply won't let you operate until a valid region is set.

**Analogy:** Same car, different countries. In the UK you must drive on the left; in the US, the right. You "set the region" so you follow the local law. The car *can* do both — but you must declare where you are.

```
get_SupportedRegionList   → which countries CAN I be?
get_SupportedStandardlist → rules per standard
set_region                → declare my country
get_region                → confirm what's active
→ now legal to start reading
```

## The 4 commands

| Command | Type | Job |
|---------|------|-----|
| `get_SupportedRegionList` | Read | List the countries this reader *can* be set to |
| `get_SupportedStandardlist` | Read | List the regulatory standards + their channel rules |
| `set_region` | Write | Declare the operating country/region |
| `get_region` | Read | Confirm the currently active region + its frequencies |

This is a **discovery → set → confirm** chain.

## 1. `get_SupportedRegionList` — "where am I allowed to operate?"

Returns the list of countries/regions valid **for this reader model**.

Example response:
```json
{ "SupportedRegions": ["Australia","Brazil","Canada","China","India","Singapore","UAE","Vietnam"] }
```

**Why useful:** You can't set a region the reader doesn't support. This is the **valid menu** — you read it first so `set_region` won't be rejected.

## 2. `get_SupportedStandardlist` — "what are the rules for each standard?"

Returns each regulatory **standard** with its allowed channels and configurable options.

| Field | Meaning |
|-------|---------|
| `StandardName` | The standard/region (e.g. "Argentina") |
| `channelData` | The exact frequencies (in kHz) it's allowed to use |
| `isLBTConfigurable` | Whether **Listen-Before-Talk** can be toggled |
| `isHoppingConfigurable` | Whether **channel hopping/selection** can be changed |

**Why useful:** It tells you not just *which* region, but *what's adjustable* within that region's rules.

> **LBT (Listen Before Talk):** before transmitting, the reader "listens" to check a channel is free — required by some regions (common in Europe/Japan) to avoid interference.

## 3. `set_region` — "declare my country" (the write)

Sets the active region. **This is the command that makes the reader legal to operate.**

> Note: the full request schema for `set_region` isn't published by Zebra yet (`Missing in Command Schema`). Conceptually you send the chosen region (and any allowed options like LBT). Fields will firm up when Zebra publishes them.

**Why critical:** On many readers, you **cannot start reading** until a valid region is set. It's often a **one-time commissioning step** when the reader is installed in a country.

## 4. `get_region` — "what's active right now?" (confirm)

Returns the **currently applied** region and the exact RF profile that resulted.

| Field | Example | Meaning |
|-------|---------|---------|
| `region` | `US` | Active region |
| `regulatoryStandard` | `FCC` | The standard being followed |
| `lbtEnabled` | `false` | Is Listen-Before-Talk on |
| `channelData` | `[915250, 915750, ...]` | The actual legal frequencies in use (kHz) |
| `minTxPowerSupported` | `0` | Min transmit power |
| `maxTxPowerSupported` | `300` | Max transmit power (300 = 30.0 dBm) |

**Why useful:** Confirms the region took effect and shows the **frequencies and power limits** now in force — which directly affect read range and which `set_mode` power values are legal.

## Scenario — commissioning a reader in India

1. **Discover.** `get_SupportedRegionList` → confirm "India" is in the list.
2. **Rules (optional).** `get_SupportedStandardlist` → see India's `channelData` and whether LBT/hopping are configurable.
3. **Set.** `set_region` → declare **India**. The reader reconfigures to India's legal frequencies/power.
4. **Confirm.** `get_region` → shows `region: India`, channels, and power limits.

Now the reader is **legal and ready**. Only then move on to `set_mode` and `start`. Skip this and the reader either refuses to read or transmits illegally.

## Read vs. change in this family

| Command | Changes anything? | Changed by |
|---------|:---:|------------|
| `get_SupportedRegionList` | No — read-only (fixed by model) | — |
| `get_SupportedStandardlist` | No — read-only (regulatory facts) | — |
| `get_region` | No — read-only | reflects `set_region` |
| `set_region` | **Yes — this is the setter** | you, at commissioning |

Only `set_region` changes state; the three `get_*` commands report.

## Why this family matters (one line each)

| Command | Why you care |
|---------|--------------|
| `get_SupportedRegionList` | Know the **legal menu** before choosing |
| `get_SupportedStandardlist` | Know the **frequencies/options** each standard allows |
| `set_region` | **Make the reader legal** to operate (commissioning) |
| `get_region` | **Confirm** the active region, frequencies, and power limits |

**Family summary:** Region commands ensure the reader transmits **only on frequencies and power levels that are legal where it's installed** — a mandatory, usually one-time setup step that must be done **before** any tag reading, and the reader enforces it.
