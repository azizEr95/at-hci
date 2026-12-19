# Electronics (KiCad Schematic — No PCB)

Place your KiCad schematic project files here:

- `haptic_controller.kicad_pro` — KiCad project file
- `haptic_controller.kicad_sch` — Main wiring schematic (Arduino UNO R4 / ESP32, drivers, actuators, power rails). It starts as the Starter Schematic (Arduino + Vibromotor): an Arduino UNO R4 and an Iduino vibration motor module with `IN` → D9, `VCC` → 5V, `GND` → GND. Extend it with your own inputs and actuators.
- `schematic.pdf` — Exported PDF for quick offline review

## Browser Review with KiCanvas

Once your `.kicad_sch` is pushed to GitHub, students and instructors can inspect it interactively without installing KiCad by opening [KiCanvas](https://kicanvas.org/) and pasting the GitHub URL of `electronics/haptic_controller.kicad_sch`.
