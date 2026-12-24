#!/usr/bin/env python3
"""Bounded forensic audit of the 2021 'Infrared' colour-channel hint.

Creator message #6250 ('Infrared') followed a question about combining
black/white/yellow/blue channels to obtain red. This script does not assume the
interpretation is correct. It audits pinned original images, checks the six
grayscale hex values posted by a participant, and tests a small preregistered
family of channel transforms as QR inputs.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

SPECIAL_LEVELS = (0x01, 0x03, 0x05, 0x07, 0x13, 0x15)


def image_metrics(path: Path, label: str) -> tuple[dict, np.ndarray]:
    raw = path.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    with Image.open(path) as im:
        source_mode = im.mode
        size = im.size
        rgb = np.asarray(im.convert("RGB"), dtype=np.uint8)

    pixels = rgb.reshape(-1, 3)
    unique_colours, counts = np.unique(pixels, axis=0, return_counts=True)
    colour_hist = {
        "#{:02X}{:02X}{:02X}".format(*map(int, colour)): int(count)
        for colour, count in zip(unique_colours, counts)
    }
    gray_levels = sorted({
        int(colour[0])
        for colour in unique_colours
        if int(colour[0]) == int(colour[1]) == int(colour[2])
    })
    special_counts = {
        f"#{v:02X}{v:02X}{v:02X}": int(colour_hist.get(f"#{v:02X}{v:02X}{v:02X}", 0))
        for v in SPECIAL_LEVELS
    }
    per_channel_special = {
        channel: {
            str(v): int(np.count_nonzero(pixels[:, i] == v))
            for v in SPECIAL_LEVELS
        }
        for i, channel in enumerate(("R", "G", "B"))
    }
    exact_basic = {
        "black": int(np.count_nonzero(np.all(pixels == (0, 0, 0), axis=1))),
        "white": int(np.count_nonzero(np.all(pixels == (255, 255, 255), axis=1))),
        "red": int(np.count_nonzero(np.all(pixels == (255, 0, 0), axis=1))),
        "yellow": int(np.count_nonzero(np.all(pixels == (255, 255, 0), axis=1))),
        "blue": int(np.count_nonzero(np.all(pixels == (0, 0, 255), axis=1))),
        "purple": int(np.count_nonzero(np.all(pixels == (255, 0, 255), axis=1))),
        "orange": int(np.count_nonzero(np.all(pixels == (255, 165, 0), axis=1))),
    }
    metrics = {
        "label": label,
        "file": str(path),
        "bytes": len(raw),
        "sha256": sha256,
        "source_mode": source_mode,
        "width": int(size[0]),
        "height": int(size[1]),
        "unique_rgb_colours": int(len(unique_colours)),
        "grayscale_unique_levels": gray_levels,
        "grayscale_levels_count": len(gray_levels),
        "participant_rgb_hex_codes": special_counts,
        "per_channel_counts_for_levels_1_3_5_7_19_21": per_channel_special,
        "basic_colour_pixel_counts": exact_basic,
        "most_common_rgb": sorted(colour_hist.items(), key=lambda item: (-item[1], item[0]))[:24],
    }
    return metrics, rgb


def candidate_views(rgb: np.ndarray) -> dict[str, np.ndarray]:
    r = rgb[:, :, 0].astype(np.uint16)
    g = rgb[:, :, 1].astype(np.uint16)
    b = rgb[:, :, 2].astype(np.uint16)
    views = {
        "red": r,
        "green": g,
        "blue": b,
        "inverse_red_infrared": 255 - r,
        "red_minus_green": np.clip(r - g, 0, 255),
        "red_minus_blue": np.clip(r - b, 0, 255),
        "green_minus_red": np.clip(g - r, 0, 255),
        "blue_minus_red": np.clip(b - r, 0, 255),
        "red_plus_green_mod256": (r + g) % 256,
        "red_plus_blue_mod256": (r + b) % 256,
        "green_plus_blue_mod256": (g + b) % 256,
        "rgb_sum_mod256": (r + g + b) % 256,
        "rgb_sum_clipped": np.clip(r + g + b, 0, 255),
        "rgb_xor": np.bitwise_xor(np.bitwise_xor(r, g), b),
        "red_complement_plus_green_blue": ((255 - r) + g + b) % 256,
    }
    return {name: arr.astype(np.uint8) for name, arr in views.items()}


def variants_for_qr(base: np.ndarray) -> dict[str, np.ndarray]:
    variants = {"gray": base}
    for threshold_name, mode in (("otsu", cv2.THRESH_BINARY), ("otsu_inv", cv2.THRESH_BINARY_INV)):
        _, result = cv2.threshold(base, 0, 255, mode | cv2.THRESH_OTSU)
        variants[threshold_name] = result
    if min(base.shape) >= 24:
        adaptive = cv2.adaptiveThreshold(
            base, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 21, 5,
        )
        variants["adaptive_gaussian_21_5"] = adaptive
        variants["adaptive_gaussian_21_5_inv"] = cv2.bitwise_not(adaptive)
    return variants


def decode_qr_candidates(rgb: np.ndarray) -> tuple[list[dict], dict]:
    detector = cv2.QRCodeDetector()
    successes: dict[tuple[str, str], dict] = {}
    attempts = 0
    variant_counts: dict[str, int] = collections.Counter()
    views = candidate_views(rgb)

    for view_name, channel in views.items():
        for variant_name, matrix in variants_for_qr(channel).items():
            for rotation in (0, 90, 180, 270):
                rotated = np.ascontiguousarray(np.rot90(matrix, k=rotation // 90))
                for scale in (1, 2):
                    attempts += 1
                    candidate = rotated if scale == 1 else cv2.resize(
                        rotated, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST
                    )
                    try:
                        value, points, _straight = detector.detectAndDecode(candidate)
                        if value:
                            key = (view_name, variant_name)
                            successes[key] = {
                                "view": view_name,
                                "variant": variant_name,
                                "rotation_degrees": rotation,
                                "scale": scale,
                                "decoded_text": value,
                                "detected": points is not None,
                            }
                            variant_counts[view_name] += 1
                    except cv2.error:
                        continue

    return list(successes.values()), {
        "deterministic_qr_decode_attempts": attempts,
        "successful_unique_view_variant_pairs": len(successes),
        "successes_by_view": dict(variant_counts),
    }


def channel_summaries(rgb: np.ndarray) -> dict:
    summaries = {}
    for name, channel in zip(("R", "G", "B"), cv2.split(rgb)):
        summaries[name] = {
            "min": int(channel.min()),
            "max": int(channel.max()),
            "mean": round(float(channel.mean()), 6),
            "nonzero_pixels": int(np.count_nonzero(channel)),
            "unique_values": int(len(np.unique(channel))),
        }
    return summaries


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--poster", type=Path, required=True)
    parser.add_argument("--seeded", type=Path, required=True)
    parser.add_argument("--rabbit", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("infrared-audit.json"))
    args = parser.parse_args()

    input_files = {
        "poster": args.poster,
        "seeded": args.seeded,
        "rabbit": args.rabbit,
    }
    image_results = {}
    qr_results = {}

    for label, path in input_files.items():
        metrics, rgb = image_metrics(path, label)
        image_results[label] = metrics
        image_results[label]["channel_summaries"] = channel_summaries(rgb)
        qr_hits, qr_summary = decode_qr_candidates(rgb)
        qr_results[label] = {**qr_summary, "hits": qr_hits}

    report = {
        "source_context": {
            "creator_message": "#6250, 2021-03-05 08:15:26 UTC: 'Infrared'",
            "immediate_context": "Participants asked whether to XOR black/white/yellow/blue or sum for red; next message said 'inverted'.",
            "source_note": "The phrase is ambiguous; this report tests inverse-red and explicit RGB channel combinations without assuming that interpretation is correct.",
            "participant_values": ["010101", "030303", "050505", "070707", "131313", "151515"],
            "participant_values_are_creator_clue": False,
        },
        "images": image_results,
        "qr_decode": qr_results,
        "tested_transforms": [
            "R, G, B",
            "255-R (inverse red / infrared interpretation)",
            "R-G, R-B, G-R, B-R (clipped differences)",
            "R+G, R+B, G+B, R+G+B modulo 256",
            "clipped RGB sum",
            "R XOR G XOR B",
            "(255-R)+G+B modulo 256",
            "Otsu binary/inverse and adaptive threshold for each transform",
            "rotations 0/90/180/270 and scales 1x/2x",
        ],
        "interpretation": (
            "This audit is a bounded image-channel/QR readability test. A decoded QR "
            "message would be an observation to follow up, not a puzzle solution. "
            "A null QR decode does not prove the infrared hint irrelevant: the intended "
            "object could be a pixel/prime selector rather than a conventional QR code."
        ),
    }
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "images": {
            name: {
                "size": [data["width"], data["height"]],
                "unique_rgb_colours": data["unique_rgb_colours"],
                "participant_rgb_hex_codes": data["participant_rgb_hex_codes"],
                "basic_colour_pixel_counts": data["basic_colour_pixel_counts"],
            }
            for name, data in image_results.items()
        },
        "qr_decode": {
            name: {
                "attempts": data["deterministic_qr_decode_attempts"],
                "hits": data["successful_unique_view_variant_pairs"],
                "successes": data["hits"],
            }
            for name, data in qr_results.items()
        },
        "output": str(args.output),
    }, indent=2, sort_keys=True))
    print("INFRARED_HINT_IMAGE_AUDIT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
