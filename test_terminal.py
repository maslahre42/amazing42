import unittest
from io import StringIO
from tempfile import TemporaryDirectory
from pathlib import Path

from a_maze_ing import parse_config
from ui.terminal import format_output, refresh_once, render_maze, write_output


class TerminalTests(unittest.TestCase):
    def test_render_marks_entry_exit_and_path(self):
        screen = render_maze([[15, 15]], (0, 0), (1, 0),
                             [(0, 0), (1, 0)], color=False)

        self.assertIn("E", screen)
        self.assertIn("X", screen)
        self.assertIn("+---+---+", screen)

    def test_format_output_contains_project_values(self):
        output = format_output([[15]], (0, 0), (0, 0), "")

        self.assertEqual(output, "F\n0,0\n0,0\n\n")

    def test_write_output_creates_file(self):
        with TemporaryDirectory() as directory:
            filename = Path(directory) / "maze.txt"
            write_output(str(filename), [[15]], (0, 0), (0, 0))

            self.assertEqual(filename.read_text(encoding="utf-8"),
                             "F\n0,0\n0,0\n\n")

    def test_refresh_uses_factory(self):
        calls = []
        screen = refresh_once(lambda: calls.append(True) or [[15]], (0, 0), (0, 0))

        self.assertEqual(calls, [True])
        self.assertIn("\033[2J", screen)

    def test_parser_rejects_outside_exit(self):
        config = "WIDTH=1\nHEIGHT=1\nENTRY=0,0\nEXIT=1,0\n"
        config += "OUTPUT_FILE=maze.txt\nPERFECT=True\n"

        with self.assertRaisesRegex(ValueError, "EXIT is outside"):
            parse_config(StringIO(config))


if __name__ == "__main__":
    unittest.main()
