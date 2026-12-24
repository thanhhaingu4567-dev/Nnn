from array import array
from pathlib import Path
import math
import random
import struct
import sys
import wave

ROOT = Path(__file__).resolve().parents[1]
SKIN_SIZE = 64
RATE = 22050
SCALE = (0.2, 0.2, 0.2)
TRANSLATE = (-25.6, -25.6, -25.6)
CENTER = (128.0, 128.0, 128.0)
CORNER_NORMALS = {
    (-1, -1, -1): 159,
    (1, -1, -1): 99,
    (1, 1, -1): 73,
    (-1, 1, -1): 156,
    (-1, -1, 1): 125,
    (1, -1, 1): 138,
    (1, 1, 1): 45,
    (-1, 1, 1): 17,
}
BOX_TRIANGLES = (
    (0, 2, 1), (0, 3, 2),
    (4, 5, 6), (4, 6, 7),
    (0, 1, 5), (0, 5, 4),
    (1, 2, 6), (1, 6, 5),
    (2, 3, 7), (2, 7, 6),
    (3, 0, 4), (3, 4, 7),
)
PARTS = (
    {"center": (128, 128, 128), "size": (96, 32, 32), "color": 12, "rotation": (0, 0, 0)},
    {"center": (184, 128, 136), "size": (48, 12, 12), "color": 0, "rotation": (0, 0, 0)},
    {"center": (212, 128, 136), "size": (12, 20, 20), "color": 8, "rotation": (0, 0, 0)},
    {"center": (68, 128, 120), "size": (40, 28, 40), "color": 47, "rotation": (0, 0, 0)},
    {"center": (112, 128, 92), "size": (20, 24, 40), "color": 8, "rotation": (0, -20, 0)},
    {"center": (136, 128, 88), "size": (24, 20, 48), "color": 12, "rotation": (0, 0, 0), "part": "magazine"},
    {"center": (144, 128, 156), "size": (40, 8, 12), "color": 0, "rotation": (0, 0, 0)},
    {"center": (128, 148, 140), "size": (32, 8, 8), "color": 15, "rotation": (0, 0, 0), "part": "bolt"},
)
FRAMES = (
    {"name": "idle", "translate": (0, 0, 0), "rotate": (0, 0, 0), "parts": {}},
    {"name": "idle_bob", "translate": (0, 0, -4), "rotate": (0, 0, 0), "parts": {}},
    {"name": "draw_low", "translate": (0, 0, -48), "rotate": (0, -25, 0), "parts": {}},
    {"name": "draw_mid", "translate": (0, 0, -24), "rotate": (0, -12, 0), "parts": {}},
    {"name": "draw_high", "translate": (0, 0, -4), "rotate": (0, -2, 0), "parts": {}},
    {"name": "fire", "translate": (-6, 0, 2), "rotate": (0, 4, 0), "parts": {}},
    {"name": "reload_low", "translate": (0, 0, -32), "rotate": (20, -20, 0), "parts": {}},
    {"name": "reload_tilt", "translate": (0, -8, -20), "rotate": (35, -10, 0), "parts": {}},
    {"name": "reload_mag_out", "translate": (0, -8, -20), "rotate": (35, -10, 0), "parts": {"magazine": (0, 0, -40)}},
    {"name": "reload_mag_in", "translate": (0, -8, -20), "rotate": (35, -10, 0), "parts": {"magazine": (0, 0, 0)}},
    {"name": "reload_bolt", "translate": (0, -4, -12), "rotate": (20, -5, 0), "parts": {"bolt": (-16, 0, 0)}},
    {"name": "reload_high", "translate": (0, 0, -4), "rotate": (0, 0, 0), "parts": {}},
)


def rotate(point, center, angles):
    x, y, z = (point[i] - center[i] for i in range(3))
    ax, ay, az = (math.radians(a) for a in angles)
    y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
    x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
    x, y = x * math.cos(az) - y * math.sin(az), x * math.sin(az) + y * math.cos(az)
    return (x + center[0], y + center[1], z + center[2])


