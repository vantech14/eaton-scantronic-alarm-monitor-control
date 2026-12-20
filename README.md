# Eaton Scantronic Alarm Monitor and Control

<!-- ha-marketplace:exclude-start -->
[![Open Eaton Scantronic in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=vantech14&repository=eaton-scantronic-alarm-monitor-control&category=integration)
[![Download the latest Eaton Scantronic ZIP](https://img.shields.io/badge/Download_latest_ZIP-087F5B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/releases/latest/download/scantronic_alarm.zip)

Open the integration in Home Assistant Marketplace and add the custom repository if prompted. See [installation and upgrades](#installation) for HACS and manual setup.
<!-- ha-marketplace:exclude-end -->

[![Latest GitHub release](https://img.shields.io/github/v/release/vantech14/eaton-scantronic-alarm-monitor-control?label=Release)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/releases/latest)
[![ZIP downloads for the latest release](https://img.shields.io/github/downloads/vantech14/eaton-scantronic-alarm-monitor-control/latest/scantronic_alarm.zip.svg?displayAssetName=false&label=Latest%20ZIP%20downloads&color=0078A8)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/releases/latest)
[![ZIP downloads across all releases](https://img.shields.io/github/downloads/vantech14/eaton-scantronic-alarm-monitor-control/scantronic_alarm.zip.svg?displayAssetName=false&label=Total%20ZIP%20downloads&color=0078A8)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/releases)

These are GitHub download counts for `scantronic_alarm.zip`. Marketplace installs and updates use this file from v0.5.4 onward. Counts can lag and include repeat downloads. Opening Marketplace and using **Code → Download ZIP** do not count.

[![HACS and Hassfest on main](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/validate.yaml/badge.svg?branch=main)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/validate.yaml?query=branch%3Amain)
[![Alarm regression tests on main](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/tests.yaml/badge.svg?branch=main)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/tests.yaml?query=branch%3Amain)
[![Marketplace installation on main](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/marketplace.yaml/badge.svg?branch=main)](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/actions/workflows/marketplace.yaml?query=branch%3Amain)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="custom_components/scantronic_alarm/brand/dark_logo@2x.png">
  <img alt="Alarm Monitor &amp; Control — For Eaton Scantronic" src="custom_components/scantronic_alarm/brand/logo@2x.png" width="600">
</picture>

Monitor and control an Eaton Scantronic i-on alarm panel from Home Assistant over your local network. The integration uses the panel’s HTTPS BMS API and has been used with the i-on40H+ on firmware 7.07.01.

## What the integration provides

| Function | What you get in Home Assistant |
| --- | --- |
| Alarm controls | Full Set, Part B, Part C, Part D and Unset using your normal alarm user PIN. The displayed state follows confirmation from the panel. |
| Partition status | A dedicated read every three seconds picks up physical keypad changes even when the panel sends no partition event. A full system check runs on its own 60-second interval. |
| Live zones and outputs | Motion and door activity arrive over the event stream. Zones support Fire, Motion, Door, Window, Opening, Perimeter, Technical and Panic display types, with optional tamper sensors. Panel outputs expose their reported state. |
| Setting and entry | Setting, entry delay, full-set readiness and blocking reasons. When the panel supplies an exit time, Home Assistant counts down locally and waits for panel confirmation before showing armed. |
| Alarm and fault details | Last observed alarm, reported alarm type and triggering zone when supplied, alarm and fault counts, and individual equipment faults such as mains failure when reported. |
| Connection health | Connection state, heartbeat and last-sync diagnostics, automatic reconnection and TLS certificate fingerprint verification. |

## Installation

Minimum Home Assistant version: **2026.10.1**. Latest supported Home Assistant version: **2026.12.0**.

### Marketplace and HACS

On Home Assistant versions with Marketplace, use **Settings → Marketplace → Add from link**. Add this custom repository as an integration and install the latest stable release.

`https://github.com/vantech14/eaton-scantronic-alarm-monitor-control`

Restart Home Assistant. For a fresh install, open **Settings → Devices & services → Add integration** and search for **Eaton Scantronic Alarm Monitor and Control**. For an existing installation under `scantronic_alarm`, keep the current entry.

### HACS custom repository

Default HACS store inclusion is subject to maintainer review. The repository can
be installed as a custom repository before it is listed:

1. In HACS, open the menu and select **Custom repositories**.
2. Add `https://github.com/vantech14/eaton-scantronic-alarm-monitor-control` with category **Integration**.
3. Download **Eaton Scantronic Alarm Monitor and Control** and restart Home Assistant.
4. Open **Settings → Devices & services → Add integration** and search for
   **Eaton Scantronic Alarm Monitor and Control**.

### Updates, beta testing and rollback

For updates, download the new version in HACS and restart Home Assistant. To roll back, open this repository in HACS, choose **Redownload**, select the previous release and restart. Keep your existing Eaton integration entry. If switching from a manual installation, back up local edits before HACS replaces the files. Restore your previous part-set options or keypad labels if you roll back to a version with a fixed Custom Bypass mapping.

Published betas are GitHub pre-releases. In Marketplace, enable beta versions for this repository if you want to test one. Back up Home Assistant first and keep another way to operate the alarm available. To return to stable, disable beta versions, explicitly reinstall the stable release and restart.

For SSH testing, replace the complete integration folder as described below. Marketplace may still display the version it last installed. Pause automatic updates while testing because the next managed install will replace your manual files.

### Manual installation

1. Download [scantronic_alarm.zip](https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/releases/latest/download/scantronic_alarm.zip) from the latest stable release. From v0.5.4, the ZIP contains `manifest.json` at its root. For older releases or GitHub source archives, use the contents of `custom_components/scantronic_alarm/` inside the archive.
2. Back up any existing folder outside `custom_components`. Replace `/config/custom_components/scantronic_alarm/` with the extracted contents, including `brand/` and `translations/`. Check that the manifest is at `/config/custom_components/scantronic_alarm/manifest.json`.
3. Restart Home Assistant. Only add the integration under **Devices & services** for a fresh installation. No YAML is required.

When upgrading a previous manual installation within the same integration domain, replace the integration files and
restart. Keep the existing integration entry; credentials, trusted certificate
and entity identities remain in Home Assistant.

## Setup and certificates

Leave installer mode. Enter your panel address, HTTPS port (normally `4433`),
**BMS PIN** and **BMS password**. Setup discovers the panel's TLS certificate
without transmitting credentials. Compare the displayed fingerprint against the
certificate in your working local panel browser and confirm once.

The accepted fingerprint is stored internally and checked on subsequent TLS
connections before credentials are sent. There is no customer-specific IP or
certificate in this repository. Use **Reconfigure** to change the connection or
confirm a replacement certificate. Disable the integration temporarily while
making installer changes to the panel.

## Alarm controls

Each arm/disarm action requires your **normal alarm user PIN**. The BMS PIN/password
are for setup and monitoring. The integration does not save the normal user PIN;
BMS credentials are stored in HA's integration configuration.

| Home Assistant action | Panel command |
| --- | --- |
| Away | Full set (`fullset`) |
| Home | Part set B (`partset-b`), default mapping |
| Night | Part set C (`partset-c`), default mapping |
| Custom Bypass | Part set D (`partset-d`), default mapping |
| Disarm | Unset (`unset`) |

Use **Configure** to assign distinct Home, Night and Custom Bypass mappings to `partset-b`, `partset-c`, `partset-d`, or
`partset`. The panel determines zone membership in those modes; the integration
never reprograms it. Commands are not retried automatically or used to force/bypass
faults. State changes come from panel feedback, not an assumed command success.

Phone notifications require a separate HA automation watching the alarm entity's
`triggered` state. No notifications or control automations are created automatically.

## Entities and retained details

- Zones default to motion sensors. Change their display type through Configure;
  their unique identity stays the same. New zones are discovered during refreshes.
- Zone tamper and individual equipment-fault entities are disabled by default.
- **Ready for full set** is derived from live zone readings and blocking panel
  faults, with `blocking_reasons` attributes. It applies to full set only and is
  not a guarantee the panel will accept a command.
- **Panel faults**, **Fault count**, and **Active alarm count** expose reported
  information. Mains/battery faults use the panel's own descriptions; undocumented
  fault codes are not guessed. Type 5000 open-zone notices are not equipment faults.
- **Exit countdown** needs panel-reported `time-to-exit`. Countdown reaching zero
  does not mark the alarm armed; the alarm entity waits for panel feedback.
- **Last alarm** records when HA first observed the episode, reported type and
  explicit zone references. It persists locally after clearance/restart. It is
  not a reconstruction of the panel's historical log; events during downtime may
  be missed.
- **Triggering zone** displays `Not reported` during an alarm without an explicit
  zone reference. The integration never guesses a cause from PIR activity.
- Connection status remains visible when disconnected. Frequently changing
  **Last event**, **Last heartbeat**, and **Last status sync** timestamps are disabled
  by default for new entities. Existing enabled entities retain their user settings;
  disable these manually if you do not need their history.

Motion detects movement, not continuous occupancy. See `examples/README.md` for
an optional occupancy helper that holds activity for a configurable time and
becomes unavailable when its source is unavailable. Raw PIR states remain unchanged.

## Local operation and performance

The client maintains one SSE event stream, serializes JSON requests, and reconciles
status independently every 60 seconds. System metadata is cached after its first
read. Reconnection uses backoff from 2 to 60 seconds and a fresh snapshot. A silent
stream is detected by a 180-second read timeout; polling can detect failure sooner.
Known PIR transitions do not trigger extra panel queries. Countdown ticks are local.

Entities become unavailable when the event stream disconnects. Unknown readings
remain unknown, and unsupported `/faults/` or `/alarms/` routes (404/405) do not
prevent zone monitoring. Disabling/removing the integration cancels its background
stream, reconciliation and active countdown tasks.

## Verification and limitations

Local BMS discovery and disarmed PIR/restore events have been physically confirmed
on an **i-on40H+ running firmware 8.00.34**, with 10 zones including an upstairs
expander. Other panels/firmware require compatibility testing.

Marketplace installation tests use Home Assistant **2026.12.0**. The alarm test suite uses Home Assistant **2026.10.1** and Python **3.14** with native
HA setup/services and a loopback HTTPS simulator. Tests cover authentication and
certificate trust, PIR feedback, reconnect, discovery, commands, fault classification,
readiness, persistent last-alarm records, countdowns without added requests,
occupancy-helper availability and concurrency during persistence.

Physical arm/disarm, countdown and triggering-zone payload verification are still
pending. These features follow the recovered protocol and are simulator-tested;
this does not imply verification on every panel. No output control, zone bypass
or complete historical log is implemented.

## Privacy, development and provenance

Share this repository/source package, not your HA configuration/backups/storage:
those contain BMS credentials and may contain retained alarm zone names.
The repository has no real credentials, customer address/fingerprint, captured
user traffic, Control4 source, encryption keys or installer binaries. Tests use
only dummy credentials, localhost and temporary generated certificates.

Install `requirements-test.txt` in a separate Python 3.14 environment and run
`python -m pytest --tb=short` from the repository root. Tests do not contact a
physical panel. GitHub workflows run tests, Hassfest and HACS validation.

Independent Python implementation based on the local BMS protocol used by official
Scantronic Control4 drivers v100 (2019-10-04):

- https://drivers.control4.com/securitypanel_ip_scantronic_ion.c4z
- https://drivers.control4.com/comms_ip_scantronic_ion_sse.c4z

Reads: `/system/`, `/system/partitions/`, `/system/partitions-N/zones/`, `/outputs/`,
`/faults/`, `/alarms/`. Events: `/events/` (SSE). Commands: JSON PUT to
`/system/partitions-N/`, using the supplied user PIN with the BMS password.
No installer/web login, `ssid` session or keypad simulation is used.

Report issues at https://github.com/vantech14/eaton-scantronic-alarm-monitor-control/issues with your panel
model, firmware, HA version and sanitized logs. Never post credentials or raw HAR files.

## Acknowledgements

Special thanks to **[@a-mavrides](https://github.com/a-mavrides)**, the original developer of the [Eaton BMS integration](https://github.com/a-mavrides/eaton-bms-ha), whose work made this project possible.

Eaton Scantronic Alarm Monitor and Control is distributed under the [MIT licence](LICENSE).

## Support development

This is a free, open-source community project. If you find the Eaton Scantronic Alarm Monitor and Control integration useful and would like to support ongoing development, testing and documentation of this integration, you can [buy me a coffee](https://buymeacoffee.com/vantech14). Contributions are entirely optional; all integration features remain available to everyone.

[![Buy me a coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/vantech14)

## Trademark and affiliation notice

This is an independent, unofficial, community-developed integration for Home Assistant. It is not affiliated with, endorsed by, sponsored by or supported by Eaton.

Eaton and Scantronic are trademarks of their respective owners and are referenced solely to identify compatible products and systems.

The integration's branding and artwork are independently created and do not represent official Eaton or Scantronic branding.

## Important notice

> [!WARNING]
> **Security system integration – important information**
>
> Eaton Scantronic Alarm Monitor and Control is an independent, unofficial integration and is not affiliated with, endorsed by or supported by Eaton or Scantronic.
>
> This software is provided **AS IS**, without warranty. It must not be relied upon as the sole means of monitoring, controlling or receiving notifications from a security or life-safety system.
>
> Home Assistant, network connectivity, integration failures or software updates may result in delayed, incorrect or unavailable alarm status, notifications or control.
>
> Users are responsible for verifying correct operation, securing access to Home Assistant, ensuring that any associated automations operate safely, and maintaining the functionality of their alarm system.
>
> This integration is not a substitute for the manufacturer's approved alarm controls, keypads, signalling equipment or professional alarm monitoring services.
>
> Please review the [MIT licence](LICENSE) before installing or using this integration.
