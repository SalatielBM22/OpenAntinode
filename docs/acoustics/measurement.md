# Measurement

## P0: import, do not capture

Measure with an existing tool (REW or Open Sound Meter) and export one response per position. Writing our own capture comes later, if the import path proves insufficient.

## Procedure

1. Calibrated measurement microphone; note temperature and humidity.
2. Loopback timing reference, the same for all positions.
3. Several positions across the listening area, never a single one.
4. Export complex responses (magnitude and phase).
5. Measure again with the filter loaded. The loop is closed only then.

## For a later room fit

Also export the impulse response (WAV) at about 12 positions spread in all three dimensions, with the same loopback timing reference, and measure each microphone position. Moving one microphone is assumed equivalent to several while the room does not change.

## Later, if capture is added

Exponential sine sweep with linear deconvolution; coherence or signal-to-noise check per band; gated data is valid only above roughly `1 / t_gate`.