def box(part):
    cx, cy, cz = part["center"]
    sx, sy, sz = (v / 2 for v in part["size"])
    corners = (
        (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
        (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1),
    )
    vertices = []
    normals = []
    for signs in corners:
        point = (cx + signs[0] * sx, cy + signs[1] * sy, cz + signs[2] * sz)
        vertices.append(rotate(point, part["center"], part["rotation"]))
        normals.append(CORNER_NORMALS[signs])
    return vertices, normals


def build_mdl():
    vertices = []
    normals = []
    vertex_parts = []
    triangles = []
    skin = bytearray(SKIN_SIZE * SKIN_SIZE)
    for part_index, part in enumerate(PARTS):
        part_vertices, part_normals = box(part)
        offset = len(vertices)
        vertices.extend(part_vertices)
        normals.extend(part_normals)
        vertex_parts.extend([part_index] * 8)
        for triangle in BOX_TRIANGLES:
            triangles.append(tuple(offset + i for i in triangle))
        patch_x = (part_index % 8) * 8
        patch_y = (part_index // 8) * 8
        for y in range(patch_y, patch_y + 8):
            for x in range(patch_x, patch_x + 8):
                skin[y * SKIN_SIZE + x] = part["color"]

    frame_data = []
    for frame in FRAMES:
        current = []
        for index, point in enumerate(vertices):
            part = PARTS[vertex_parts[index]]
            local = frame["parts"].get(part.get("part"), (0, 0, 0))
            moved = tuple(point[i] + local[i] for i in range(3))
            rotated = rotate(moved, CENTER, frame["rotate"])
            translated = tuple(rotated[i] + frame["translate"][i] for i in range(3))
            compressed = tuple(max(0, min(255, round(v))) for v in translated)
            current.append((compressed, normals[index]))
        frame_data.append(current)

    radius = 0.0
    for frame in frame_data:
        for compressed, _ in frame:
            real = tuple(compressed[i] * SCALE[i] + TRANSLATE[i] for i in range(3))
            radius = max(radius, math.sqrt(sum(v * v for v in real)))

    output = bytearray()
    output.extend(struct.pack(
        "<4si3f3ff3f8if",
        b"IDPO", 6,
        *SCALE, *TRANSLATE, radius,
        0.0, 0.0, 0.0,
        1, SKIN_SIZE, SKIN_SIZE, len(vertices), len(triangles), len(frame_data), 0, 0,
        radius * 11.0,
    ))
    output.extend(struct.pack("<i", 0))
    output.extend(skin)
    for part_index in vertex_parts:
        patch_x = (part_index % 8) * 8 + 4
        patch_y = (part_index // 8) * 8 + 4
        output.extend(struct.pack("<iii", 0, patch_x, patch_y))
    for triangle in triangles:
        output.extend(struct.pack("<iiii", 1, *triangle))
    for frame, current in zip(FRAMES, frame_data):
        coords = [item[0] for item in current]
        minimum = tuple(min(v[i] for v in coords) for i in range(3))
        maximum = tuple(max(v[i] for v in coords) for i in range(3))
        output.extend(struct.pack("<i", 0))
        output.extend(bytes(minimum) + b"\0" + bytes(maximum) + b"\0")
        output.extend(frame["name"].encode("ascii").ljust(16, b"\0"))
        for compressed, normal in current:
            output.extend(bytes(compressed) + bytes((normal,)))

    path = ROOT / "assets" / "progs" / "mw3_rifle.mdl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(output)


def pcm(samples):
    values = array("h", (int(max(-1.0, min(1.0, sample)) * 32767) for sample in samples))
    if sys.byteorder != "little":
        values.byteswap()
    return values.tobytes()


def write_wav(name, samples):
    path = ROOT / "assets" / "mw3" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(RATE)
        output.writeframes(pcm(samples))


def add_click(samples, start, amplitude, frequency):
    begin = int(start * RATE)
    length = int(0.055 * RATE)
    rng = random.Random(begin + 17)
    for i in range(length):
        index = begin + i
        if index >= len(samples):
            break
        t = i / RATE
        envelope = math.exp(-t * 75)
        samples[index] += amplitude * envelope * (rng.uniform(-1, 1) * 0.7 + math.sin(2 * math.pi * frequency * t) * 0.3)


def build_sounds():
    rng = random.Random(7)
    fire = []
    for i in range(int(0.22 * RATE)):
        t = i / RATE
        noise = rng.uniform(-1, 1) * math.exp(-t * 28)
        thump = math.sin(2 * math.pi * 75 * t) * math.exp(-t * 18)
        fire.append(noise * 0.75 + thump * 0.45)
    write_wav("rifle_fire.wav", fire)

    reload_samples = [0.0] * int(1.45 * RATE)
    for start, amplitude, frequency in ((0.05, 0.5, 900), (0.35, 0.65, 700), (0.65, 0.75, 500), (0.95, 0.7, 850), (1.25, 0.55, 1000)):
        add_click(reload_samples, start, amplitude, frequency)
    write_wav("rifle_reload.wav", reload_samples)

    draw = []
    rng = random.Random(19)
    for i in range(int(0.25 * RATE)):
        t = i / RATE
        envelope = math.sin(math.pi * t / 0.25)
        draw.append(rng.uniform(-1, 1) * envelope * 0.25)
    add_click(draw, 0.20, 0.6, 800)
    write_wav("rifle_draw.wav", draw)

    empty = [0.0] * int(0.09 * RATE)
    add_click(empty, 0.0, 0.55, 1200)
    write_wav("rifle_empty.wav", empty)


def main():
    build_mdl()
    build_sounds()


if __name__ == "__main__":
    main()
