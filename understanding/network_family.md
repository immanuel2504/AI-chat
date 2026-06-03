# E. NETWORK & CONNECTIVITY

## The core concept

A reader is useless if it can't **talk to your systems**. Tag reads have to travel somewhere (server, cloud, MQTT broker). This family configures and inspects **how the reader connects to the network** — its IP address, Wi-Fi, cellular, identity, and physical location.

**Analogy:** Setting up a new computer in an office. You give it an IP (or let DHCP assign one), name it so people can find it, optionally connect Wi-Fi or a cellular dongle, and note which desk it sits at. Same steps here.

## The 10 commands, grouped

### Core IP networking — `get_network` / `set_network`

Reads/writes the full network config per interface (`eth0` ethernet, `mlan0` Wi-Fi):

| Field | Example | Meaning |
|-------|---------|---------|
| `dhcp` | `true` | Auto-get IP (true) vs static (false) |
| `ipAddress` | `192.168.1.10` | The reader's IP |
| `subnetMask` | `255.255.255.0` | Local network range |
| `gatewayAddress` | `192.168.1.1` | Router to reach other networks |
| `dnsAddress` | `8.8.8.8` | Resolves names to IPs |
| `domainName` | `example.com` | Domain suffix |
| `macAddress`, `Status`, `isEnabled`, `security` | — | Per-interface details |

**Why useful:** This is how the reader gets on your network at all. Static IP vs DHCP is the single most important deployment decision (fixed readers usually want a **static IP** so your software always finds them).

### Identity on the network — `get_hostName` / `set_hostName`

The reader's network name (e.g. `FX9600F0F4B5`).

**Why useful:** A name is easier than an IP, and works even if DHCP changes the IP. Like naming a PC "DockDoor3-Reader" so it's findable on the LAN.

### Discovery / inspection (read-only)

| Command | Returns | Why useful |
|---------|---------|-----------|
| `get_networkInterfaces` | List of interfaces (eth, wifi, bluetooth) | See what connection types exist/are up |
| `get_availableWifiNetworks` | Wi-Fi networks the reader can see | Scan before joining a Wi-Fi |

### Cellular (eSIM) — `get_eSimConfig` / `set_eSimConfig`

Cellular/mobile data via an embedded SIM. Read returns `eid`, `imei`, and `profiles` (each with `iccid`, `provider`, `enabled`). Write takes:
```json
{ "operation": "enable", "profileNickName": "gnd1" }
```

**Why useful:** For readers with **no wired/Wi-Fi network** (remote sites, vehicles, outdoor), cellular is the connection. You enable/select a carrier profile here.

### Physical / RFID-related info (read-only)

| Command | Returns | Why useful |
|---------|---------|-----------|
| `get_readPoints` | Antenna ports, e.g. `["1","2","3","4"]` | Which antenna ports exist to target in `set_mode` |
| `get_gpsCoordinates` | `latitude`, `longitude`, `satellitesUsed`, `lastReportedTime` | Physical location (asset tracking, maps, geofencing) |

## Read vs change in this family

| Command | Changeable? | Setter |
|---------|:---:|--------|
| `get_network` | yes | `set_network` |
| `get_hostName` | yes | `set_hostName` |
| `get_eSimConfig` | yes | `set_eSimConfig` |
| `get_networkInterfaces` | no — read-only | — |
| `get_availableWifiNetworks` | no — read-only (live scan) | — |
| `get_readPoints` | no — read-only (hardware) | — |
| `get_gpsCoordinates` | no — read-only (GPS) | — |

## Scenario — deploying a reader on the warehouse network

1. `get_networkInterfaces` -> confirm `eth0` is up (wired Ethernet).
2. `set_network` -> give it a static IP so your server always finds it:
   ```json
   { "eth0": { "IPV4": { "dhcp": false, "ipAddress": "192.168.1.50",
     "subnetMask": "255.255.255.0", "gatewayAddress": "192.168.1.1",
     "dnsAddress": "8.8.8.8" } } }
   ```
3. `set_hostName` -> name it `DockDoor3-Reader`.
4. `get_network` -> confirm IP applied.
5. (Remote site instead? Use `set_eSimConfig` to enable cellular.)
6. `get_gpsCoordinates` -> record where it physically is.

Now the reader is reachable and your software can connect to it reliably.

## Important caution

`set_network` can **cut your own connection**. If you change the IP while talking to the reader **over** the network, you may lose contact and have to reconnect at the **new** address. Treat it like changing the IP of a remote server — plan for the reconnect.

## Why this family matters (one line each)

| Command | Why you care |
|---------|--------------|
| `get/set_network` | Get the reader **on the network** (IP/DNS/gateway) |
| `get/set_hostName` | Give it a **findable name** |
| `get_networkInterfaces` | See **what connections** exist |
| `get_availableWifiNetworks` | **Scan Wi-Fi** before joining |
| `get/set_eSimConfig` | **Cellular** connectivity for remote sites |
| `get_readPoints` | Know **antenna ports** for read config |
| `get_gpsCoordinates` | Know the reader's **physical location** |

**Family summary:** Network & Connectivity is how the reader **joins your network, gets a stable identity, and reports where it is** — the plumbing that lets tag data actually reach your systems.
