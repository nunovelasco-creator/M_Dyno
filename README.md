# M_Dyno

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/dyno/icon.png" alt="M_Dyno launcher icon" width="144" />

## Latest project update — 2026-12-18

The approved foreground-only HD icon removes the old backplate and glow. Source package 1.7.5 was qualified; central 1.7.6 uses the native-size icon. Original virtual dyno logic remains intact; power and torque are estimates.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_Dyno.png) · [Source history](https://github.com/nunovelasco-creator/M_Dyno/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Dyno/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_Dyno 1.7.6** is present in the central catalog (installation ID `dyno`). Available — physical validation pending. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [3e6eff47](https://github.com/nunovelasco-creator/M_Dyno/commit/3e6eff47be865e1adf0a482f848578f965a49615) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_Dyno/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Dyno/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_Dyno/actions)
- **Recorded upstream baseline:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Dyno | 1.7.5 | [Manifest](https://github.com/nunovelasco-creator/M_Dyno/blob/main/apps/dyno/app.json) |

### Recent releases

- [v1.7.5](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/v1.7.5) — 2026-12-17
- [v1.7.4](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/v1.7.4) — 2026-12-17
- [v1.7.3](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/v1.7.3) — 2026-12-17
- [v1.7.2](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/v1.7.2) — 2026-12-17
- [v1.7.1](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/v1.7.1) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_Dyno/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [3e6eff47](https://github.com/nunovelasco-creator/M_Dyno/commit/3e6eff47be865e1adf0a482f848578f965a49615) · 2026-12-18 — docs: refresh project status and show approved app artwork
- [b48b701f](https://github.com/nunovelasco-creator/M_Dyno/commit/b48b701fe9cb9d933e14b1d72909b6f3c0546137) · 2026-12-18 — docs: mirror original application documentation
- [19de05ba](https://github.com/nunovelasco-creator/M_Dyno/commit/19de05badbaf23c60375959e45a23ed2e5daf803) · 2026-12-17 — docs: mirror original application documentation
- [f4e68a0b](https://github.com/nunovelasco-creator/M_Dyno/commit/f4e68a0bbd4eb679c9b2d491bc9502ec85042bf2) · 2026-12-17 — Qualify approved HD icon as new immutable 1.7.5 package
- [321ecbca](https://github.com/nunovelasco-creator/M_Dyno/commit/321ecbca191a62cb008217914a876e92dabb7d46) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [42f600a3](https://github.com/nunovelasco-creator/M_Dyno/commit/42f600a3bfa48f6d0108c5df0e2d7c04ab2e608f) · 2026-12-17 — Apply approved premium launcher icon &#40;1.7.4&#41;
- [2c1e6e90](https://github.com/nunovelasco-creator/M_Dyno/commit/2c1e6e90a9a16309e6c65a4dcf0dd42a1cbc631e) · 2026-12-17 — Remove launcher backplate and glow from M&#95;Dyno 1.7.3
- [f280ec1d](https://github.com/nunovelasco-creator/M_Dyno/commit/f280ec1da4aa191a4acadd0f9846eb474bad9f59) · 2026-12-17 — Qualify foreground-only launcher artwork without changing application logic

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Dyno — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**M-specific changes:** Custom name and icon; original layout, logic and functions preserved.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Virtual Dyno** — Do a full-throttle pull in one gear and get a power and torque curve, calculated from acceleration, car weight, air drag and rolling resistance. *Calculation*: as before 1.7 (the default: the acceleration sensor alone), or the 1.7 model, being tried on cars: the car's spinning parts (wheels and engine side, by the gear's ratio, so pulls in 2nd and 3rd agree), the road's slope (from the cruise just before the pull), and the acceleration sensor's shape anchored to the wheel speed over the whole pull (taking off the body's squat and the sensor's lag; the speed arrives only 10 times a second, too coarse for its own slope). Optionally corrected to standard air (SAE J1349 or DIN 70020, the pressure read from the engine computer while the Dyno screen shows); the engine computer's own torque gives the drivetrain loss it implies, to check yours against. `apps/dyno/physics.js` has the model; `kit/tools/test_dyno.js` checks it against a made-up car whose power is known, its signals timed as the car sends them. Settings for weight, body shape, drivetrain loss, hp/PS/kW and Nm/lb-ft/kgm. The rpm axis on Auto ends at 6000 for a diesel and 8000 for a petrol (*Engine* setting, as in Redline). Runs are saved; pin one as a baseline to see ± on every new pull (since 1.7 the first and last moments of a pull are left out in every mode, so a curve starts a little higher and ends a little lower than one saved before). Optional overlay of the engine computer's own torque reading.

![Original dyno screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/dyno.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

Independent adaptation of [Virtual Dyno](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/dyno) by cauliflowermossgrape and contributors (MIT). Original app ID `dyno`, base 1.7.0; local version 1.7.1. Original JavaScript and physics model preserved. Only name and icon are intended to differ. Requires idrive7-renderd >= 2.1.15; initial M_STORE distribution ID7 only. Estimated power and torque are not a physical dynamometer measurement. Acceleration tests only in a controlled environment. Installation through [M_STORE](https://github.com/nunovelasco-creator/M_STORE) after package qualification.

[Original screenshot](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/dyno.png) · [Upstream instructions](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/README.md) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)
