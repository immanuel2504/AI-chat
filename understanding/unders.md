Here are all the commands organized into **functional families** — grouped by *what job they do*, with REST and MQTT side by side. This is the most natural way to learn them.

---

# A. ACCESS & IDENTITY
*Getting in and knowing the device.*

| MQTT | REST | Job |
|------|------|-----|
| `localrest_login` | `GET /cloud/localRestLogin` | Authenticate, get token |
| `get_version` | `GET /cloud/version` | Firmware / model / serial |
| `get_status` | `GET /cloud/status` | Health snapshot |
| `get_readerCapabilites` | `GET /cloud/readerCapabilities` | What the reader supports |
| `get_nameAndDescription` | *(MQTT only)* | Reader's friendly name |
| `set_nameAndDescription` | *(MQTT only)* | Set friendly name |

---

# B. RFID OPERATION (the core job: reading tags)
*Configure how it reads, then make it read.*

| MQTT | REST | Job |
|------|------|-----|
| `get_mode` | `GET /cloud/mode` | Read operating mode |
| `set_mode` | `PUT /cloud/mode` | Configure antennas, power, Gen2 |
| `get_preSelection` | `GET /cloud/preSelection` | Read tag filters |
| `set_preSelection` | `PUT /cloud/preSelection` | Set tag filters |
| `start` | `PUT /cloud/start` | **Begin reading** |
| `stop` | `PUT /cloud/stop` | **Stop reading** |
| `get_impinjGen2X` | `GET /cloud/impinjGen2X` | Impinj Gen2X settings |
| `set_impinjGen2X` | `PUT /cloud/impinjGen2X` | Configure Gen2X |
| `get_cableLossCompensation` | `GET /cloud/cableLossCompensation` | RF cable loss |
| `set_cableLossCompensation` | `PUT /cloud/cableLossCompensation` | Tune cable loss |

---

# C. TAG DATA (the output of reading) — MQTT only
*The actual tag reads streamed out. No REST equivalent.*

| MQTT (subscribe) | Job |
|------------------|-----|
| `tagDataEvents` | Standard tag reads |
| `mode_tag_data_events` | Reads for current mode |
| `directionality_tag_data_events` | Entry/exit direction |
| `zoneHistory` | Tag zone transitions |
| `locationHistory` | Tag location (RTLS) |

---

# D. REGULATORY / REGION
*Legal RF region — must be set correctly per country.*

| MQTT | REST | Job |
|------|------|-----|
| `get_region` | `GET /cloud/region` | Current region |
| `set_region` | `PUT /cloud/region` | Set region |
| `get_SupportedRegionList` | `GET /cloud/supportedRegionList` | Allowed regions |
| `get_SupportedStandardlist` | `GET /cloud/supportedStandardList` | Allowed RF standards |

---

# E. NETWORK & CONNECTIVITY
*How the reader talks to the world.*

| MQTT | REST | Job |
|------|------|-----|
| `get_network` | `GET /cloud/network` | IP/DNS config |
| `set_network` | `PUT /cloud/network` | Set network |
| `get_hostname` | `GET /cloud/hostName` | Hostname |
| `set_hostname` | `PUT /cloud/hostName` | Set hostname |
| `get_networkInterfaces` | `GET /cloud/networkInterfaces` | List interfaces |
| `get_availableWifiNetworks` | `GET /cloud/wifiNetworks` | Visible Wi-Fi |
| `get_eSimConfig` | `GET /cloud/eSimConfig` | Cellular/eSIM |
| `set_eSimConfig` | `PUT /cloud/eSimConfig` | Set eSIM |
| `get_readPoints` | `GET /cloud/readPoints` | Antenna read points |
| `get_gpsCoordinates` | `GET /cloud/readerLocation` | GPS location |

---

# F. PHYSICAL I/O (lights & pins)
*Indicators and electrical signals.*

| MQTT | REST | Job |
|------|------|-----|
| `get_appled` | `GET /cloud/app-led` | App LED state |
| `set_appled` | `PUT /cloud/app-led` | Set app LED |
| `get_stackled` | `GET /cloud/stack-led` | Stack light state |
| `set_stackled` | `PUT /cloud/stack-led` | Set stack light |
| `get_gpi_status` | `GET /cloud/gpi` | Read input pins |
| `get_gpostatus` | `GET /cloud/gpo` | Read output pins |
| `set_gpo` | `PUT /cloud/gpo` | Set output pins |

---

# G. TIME
*Clock and synchronization.*

| MQTT | REST | Job |
|------|------|-----|
| `get_timeZone` | `GET /cloud/timeZone` | Time zone |
| `set_timeZone` | `PUT /cloud/timeZone` | Set time zone |
| `get_ntpServer` | `GET /cloud/ntpServer` | NTP servers |
| `set_ntpServer` | `PUT /cloud/ntpServer` | Set NTP |

---

# H. USER APPLICATIONS (apps on the reader)
*Deploy and run custom software. All depend on `get_user_apps` for the `appname`.*

