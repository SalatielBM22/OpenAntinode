#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validate the schemas and examples in spec/. Exit status 1 on any failure."""
import copy
import hashlib
import json
import os
import sys
import tomllib
from pathlib import Path

from jsonschema import Draft202012Validator

SPEC = Path(__file__).resolve().parent
EXAMPLES = SPEC / "examples"
NAMES = ("material", "room", "measurement", "correction", "loudspeaker", "solver-request", "solver-result")


def reject_constant(token):
    raise ValueError(f"{token} is not valid JSON")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_constant)


def increasing(values):
    return all(a < b for a, b in zip(values, values[1:]))


def duplicates(values):
    return len(set(values)) != len(values)


def file_errors(ref):
    path = EXAMPLES / ref["path"]
    if not path.is_file():
        return [f"missing file {ref['path']}"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != ref["sha256"]:
        return [f"hash mismatch {ref['path']}"]
    return []


def semantic_errors(name, doc):
    """Cross-field rules that JSON Schema cannot express."""
    errors = []
    if name == "material":
        for block, axis, others in (("bands", "center_hz", ("absorption", "scattering")),
                                    ("surface_impedance", "freq_hz", ("z_re", "z_im"))):
            if block in doc:
                data = doc[block]
                if any(len(data[k]) != len(data[axis]) for k in others if k in data):
                    errors.append(f"{block}: array lengths differ")
                if not increasing(data[axis]):
                    errors.append(f"{block}.{axis} is not increasing")
    elif name == "room":
        count = len(doc["vertices_m"])
        if any(i >= count for face in doc["faces"] for i in face["vertices"]):
            errors.append("a face refers to a missing vertex")
        for key in ("faces", "sources", "receivers"):
            if duplicates([item["id"] for item in doc.get(key, [])]):
                errors.append(f"duplicate id in {key}")
    elif name == "measurement":
        positions = doc["positions"]
        if duplicates([p["receiver_id"] for p in positions]):
            errors.append("duplicate receiver_id")
        if duplicates([Path(p["response"]["path"]).stem for p in positions]):
            errors.append("response file names must be unique (PhaseCraft uses them as ids)")
        for position in positions:
            if position["response"]["format"] == "mic_cal":
                errors.append("a calibration file is not a response")
            errors += file_errors(position["response"])
        calibration = doc.get("microphone", {}).get("calibration")
        if calibration:
            if calibration["format"] != "mic_cal":
                errors.append("calibration format must be mic_cal")
            errors += file_errors(calibration)
    elif name == "correction":
        nyquist = doc["sample_rate_hz"] / 2
        low, high = doc["band_hz"]
        if not low < high <= nyquist:
            errors.append("band_hz is invalid")
        edge = 0
        for region in doc["mask"]:
            if region["f_low_hz"] != edge or region["f_high_hz"] <= region["f_low_hz"]:
                errors.append("mask must be contiguous and ordered from 0 Hz")
                break
            edge = region["f_high_hz"]
        if edge != nyquist:
            errors.append("mask must end at Nyquist")
        if all(region["policy"] == "do_not_correct" for region in doc["mask"]):
            errors.append("mask allows no correction, reference gain is undefined")
        high_pass = doc["constraints"].get("excursion_hpf_hz")
        if high_pass and any(r["policy"] == "do_not_correct" and r["f_low_hz"] < high_pass for r in doc["mask"]):
            errors.append("do_not_correct below excursion_hpf_hz cannot be met")
    elif name == "loudspeaker":
        for ref in doc.get("directivity", {}).get("files", []):
            errors += file_errors(ref)
    elif name == "solver-request":
        if not increasing(doc["freq_range_hz"]):
            errors.append("freq_range_hz is not increasing")
        refs = [doc["room"]] if "room" in doc else []
        for ref in refs + doc.get("materials", []) + doc.get("loudspeakers", []):
            errors += file_errors(ref)
    elif name == "solver-result":
        if "valid_range_hz" in doc and not increasing(doc["valid_range_hz"]):
            errors.append("valid_range_hz is not increasing")
        for ref in doc.get("outputs", []):
            errors += file_errors(ref)
    return errors


def errors_of(name, doc):
    validator = Draft202012Validator(load(SPEC / f"{name}.schema.json"))
    errors = [e.message for e in validator.iter_errors(doc)]
    return errors or semantic_errors(name, doc)


def set_path(doc, path, value):
    for key in path[:-1]:
        doc = doc[key]
    doc[path[-1]] = value


# Each entry must be rejected: (schema, path into the example, bad value).
REJECT = (
    ("material", ("bands", "absorption"), [0.5]),
    ("material", ("porous", "layers", 0, "model"), "jca"),
    ("material", ("porous", "backing"), "air_gap"),
    ("room", ("faces", 0, "vertices"), [0, 1, 99]),
    ("room", ("faces", 0, "vertices"), [0, 0, 0]),
    ("room", ("receivers", 1, "id"), "pos1"),
    ("measurement", ("positions", 0, "response", "sha256"), "0" * 64),
    ("measurement", ("positions", 1, "receiver_id"), "pos1"),
    ("measurement", ("positions", 0, "response", "format"), "mic_cal"),
    ("correction", ("id",), "1room"),
    ("correction", ("id",), "room\n"),
    ("correction", ("constraints", "max_boost_db"), -1),
    ("correction", ("constraints", "max_true_peak_dbtp"), 1),
    ("correction", ("constraints", "excursion_hpf_hz"), 35),
    ("correction", ("mask",), [{"f_low_hz": 0, "f_high_hz": 24000, "policy": "do_not_correct"}]),
    ("correction", ("mask", 1, "f_low_hz"), 40),
    ("loudspeaker", ("enclosure", "type"), "vented"),
    ("solver-request", ("engine",), "pa_coherent"),
    ("solver-request", ("freq_range_hz",), [200, 20]),
    ("solver-request", ("room", "sha256"), "0" * 64),
    ("solver-result", ("status",), "ok"),
)

# Each recipe change must be detected: (path into recipe.toml, wrong value).
REJECT_RECIPE = (
    (("name",), "other"),
    (("specification", "target"), "harman"),
    (("specification", "band_high_hz"), 500.0),
    (("specification", "max_boost_db"), 9.0),
    (("specification", "measurement", "weights"), [1.0, 9.0]),
    (("design", "method"), "sobol_qmc"),
    (("design", "phase_mode"), "linear"),
    (("design", "n_fft"), 4096),
)


def recipe_errors(recipe, correction, measurement):
    """The mapping table of docs/architecture/contracts-and-interfaces.md."""
    spec, design, limits = recipe["specification"], recipe["design"], correction["constraints"]
    positions = measurement["positions"]
    same = ("max_boost_db", "max_cut_db", "max_group_delay_ms", "max_preringing_db",
            "max_true_peak_dbtp", "schroeder_hz", "max_modal_boost_db", "excursion_hpf_hz")
    pairs = [(k, spec.get(k), limits.get(k)) for k in same]
    pairs += [
        ("name", recipe["name"], correction["id"]),
        ("workflow", recipe["workflow"], "FIR_SYNTHESIS"),
        ("method", design["method"], "adjoint_grad"),
        ("phase_mode", design["phase_mode"], limits["phase_mode"]),
        ("target", spec["target"], correction["target"]),
        ("band", [spec["band_low_hz"], spec["band_high_hz"]], correction["band_hz"]),
        ("fs_hz", spec["fs_hz"], correction["sample_rate_hz"]),
        ("measurement rate", measurement["sample_rate_hz"], correction["sample_rate_hz"]),
        ("measurement id", measurement["id"], correction["measurement_set_id"]),
        ("files", spec["measurement"]["files"], [p["response"]["path"] for p in positions]),
        ("weights", spec["measurement"]["weights"], [p["weight"] for p in positions]),
    ]
    errors = [f"recipe: {label} differs" for label, found, wanted in pairs if found != wanted]
    taps, n_fft = design["n_taps"], design["n_fft"]
    if taps > limits["max_taps"]:
        errors.append("recipe: n_taps exceeds max_taps")
    if n_fft < taps or n_fft & (n_fft - 1):
        errors.append("recipe: n_fft must be a power of two not smaller than n_taps")
    if design["phase_mode"] == "linear" and taps % 2 == 0:
        errors.append("recipe: linear phase needs an odd n_taps")
    if recipe["quantization"]["coeff_format"] not in ("Q1.23", "Q1.31"):
        errors.append("recipe: this route takes Q1.23 or Q1.31")
    return errors


def check_recipe(correction, measurement):
    recipe = tomllib.loads((EXAMPLES / "recipe.toml").read_text(encoding="utf-8"))
    errors = recipe_errors(recipe, correction, measurement)
    for path, value in REJECT_RECIPE:
        bad = copy.deepcopy(recipe)
        set_path(bad, path, value)
        if not recipe_errors(bad, correction, measurement):
            errors.append(f"recipe: accepted wrong {'.'.join(path)}")
    root = os.environ.get("PHASECRAFT_DIR")
    if root:
        schema = load(Path(root) / "spec" / "compiler-recipe.schema.json")
        errors += [e.message for e in Draft202012Validator(schema).iter_errors(recipe)]
    else:
        print("note: PHASECRAFT_DIR not set, recipe not checked against the PhaseCraft schema")
    return errors


def main():
    failures = []
    examples = {}
    for name in NAMES:
        Draft202012Validator.check_schema(load(SPEC / f"{name}.schema.json"))
        examples[name] = load(EXAMPLES / f"{name}.example.json")
        failures += [f"{name}: {e}" for e in errors_of(name, examples[name])]
    if not failures:
        for name, path, value in REJECT:
            bad = copy.deepcopy(examples[name])
            set_path(bad, path, value)
            if not errors_of(name, bad):
                failures.append(f"{name}: accepted invalid {'.'.join(map(str, path))}")
        failures += check_recipe(examples["correction"], examples["measurement"])
    for failure in failures:
        print(failure)
    print(f"{len(NAMES)} schemas, {len(REJECT) + len(REJECT_RECIPE)} rejection cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
