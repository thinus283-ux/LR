# DARTA — Biological Signature Detection

**Project:** DARTA  
**Release line:** 0.1.x  
**Initial platform:** Android  
**Project owner:** Thinus Pieterse

DARTA is a mobile application project for combining compatible thermal-camera data and external radar sensor observations in one field-oriented interface.

The Android phone is the display, control, analysis and notification device. Compatible external hardware supplies thermal and radar measurements.

## Product goals

- Display thermal-camera imagery and temperature patterns from compatible sensors.
- Display radar-derived motion and occupancy observations by monitored zone.
- Combine available sensor observations while preserving each sensor's source and confidence.
- Provide perimeter-security, wildlife-observation and emergency search-and-rescue workflows.
- Report height and width only where the sensor geometry and calibration support a defensible estimate.
- Treat mass as an independently measured input; thermal intensity or ordinary occupancy radar does not determine body mass.
- Keep processing on-device where practical and make sensor permissions and recording controls visible.

## Sensor interpretation

Thermal cameras measure infrared radiation from surfaces in their field of view. They do not produce a direct thermal image of a person through a solid wall.

Radar may detect movement or occupancy behind some barriers, depending on the radar frequency, barrier material, geometry, range and environment. Such detections are represented as zone-level observations with uncertainty. They are not presented as a thermal image or as a reliable identity, height, width or mass measurement of an unseen person.

## Initial application areas

1. **Perimeter security** — alerts for activity in configured areas around a property.
2. **Wildlife observation** — thermal observation and radar-assisted movement awareness.
3. **Emergency search and rescue** — support for locating possible heat sources or movement in hazardous environments.

DARTA is designed for civilian safety and observation. It is not a concealed-person tracking or military targeting system.

## Android development

The development target is an Android application. A phone-only workflow can use GitHub for source control and GitHub Actions for cloud builds; Android Studio does not need to run on the phone.

Planned build configuration:
- Android SDK Platform 36
- JDK 17
- Gradle-based Android build
- APK artifact produced by a GitHub Actions workflow

## Current project status

This README establishes the DARTA project landing page and product scope. The previously supplied DARTA Android project archive is the starting application scaffold. The source project and cloud-build workflow still need to be committed into this DARTA directory before a GitHub Actions build can be run from this repository.

A successful cloud build, installation test on the target phone, and tests with actual compatible thermal and radar hardware are separate milestones.

## Development sequence

1. Commit the Android scaffold and reproducible cloud-build workflow.
2. Build and install a debug APK using GitHub Actions.
3. Validate the application interface with clearly labelled demonstration data.
4. Integrate a compatible Android thermal camera SDK.
5. Integrate an external radar module through a documented USB, Bluetooth or Wi-Fi interface.
6. Validate sensor fusion, measurement uncertainty, power use, permissions and recording controls.
7. Prepare release signing, privacy documentation and Google Play publication materials.

## Project principle

One application, one DARTA identity, and one integrated Android experience. Each sensor contributes its own measurements to a shared detection view, with the source and uncertainty of every observation kept clear.