| MQTT | REST | Job |
|------|------|-----|
| `get_user_apps` | `GET /cloud/apps` | **List apps (gives appname)** |
| `install_user_app` | `PUT /cloud/apps/install` | Install |
| `start_user_app` | `PUT /cloud/apps/{appname}/start` | Start |
| `stop_user_app` | `PUT /cloud/apps/{appname}/stop` | Stop |
| `autostart_user_app` | `PUT /cloud/apps/{appname}/autostart` | Start on boot |
| `set_req_usr_app` | `PUT /cloud/apps/{appname}/pass-through` | Send request to app |
| `set_dataToRG` | `PUT /cloud/setdataToRG` | Forward data to gateway |
| `uninstall-user-app` | `PUT /cloud/apps/{appname}/uninstall` | Remove |

---

# I. SECURITY (certificates & passwords)
*Trust and credentials.*

| MQTT | REST | Job |
|------|------|-----|
| `get_certs` | `GET /cloud/certificates` | List device certs |
| `set_update_cert` | `PUT /cloud/certificates` | Install/update cert |
| `refresh-cert` | `PUT /cloud/certificates/{certname}` | Renew cert |
| `del_certs` | `DELETE /cloud/certificates/{certname}` | Delete cert |
| `get_CACertificates` | *(MQTT only)* | List CA certs |
| `set_installCACertificate` | *(MQTT only)* | Install CA cert |
| `del_CACertificate` | *(MQTT only)* | Delete CA cert |
| `set_password` | `PUT /cloud/updatePassword` | Change password |

---

# J. DIAGNOSTICS & LOGS
*Troubleshooting data.*

| MQTT | REST | Job |
|------|------|-----|
| `get_logs` | `GET /cloud/logs` | Reader logs |
| `set_logs` | `PUT /cloud/logs` | Configure logging |
| `get_logs_syslog` | `GET /cloud/logs/syslog` | Syslog |
| `del_syslogs` | `DELETE /cloud/logs/syslog` | Clear syslog |
| `get_radio_pkt_logs` | `GET /cloud/logs/radioPacketLog` | Radio packets |
| `del_radio_pkt_logs` | `DELETE /cloud/logs/radioPacketLog` | Clear radio logs |
| `get_rc_log` | `GET /cloud/logs/RcLog` | Reader control log |
| `get_rg_error_logs` | `GET /cloud/logs/RgErrorLog` | Gateway errors |
| `get_rg_warn_logs` | `GET /cloud/logs/RgWarningLog` | Gateway warnings |

---

# K. SYSTEM EVENTS (status pushed out) — MQTT only
*The reader telling you things without being asked.*

| MQTT (subscribe) | Job |
|------------------|-----|
| `heartbeat` | Periodic "I'm alive" |
| `firmwareUpdateProgress` | Update progress |
| `gpi` / `gpo` | Pin state changed |
| `error` / `warning` | Problems |
| `userapp_event` | From a user app |
| `async-events` | Generic event envelope |

---

# L. CONFIGURATION MANAGEMENT
*Bulk read/write of the whole config.*

| MQTT | REST | Job |
|------|------|-----|
| `get_config` | `GET /cloud/config` | Export full config |
| `set_config` | `PUT /cloud/config` | Apply full config |
| `set_importCloudConfig` | `PUT /cloud/cloudConfig` | Import from cloud |
| `set_passthru` | `PUT /cloud/pass-through` | Raw radio command |

---

# M. LIFECYCLE / MAINTENANCE (disruptive — last)
*Firmware and restarts. Test in a maintenance window.*

| MQTT | REST | Job |
|------|------|-----|
| `set_os` | `PUT /cloud/os` | Firmware update |
| `revertback` | `PUT /cloud/revertbackOS` | Roll back firmware |
| `reboot` | `PUT /cloud/reboot` | Restart reader |

---

## How the families relate (the big picture)

```mermaid
flowchart TD
    A["A. Access & Identity<br/>login, version, status"] --> D["D. Region<br/>set legal region"]
    D --> E["E. Network<br/>connectivity"]
    E --> B["B. RFID Operation<br/>mode, start, stop"]
    B --> C["C. Tag Data<br/>(MQTT events out)"]
    A --> F["F. Physical I/O<br/>LEDs, GPIO"]
    A --> H["H. User Apps"]
    A --> G["G. Time"]
    A --> I["I. Security"]
    A --> J["J. Logs"]
    B --> K["K. System Events<br/>(MQTT)"]
    A --> L["L. Config Mgmt"]
    L --> M["M. Maintenance<br/>reboot, firmware"]
```

**The flow of a real deployment:**
1. **A** Access → 2. **D** Region → 3. **E** Network → 4. **B** Configure & start reading → 5. **C/K** Receive tag data + events → (**F, G, H, I, J** as needed) → 6. **L/M** Config backup & maintenance.

---

## Quick reference: 13 families

| Group | Family | Count |
|-------|--------|------:|
| A | Access & Identity | 6 |
| B | RFID Operation | 10 |
| C | Tag Data (events) | 5 |
| D | Region | 4 |
| E | Network | 10 |
| F | Physical I/O | 7 |
| G | Time | 4 |
| H | User Apps | 8 |
| I | Security | 8 |
| J | Diagnostics & Logs | 9 |
| K | System Events | 8 |
| L | Config Management | 4 |
| M | Maintenance | 3 |

Want me to save this functional grouping as a markdown reference file in the repo (e.g. `docs/command_families.md` or `RestAPI/command_families.md`)?