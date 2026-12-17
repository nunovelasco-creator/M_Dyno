# M_Dyno

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [a90e9130](https://github.com/nunovelasco-creator/M_Dyno/commit/a90e913077b8b971cb79184c09aa8fcac80a7691) — 2026-12-17
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_Dyno/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Dyno/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_Dyno/actions)
- **Base upstream registada:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;Dyno | 1.7.1 | [Manifesto](https://github.com/nunovelasco-creator/M_Dyno/blob/main/apps/dyno/app.json) |

### Publicações recentes / Recent releases

Ainda não há releases versionadas publicadas neste repositório.
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [a90e9130](https://github.com/nunovelasco-creator/M_Dyno/commit/a90e913077b8b971cb79184c09aa8fcac80a7691) · 2026-12-17 — Fix candidate manifest write indentation in qualification workflow
- [df94991e](https://github.com/nunovelasco-creator/M_Dyno/commit/df94991ed53f44c9d05f3bdb6b30ae5ed96708cd) · 2026-12-17 — docs: mirror original application documentation
- [50eb72b1](https://github.com/nunovelasco-creator/M_Dyno/commit/50eb72b1ffafb2a838f66f754e86720bd6d38fe4) · 2026-12-17 — Apply approved M&#95;Dyno icon and gated upstream qualification and release workflows
- [be0a294d](https://github.com/nunovelasco-creator/M_Dyno/commit/be0a294d9150b5ce36f598572c696eaccf68f6ee) · 2026-12-17 — Import pinned Virtual Dyno 1.7.0 and preserve original app identity
- [d0c9b6a1](https://github.com/nunovelasco-creator/M_Dyno/commit/d0c9b6a19156fc30ef413d4618af850624a0ccc2) · 2026-12-17 — Initial commit

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Dyno — adaptação do projeto original

**Origem:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [base aceite 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**Alterações específicas da nossa aplicação:** Nome e ícone próprios; layout, lógica e funções originais preservados.

**Instalação da versão M:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status). Não instalar simultaneamente a versão original com o mesmo ID.

### Descrição e imagens do autor original

> As imagens e instruções originais documentam o upstream; não são garantia de que o layout M ou a validação física sejam idênticos.

- **Virtual Dyno** — Do a full-throttle pull in one gear and get a power and torque curve, calculated from acceleration, car weight, air drag and rolling resistance. *Calculation*: as before 1.7 (the default: the acceleration sensor alone), or the 1.7 model, being tried on cars: the car's spinning parts (wheels and engine side, by the gear's ratio, so pulls in 2nd and 3rd agree), the road's slope (from the cruise just before the pull), and the acceleration sensor's shape anchored to the wheel speed over the whole pull (taking off the body's squat and the sensor's lag; the speed arrives only 10 times a second, too coarse for its own slope). Optionally corrected to standard air (SAE J1349 or DIN 70020, the pressure read from the engine computer while the Dyno screen shows); the engine computer's own torque gives the drivetrain loss it implies, to check yours against. `apps/dyno/physics.js` has the model; `kit/tools/test_dyno.js` checks it against a made-up car whose power is known, its signals timed as the car sends them. Settings for weight, body shape, drivetrain loss, hp/PS/kW and Nm/lb-ft/kgm. The rpm axis on Auto ends at 6000 for a diesel and 8000 for a petrol (*Engine* setting, as in Redline). Runs are saved; pin one as a baseline to see ± on every new pull (since 1.7 the first and last moments of a pull are left out in every mode, so a curve starts a little higher and ends a little lower than one saved before). Optional overlay of the engine computer's own torque reading.

![Original dyno screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/dyno.png)

[Documentação e instruções originais completas](docs/upstream/README.md) · [Licença original](docs/upstream/LICENSE.original)

<!-- M-UPSTREAM-DOCS:END -->

Independent adaptation of [Virtual Dyno](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/dyno) by cauliflowermossgrape and contributors (MIT). Original app ID `dyno`, base 1.7.0; local version 1.7.1. Original JavaScript and physics model preserved. Only name and icon are intended to differ. Requires idrive7-renderd >= 2.1.15; initial M_STORE distribution ID7 only. Estimated power and torque are not a physical dynamometer measurement. Acceleration tests only in a controlled environment. Installation through [M_STORE](https://github.com/nunovelasco-creator/M_STORE) after package qualification.

[Original screenshot](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/dyno.png) · [Upstream instructions](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/README.md) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)
