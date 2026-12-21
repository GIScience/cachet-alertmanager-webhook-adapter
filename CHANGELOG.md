# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project mostly adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased](https://gitlab.heigit.org/heigit/utils/cachet-adapter/-/compare/1.0.1...main)

## [1.0.3](https://gitlab.heigit.org/heigit/utils/cachet-adapter/-/releases/1.0.3) - 2026-12-21

### Fixed

- cleaning the local schedules deleted all schedules from the DB

## [1.0.2](https://gitlab.heigit.org/heigit/utils/cachet-adapter/-/releases/1.0.2) - 2026-12-21

### Fixed

- allow alerts to have no job name label
- broken serialisation of inherited pydantic models

### Added

- functionality to clean the local schedules db if it gets out of snyc (i.e. contains schedules that are neither on the
  server nor in the current schedule window)

## [1.0.1](https://gitlab.heigit.org/heigit/utils/cachet-adapter/-/releases/1.0.1) - 2026-10-14

### Fixed

- Already resolved alerts that are yet unknown to cachet will not be created
  ([#44](https://gitlab.heigit.org/utils/cachet-adapter/-/work_items/40))

## [1.0.0](https://gitlab.heigit.org/heigit/utils/cachet-adapter/-/releases/1.0.0) - 2026-10-01

### Added

- an adapter for Prometheus Alertmanager Webhook calls to be fed into Cachet with basic functionality
    - process alerts and forward to Cachet
    - record updates to alerts
    - provide a dependency tree for components to fail dependent components on central failures
    - synchronise the Cachet and Cachet adapter setup using config files
    - synchronise Cachet scheduled maintenances from a calendar