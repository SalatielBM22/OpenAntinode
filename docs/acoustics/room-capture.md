# Room capture with an ESP32

**Status:** design to be validated; nothing built yet.

## Scanner

| Part | Note |
| :--- | :--- |
| ESP32 (any variant with UART or I2C) | drives the servos, streams points |
| Benewake TFmini Plus | 0.1–12 m on a 90 % reflective target, 0.1–4 m at 10 %; ±5 cm from 0.1 to 5 m, ±1 % beyond; 3.6° field of view; UART or I2C |
| 2 hobby servos, pan-tilt bracket | 180° each: pan 0–180°, tilt from horizon through zenith to the opposite horizon covers the upper hemisphere |
| 5 V supply able to feed servos and module | check logic levels in the datasheet |

The floor is not scanned: record the sensor height.

## Geometry

`p = R_pan · (a + R_tilt · ((r, 0, 0) + o))`, where `o` is the sensor offset from the tilt axis and `a` the offset of the tilt axis from the pan axis. Both are calibrated. Output: CSV of `pan_deg, tilt_deg, range_m`. The host fits planes (RANSAC then least squares) and writes `room.json` with `capture.method = "esp32_tof"`.

## Budget

* A 3° grid is 60 × 60 = 3600 points; at an assumed 0.1 s per point, about 6 minutes.
* At 4 m, the 3.6° beam spot is about 25 cm wide: edges and corners are blurred, which plane fitting tolerates.
* A 5 cm error on a 4 m dimension is 1.25 %, and shifts the corresponding mode frequencies by about the same ratio.

## Acceptance test

Three room dimensions from the scan against a tape measure, error within the sensor specification.

## Alternative sensor

ST VL53L5CX: 4×4 or 8×8 zones, 65° diagonal field of view, up to 4 m. Faster, shorter range.

## Photo-based reconstruction (later)

For irregular rooms only; a rectangular room is faster with a tape measure and the parametric editor. Candidate: MapAnything with the Apache-2.0 checkpoint, which predicts metric geometry and accepts known intrinsics, depth or poses. It needs a GPU. Check its scale against the tape; its accuracy was not measured here. For horns and waveguides, measure the profile with a caliper.

## Research track

The shape of a convex polyhedral room can be computed from impulse responses recorded by a few microphones, using first-order echoes (Dokmanić et al., 2013). Furniture and non-convex rooms fall outside that assumption. TODO(verify-fulltext): minimum number of microphones and conditions.
