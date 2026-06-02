# MQTT Command + Response Reference

Total commands: 56

## Message envelope (common)
All commands are JSON objects with: `command`, `command_id`, `payload`.

## autostart_user_app

**Display name**: Auto Start User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/autostart_user_app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `autostart_user_app_response`

## del_CACertificate

**Display name**: delete CA Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/del_CACertificate" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `del_CACertificate_response`

## del_certs

**Display name**: Delete Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/del_certs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `del_certs_response`

## del_radio_pkt_logs

**Display name**: Purge Radio Packet Logs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/del_radio_pkt_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `del_radio_pkt_logs_response`

## del_syslogs

**Display name**: Purge Syslogs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/del_syslogs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `del_syslogs_response`

## get_CACertificates

**Display name**: List Installed CA Certificates
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_CACertificates" />

**Request schema**
- payload: inline/unknown

**Response schema**
- Not found (`get_CACertificates_response` missing)

## get_SupportedRegionList

**Display name**: Get Supported region List
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_SupportedRegionList" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_SupportedRegionList_response`

## get_SupportedStandardlist

**Display name**: Get the Supported Regions standard list
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_SupportedStandardlist" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_SupportedStandardlist_response`

## get_appled

**Display name**: Check LED Status
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_appled" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_appled_response`

## get_cableLossCompensation

**Display name**: Get Cable Loss Compensation
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_cableLossCompensation" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_cableLossCompensation_response`

## get_certs

**Display name**: List Installed Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_certs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_certs_response`

## get_config

**Display name**: Get Reader Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_config" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_config_response`

## get_gpi_status

**Display name**: Get GPI Status
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_gpi_status" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_gpi_status_response`

## get_gpostatus

**Display name**: Get GPO Status
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_gpostatus" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_gpostatus_response`

## get_hostname

**Display name**: Get Reader Host Name
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_hostname" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_hostname_response`

## get_logs

**Display name**: Get Log Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_logs_response`

## get_logs_syslog

**Display name**: Pull Syslogs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_logs_syslog" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_logs_syslog_response`

## get_mode

**Display name**: Get Operating Mode
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_mode" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_mode_response`

## get_nameAndDescription

**Display name**: Get name and description of the reader
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_nameAndDescription" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_nameAndDescription_response`

## get_network

**Display name**: Get Reader Network Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_network" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_network_response`

## get_ntpServer

**Display name**: Get Reader NTP Server
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_ntpServer" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_ntpServer_response`

## get_radio_pkt_logs

**Display name**: Pull Radio Packet Logs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_radio_pkt_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_radio_pkt_logs_response`

## get_rc_log

**Display name**: Pull RC Logs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_rc_log" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_rc_log_response`

## get_readerCapabilites

**Display name**: Get Reader Capabilities
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_readerCapabilites" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_readerCapabilites_response`

## get_region

**Display name**: Get Reader Region Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_region" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_region_response`

## get_rg_error_logs

**Display name**: Pull RG Error Logs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_rg_error_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_rg_error_logs_response`

## get_rg_warn_logs

**Display name**: Pull RG Warning Logs
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_rg_warn_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_rg_warn_logs_response`

## get_status

**Display name**: Get Reader Status
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_status" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_status_response`

## get_timeZone

**Display name**: Get Reader Time Zone
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_timeZone" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_timeZone_response`

## get_user_apps

**Display name**: List Installed Apps
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_user_apps" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_user_apps_response`

## get_version

**Display name**: Get Reader Version Information
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/get_version" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `get_version_response`

## install_user_app

**Display name**: Install User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/install_user_app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `install_user_app_response`

## reboot

**Display name**: Reboot the Reader
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/reboot" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `reboot_response`

## refresh-cert

**Display name**: Refresh Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/refresh-cert" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `refresh-cert_response`

## revertback

**Display name**: Revert Back Firmware Update
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/revertback" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `revertback_response`

## set_appled

**Display name**: Control LED
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_appled" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_appled_response`

## set_cableLossCompensation

**Display name**: Set Cable Loss Compensation
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_cableLossCompensation" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_cableLossCompensation_response`

## set_config

**Display name**: Set Reader Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_config" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_config_response`

## set_gpo

**Display name**: Control GPO
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_gpo" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_gpo_response`

## set_hostname

**Display name**: Set Reader Host Name
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_hostname" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_hostname_response`

## set_importCloudConfig

**Display name**: Import Cloud Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_importCloudConfig" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_importCloudConfig_response`

## set_installCACertificate

**Display name**: Install CA Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_installCACertificate" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_installCACertificate_response`

## set_logs

**Display name**: Change Log Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_logs" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_logs_response`

## set_mode

**Display name**: Set Operating Mode
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_mode" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_mode_response`

## set_nameAndDescription

**Display name**: Set name and description of the reader
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_nameAndDescription" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_nameAndDescription_response`

## set_network

**Display name**: Set Network Configuration
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_network" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_network_response`

## set_ntpServer

**Display name**: Set Reader NTP Server
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_ntpServer" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_ntpServer_response`

## set_os

**Display name**: Update Firmware
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_os" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_os_response`

## set_req_usr_app

**Display name**: Send Commands to User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_req_usr_app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_req_usr_app_response`

## set_timeZone

**Display name**: Set Reader Time Zone
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_timeZone" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_timeZone_response`

## set_update_cert

**Display name**: Install Certificate
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/set_update_cert" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `set_update_cert_response`

## start

**Display name**: Start Tag Reads
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/start" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `start_response`

## start_user_app

**Display name**: Start User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/start_user_app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `start_user_app_response`

## stop

**Display name**: Stop Tag Reads
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/stop" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `stop_response`

## stop_user_app

**Display name**: Stop User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/stop_user_app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `stop_user_app_response`

## uninstall-user-app

**Display name**: Uninstall User App
**Doc**: <SchemaDefinition schemaRef="#/components/schemas/uninstall-user-app" />

**Request schema**
- payload: inline/unknown

**Response schema**
- schema: `uninstall-user-app_response`

