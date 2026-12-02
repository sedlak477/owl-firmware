# OWL Firmware

Firmware for the OWL measurement tool.

Uses the [SimpleFOC](https://simplefoc.com/) library.

## How to flash

1. Grab the latest UF2 firmware image from the [releases](https://github.com/sedlak477/owl-firmware/releases) page.
1. Reboot the controller into BOOT mode by holding down the BOOT button while powering/resetting the OWL.
1. The controller will show up as a storage medium in your file explorer.
1. Drop the firmware image into the folder.
1. After a short time, the controller will reboot into the new firmware.

## Serial commands

The OWL shows up as a USB serial device (115200 baud). Send one command per line; each command gets one reply line. Angles are in radians. The firmware prints `ready` after boot, and `?` lists all commands.

| Command | Reply | Description |
|---|---|---|
| `G<angle>` | target | Go to angle. Replies once the error stays below 0.003 rad and the speed below 0.1 rad/s for 100 ms. |
| `T<angle>` | target | Set the target angle without waiting. `T` alone prints the current target. |
| `A` | angle | Absolute angle since power-up. |
| `R` | angle | Mechanical angle within the current revolution (0 to 2π). |
| `V` | volts | Motor supply voltage. |
| `S` | `OK` / `TOO LOW` | Magnetic sensor field strength. |
| `L<0\|1>` | 0 / 1 | User LED off/on. |
| `B<ms>` | ms | Vibrate the motor for the given duration. |
| `F` | version | Firmware version, e.g. `v3.0.0`. Local builds show the `git describe` output. |
| `M...` | setting | SimpleFOC [motor commands](https://docs.simplefoc.com/commander_motor), e.g. `MVP0.5`. Settings are lost on restart. |

The speed is limited to 3.14 rad/s (180°/s). Pressing the user button sends the OWL back to 0.

## Related resources

[owl-ranger](https://github.com/sedlak477/owl-ranger): A script for stepping through some orientations and recording measurements.  
[pyowl](https://github.com/sedlak477/pyowl): A python library for interacting with the OWL.  
[owl-hardware](https://github.com/sedlak477/owl-hardware): Hardware design files for the OWL platform.  
[Dataset](https://doi.org/10.3217/kh254-z8374): Orientation-diverse BLE Channel Sounding and UWB ranging measurements recorded with the OWL.
