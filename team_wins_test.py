# File: team_wins_test.py

import unittest
import ast
import team_wins
import tud_test_base as tud


class TestTeamWins(unittest.TestCase):

    #################################################
    # Helpers
    #################################################

    def run_program(self, inputs):

        tud.set_keyboard_input(inputs)

        team_wins.main()

        return tud.get_display_output()

    #################################################
    # Structure
    #################################################

    def test_main_exists(self):

        self.assertTrue(
            hasattr(team_wins, "main"),
            "Program must define main()."
        )

    #################################################
    # Assignment Examples
    #################################################

    def test_small_file_missing_extension(self):

        output = self.run_program([
            "cfb05_s_e"
        ])

        self.assertEqual(
            output[-1],
            "cfb05_s_e does not exist. Ending program."
        )

    def test_team_not_found_texas_small(self):

        output = self.run_program([
            "cfb05_s_e.txt",
            "Texas"
        ])

        self.assertEqual(
            output[-1],
            "Texas did not appear in any games."
        )

    def test_team_not_found_missouri(self):

        output = self.run_program([
            "cfb05_s_e.txt",
            "Missouri"
        ])

        self.assertEqual(
            output[-1],
            "Missouri did not appear in any games."
        )

    def test_c_missouri(self):

        output = self.run_program([
            "cfb05_s_e.txt",
            "C Missouri"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 1",
                "losses: 0",
                "win percentage: 100.0"
            ]
        )

    def test_concord(self):

        output = self.run_program([
            "cfb05_s_e.txt",
            "Concord"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 0",
                "losses: 1",
                "win percentage:  0.0"
            ]
        )

    def test_texas(self):

        output = self.run_program([
            "cfb05_e.txt",
            "Texas"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 10",
                "losses: 0",
                "win percentage: 100.0"
            ]
        )

    def test_w_texas_am(self):

        output = self.run_program([
            "cfb05_e.txt",
            "W Texas A&M"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 10",
                "losses: 2",
                "win percentage: 83.3"
            ]
        )

    def test_e_new_mexico(self):

        output = self.run_program([
            "cfb05_e.txt",
            "E New Mexico"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 5",
                "losses: 5",
                "win percentage: 50.0"
            ]
        )

    def test_stanford(self):

        output = self.run_program([
            "cfb05_e.txt",
            "Stanford"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 5",
                "losses: 6",
                "win percentage: 45.5"
            ]
        )

    def test_bad_path(self):

        output = self.run_program([
            r"data\wbb12_e.txt"
        ])

        self.assertEqual(
            output[-1],
            r"data\wbb12_e.txt does not exist. Ending program."
        )

    def test_texas_wbb(self):

        output = self.run_program([
            "wbb12_e.txt",
            "Texas"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 16",
                "losses: 12",
                "win percentage: 57.1"
            ]
        )

    def test_loyola(self):

        output = self.run_program([
            "wbb12_e.txt",
            "Loyola-Chicago"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 11",
                "losses: 15",
                "win percentage: 42.3"
            ]
        )

    def test_connecticut(self):

        output = self.run_program([
            "wbb12_e.txt",
            "Connecticut"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 28",
                "losses: 4",
                "win percentage: 87.5"
            ]
        )

    def test_cardinals_lowercase(self):

        output = self.run_program([
            "mlb12_e.txt",
            "cardinals"
        ])

        self.assertEqual(
            output[-1],
            "cardinals did not appear in any games."
        )

    def test_cardinals(self):

        output = self.run_program([
            "mlb12_e.txt",
            "Cardinals"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 95",
                "losses: 80",
                "win percentage: 54.3"
            ]
        )

    def test_royals(self):

        output = self.run_program([
            "mlb12_e.txt",
            "Royals"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 72",
                "losses: 90",
                "win percentage: 44.4"
            ]
        )

    def test_rangers(self):

        output = self.run_program([
            "mlb12_e.txt",
            "Rangers"
        ])

        self.assertEqual(
            output[-3:],
            [
                "wins: 93",
                "losses: 70",
                "win percentage: 57.1"
            ]
        )

    #################################################
    # Restrictions
    #################################################

    def test_no_globals(self):

        with open("team_wins.py") as f:
            tree = ast.parse(f.read())

        globals_found = []

        for node in tree.body:

            if isinstance(node, ast.Assign):
                globals_found.append(node)

        self.assertEqual(
            len(globals_found),
            0,
            "Global variables are not allowed."
        )

    def test_no_lists(self):

        with open("team_wins.py") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):

            self.assertFalse(
                isinstance(node, ast.List),
                "Lists are not allowed."
            )

    def test_no_dictionaries(self):

        with open("team_wins.py") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):

            self.assertFalse(
                isinstance(node, ast.Dict),
                "Dictionaries are not allowed."
            )

    def test_no_sets(self):

        with open("team_wins.py") as f:
            tree = ast.parse(f.read())

        for node in ast.walk(tree):

            self.assertFalse(
                isinstance(node, ast.Set),
                "Sets are not allowed."
            )

    #################################################
    # os.path.isfile Required
    #################################################

    def test_isfile_used(self):

        with open("team_wins.py") as f:
            code = f.read()

        self.assertIn(
            "os.path.isfile",
            code,
            "Assignment requires os.path.isfile()."
        )

    #################################################
    # Documentation
    #################################################

    def test_header_exists(self):

        with open("team_wins.py") as f:
            code = f.read()

        required = [
            "# File:",
            "# Description:",
            "# Assignment Number:",
            "# Name:",
            "# Email:",
            "# Grader:"
        ]

        for item in required:

            self.assertIn(item, code)

    #################################################
    # Readability
    #################################################

    def test_variable_names(self):

        with open("team_wins.py") as f:
            tree = ast.parse(f.read())

        bad_names = []

        for node in ast.walk(tree):

            if isinstance(node, ast.Assign):

                for target in node.targets:

                    if isinstance(target, ast.Name):

                        if len(target.id) == 1:
                            bad_names.append(target.id)

        self.assertLessEqual(
            len(bad_names),
            2,
            f"Too many single-letter variables: {bad_names}"
        )

    #################################################
    # Function Length
    #################################################

    def test_function_lengths(self):

        with open("team_wins.py") as f:
            lines = f.readlines()

        tree = ast.parse("".join(lines))

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef):

                executable = 0

                for line in lines[
                    node.lineno - 1:
                    node.end_lineno
                ]:

                    stripped = line.strip()

                    if stripped == "":
                        continue

                    if stripped.startswith("#"):
                        continue

                    if stripped.startswith('"""'):
                        continue

                    executable += 1

                self.assertLessEqual(
                    executable,
                    25,
                    f"{node.name} exceeds 25-line limit."
                )


if __name__ == "__main__":
    unittest.main()