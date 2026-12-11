# Blueprint submission checklist — ALPHA FOC v13
Source: https://blueprint.hackclub.com/about/submission-guidelines (mirrored in https://github.com/hackclub/blueprint/blob/main/docs/about/submission-guidelines.md)

## Present in this package
| Requirement | File(s) | Status |
|---|---|---|
| README.md with description / how to use / why | README.md | ⚠️ skeleton — prose must be written by you (no AI READMEs) |
| 3D model screenshot | images/foc_v13_3d_iso.png, _3d_top.png, _3d_bottom.png | ✅ (KiCad 3D render) |
| PCB screenshot | images/foc_v13_top/bottom/in1/in2.png | ✅ |
| Wiring diagram | schematic covers on-board wiring; off-board wiring (battery → board, CAN chain, motor) | ⚠️ add a simple diagram if you wire anything off-PCB |
| BOM table at end of README, with links | README.md (BOM section) | ✅ |
| BOM CSV in root, with links | BOM.csv (LCSC links, prices 2026-11-19 at MOQ) | ✅ |
| PCB sources | pcb/foc_v13.kicad_pro/.kicad_sch/.kicad_pcb/.kicad_prl, pcb/foc_v13_sch.pdf | ✅ |
| Gerbers zip | production/foc_v13_gerber.zip (LCSC text removed from silkscreen) | ✅ |
| JLC assembly files | production/foc_v13_BOM_JLC.csv (31 lines), production/foc_v13_CPL_JLC.csv (65) | ✅ |
| STEP of board + parts | cad/foc_v13.step | ✅ PCB only (no motor/joint) |
| DRC report | docs/foc_v13_drc.rpt/.json | ✅ 0 err / 0 unconnected / 4 warnings |
| Design notes / current estimates | docs/v13_design_notes.md, docs/foc_v13_widths.json | ✅ |
| Organised folders | pcb/ production/ cad/ images/ docs/ firmware/ | ✅ |

## Missing / you must do
1. **Firmware** — required ("You have firmware present, even if it's untested"; a motor driver needs custom logic). firmware/ only has a placeholder.
2. **README prose + journal entries in your own words**, with **real hours** per session (journal: ≥150 chars, ≥1 image, ≥0.5 h each; ≥3 entries; plausible, non-identical times).
3. **Sanity check by another person** ("You have sanity checked your design with someone else!") — e.g. ask in #blueprint.
4. **Full CAD assembly?** If reviewers treat this as part of the ALPHA joint, they may want the joint/motor STEP + source (.f3d/.FCStd/Onshape link). PCB-only projects don't need CAD source per the reviewer guide.
5. **Photos** of fill23 boards / bring-up (helps journal + "project photo in README").
6. **Bus-wire option** — not included (generator data was lost; can be rebuilt).
7. **GitHub repo** — put this folder in a public repo; Blueprint reviews the repo.
8. Optional: add a board name/version text on silkscreen (none now apart from refs).
