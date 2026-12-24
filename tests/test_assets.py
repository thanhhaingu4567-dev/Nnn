from pathlib import Path
import struct
import unittest
import wave

ROOT = Path(__file__).resolve().parents[1]
FRAME_NAMES = [
    "idle",
    "idle_bob",
    "draw_low",
    "draw_mid",
    "draw_high",
    "fire",
    "reload_low",
    "reload_tilt",
    "reload_mag_out",
    "reload_mag_in",
    "reload_bolt",
    "reload_high",
]


def parse_mdl(path):
    data = path.read_bytes()
    ident, version = struct.unpack_from("<4si", data, 0)
    values = struct.unpack_from("<3f3ff3f8if", data, 8)
    counts = values[10:18]
    num_skins, skin_width, skin_height, num_verts, num_tris, num_frames, synctype, flags = counts
    offset = 84
    for _ in range(num_skins):
        group = struct.unpack_from("<i", data, offset)[0]
        offset += 4
        if group != 0:
            raise AssertionError("grouped skins are not supported by this test")
        offset += skin_width * skin_height
    texcoords = []
    for _ in range(num_verts):
        texcoords.append(struct.unpack_from("<iii", data, offset))
        offset += 12
    triangles = []
    for _ in range(num_tris):
        triangles.append(struct.unpack_from("<iiii", data, offset))
        offset += 16
    frames = []
    for _ in range(num_frames):
        frame_type = struct.unpack_from("<i", data, offset)[0]
        offset += 4
        if frame_type != 0:
            raise AssertionError("grouped frames are not supported by this test")
        offset += 8
        name = data[offset:offset + 16].split(b"\0", 1)[0].decode("ascii")
        offset += 16
        vertices = []
        for _ in range(num_verts):
            vertices.append(tuple(data[offset:offset + 4]))
            offset += 4
        frames.append((name, vertices))
    if offset != len(data):
        raise AssertionError(f"MDL length mismatch: parsed {offset}, file has {len(data)}")
    return {
        "ident": ident,
        "version": version,
        "skin_width": skin_width,
        "skin_height": skin_height,
        "num_verts": num_verts,
        "num_tris": num_tris,
        "num_frames": num_frames,
        "texcoords": texcoords,
        "triangles": triangles,
        "frames": frames,
    }


class MdlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = parse_mdl(ROOT / "assets" / "progs" / "mw3_rifle.mdl")

    def test_header(self):
        model = self.model
        self.assertEqual(model["ident"], b"IDPO")
        self.assertEqual(model["version"], 6)
        self.assertEqual((model["skin_width"], model["skin_height"]), (64, 64))
        self.assertEqual(model["num_verts"], 64)
        self.assertEqual(model["num_tris"], 96)
        self.assertEqual(model["num_frames"], 12)

    def test_frame_names(self):
        self.assertEqual([name for name, _ in self.model["frames"]], FRAME_NAMES)

    def test_vertices_and_triangles(self):
        model = self.model
        for _, vertices in model["frames"]:
            self.assertEqual(len(vertices), model["num_verts"])
            for x, y, z, normal in vertices:
                self.assertTrue(0 <= x <= 255)
                self.assertTrue(0 <= y <= 255)
                self.assertTrue(0 <= z <= 255)
                self.assertTrue(0 <= normal < 162)
        for faces_front, a, b, c in model["triangles"]:
            self.assertEqual(faces_front, 1)
            for index in (a, b, c):
                self.assertTrue(0 <= index < model["num_verts"])


class ProgsTests(unittest.TestCase):
    def test_progs_dat(self):
        for name in ("progs.dat", "progs-lq1.dat"):
            with self.subTest(name=name):
                data = (ROOT / "assets" / "progs" / name).read_bytes()
                self.assertGreater(len(data), 1000)
                self.assertEqual(struct.unpack_from("<i", data, 0)[0], 6)


class WavTests(unittest.TestCase):
    def test_sounds(self):
        for name in ("rifle_fire.wav", "rifle_reload.wav", "rifle_draw.wav", "rifle_empty.wav"):
            with self.subTest(name=name):
                with wave.open(str(ROOT / "assets" / "mw3" / name), "rb") as sound:
                    self.assertEqual(sound.getnchannels(), 1)
                    self.assertEqual(sound.getsampwidth(), 2)
                    self.assertEqual(sound.getframerate(), 22050)
                    self.assertGreater(sound.getnframes(), 0)


if __name__ == "__main__":
    unittest.main()
