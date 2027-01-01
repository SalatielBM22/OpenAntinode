# ADR-0007: Room capture — parametric editor first, ESP32 scanner second

* **Status:** Proposed
* **Date:** 2027-01-01

## Context

Simulation needs a few large surfaces with materials, not a detailed 3D model. No iPhone or iPad LiDAR is available; an ESP32 is.

## Decision

1. Parametric editor: floor plan, height, boxes. No Blender.
2. ESP32 pan-tilt scanner with a single-point time-of-flight module ([design](../acoustics/room-capture.md)).
3. Phone LiDAR or photo-based reconstruction later, behind the same `room.schema.json`. For photos: MapAnything, as a separate process, with the Apache-2.0 code and the `facebook/map-anything-apache` checkpoint (its other checkpoint is CC BY-NC 4.0 and is not used). DUSt3R and MASt3R (CC BY-NC-SA 4.0) and VGGT (its own restricted licence) are not adopted.

## Consequences

Capture is replaceable. The scanner is optional hardware: nothing depends on it.
