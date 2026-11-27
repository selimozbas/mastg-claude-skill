# MASWE-0053: Emulated or Virtual Device Detection Not Implemented

- **requirement:** The app detects when it is running in an emulated or virtual device environment.
- **platform:** android, ios
- **profiles:** R, EUDIW

## Overview

This weakness occurs when an app does not implement effective techniques to detect that it is running in an emulator or virtual device.

Emulators give attackers a fully controlled, snapshottable environment for analyzing the app, automating interactions, and running it at scale in bot farms. Detection typically relies on identifying the features and limitations of commonly used emulation solutions, such as characteristic device identifiers, emulator-specific file-paths, hardware properties, sensors, and timing behavior.

## Modes of Introduction

- **No Emulator Checks**: Shipping without any verification of device properties, hardware features, or sensor behavior that distinguish emulators from real devices.
- **Single-Source Detection Signals**: Relying on a single source of emulation or virtualization indicators (e.g. system properties) that emulators can trivially fake.
- **No Response Strategy**: Detecting an emulated environment but not adapting the app's behavior in response.

## Impact

- **Bypass of Protection Mechanisms**: Attackers can iterate on bypasses of the app's defenses with snapshots and full inspection, resulting in faster and cheaper circumvention of its protections.
- **Compromise of System Integrity and Business Operations**: Attackers can run automated fleets of emulated instances, resulting in bot-driven fraud, fake accounts, and abuse of the app owner's services.

## Mitigations

- **Detect Emulator Characteristics**: Check device identifiers, hardware capabilities, sensor availability, file paths and behavioral traits that differ between emulators and physical devices, combining multiple signals.
- **Respond to Detection**: Restrict sensitive functionality, require additional verification, or terminate when an emulated environment is detected, according to the app's risk profile.
- **Combine with Attestation**: Use server-verified device attestation (see [MASWE-0054: Device Attestation Not Implemented](MASWE-0054.md)) so emulated environments are also flagged independently of local checks.
- **Assess Effectiveness**: Test the detection against popular emulators and hardening/evasion tools and refine it over time.
