# PLOC

## Beta 35 review

Original OP-1 · HK 3.4 beta 35 · Blackfin GCC 7.3.0. Local SDK checks only. Hardware testing pending.

**Install [standalone ploc.knl](plugins/hundekraft-3.4/ploc.knl?raw=true)** · 0.7.0-hk35 · 26,602 bytes of RAM. Remove plocctrl and replace any previous ploc. All seven controls are built in. The 3.3 presets still apply.

To rebuild, set KENNEL to the beta 35 ext/kennel directory and TC to the Blackfin toolchain root. Run `python3 source/tools/build-beta35.py` with Clang installed. The script stages SDK page accessors and runs three host tests before packing.

Legacy comparison only, do not combine with the standalone build

- [ploc.knl](plugins/ploc.knl?raw=true) · 25,926 bytes of RAM
- [plocctrl.knl](plugins/plocctrl.knl?raw=true) · 1,118 bytes of RAM

Both components retain the legacy API 1 page handshake. Test them together.


Play drops, spray and ripples.

0.7.0 RC1 · HK 3.3 · OP-1 original

[Download ploc.knl](plugins/hundekraft-3.3/ploc.knl?raw=true) · [Guide](https://nicolasfpauly.github.io/Qennel/knl/#ploc) · [Presets](plugins/hundekraft-3.3/ploc-0.7.0-rc1-install.zip?raw=true)

<img src="images/ploc.svg?v=d9066922" alt="PLOC control layout shared with 0.6.2" width="640">

## Controls

| Encoder | Turn | Shift + turn |
| --- | --- | --- |
| Blue | FLOW | Reserved |
| Green | SIZE | HEIGHT |
| White | SPRAY | QUALITY |
| Red | RIPPLE | IMPACT |

## Install

On HK 3.3 replace the synth and remove PLOCCTRL. Hardware testing pending. For HK 3.1.4 use the [0.6.2 package](plugins/ploc-0.6.2-install.zip?raw=true) with its controller.

## Credits

Nicolas Franck Pauly · [Provenance](source/PROVENANCE.md) · [Licence](LICENSE) · [Notice](NOTICE)
