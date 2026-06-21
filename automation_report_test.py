# File: automation_report_test.py

import unittest
import ast
import os
import shutil
import time
import datetime

import automation_report
import tud_test_base as tud


class TestAutomationReport(unittest.TestCase):

    #################################################
    # Setup
    #################################################

    def setUp(self):

        self.test_directory = "sample_data"

        if os.path.exists(self.test_directory):
            shutil.rmtree(self.test_directory)

        os.mkdir(self.test_directory)

        self.create_file(
            "notes.txt",
            "Meeting Notes",
            "2025-01-01 08:00:00"
        )

        self.create_file(
            "report.txt",
            "Monthly Report",
            "2025-02-01 10:00:00"
        )

        self.create_file(
            "readme.txt",
            "Assignment 9",
            "2025-03-01 12:00:00"
        )

        self.create_file(
            "script.py",
            "print('Hello')",
            "2025-04-01 09:00:00"
        )

        self.create_file(
            "automation.py",
            "print('Automation')",
            "2025-05-01 11:00:00"
        )

        self.create_file(
            "grades.csv",
            "Student,Grade",
            "2025-06-01 14:00:00"
        )

        self.create_file(
            "inventory.csv",
            "Item,Quantity",
            "2025-07-01 15:00:00"
        )

        self.create_file(
            "employees.csv",
            "Employee,Department",
            "2025-08-01 16:00:00"
        )

        self.create_file(
            "backup.zip",
            "",
            "2025-09-01 17:00:00"
        )

        self.create_file(
            "image.jpg",
            "",
            "2025-10-01 18:00:00"
        )

        if os.path.exists("automation_report.txt"):
            os.remove("automation_report.txt")

    #################################################
    # Helpers
    #################################################

    def create_file(
        self,
        filename,
        content,
        modified_date
    ):

        file_path = os.path.join(
            self.test_directory,
            filename
        )

        with open(
            file_path,
            "w"
        ) as file_handle:

            file_handle.write(
                content
            )

        timestamp = time.mktime(
            datetime.datetime.strptime(
                modified_date,
                "%Y-%m-%d %H:%M:%S"
            ).timetuple()
        )

        os.utime(
            file_path,
            (timestamp, timestamp)
        )

    def run_program(
        self,
        inputs
    ):

        tud.set_keyboard_input(
            inputs
        )

        automation_report.main()

        return tud.get_display_output()

    #################################################
    # Program Execution
    #################################################

    def test_program_runs(self):

        output = self.run_program([
            self.test_directory
        ])

        self.assertGreater(
            len(output),
            0
        )

    #################################################
    # Invalid Directory
    #################################################

    def test_invalid_directory(self):

        output = self.run_program([
            "bad_directory"
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Directory does not exist",
            joined
        )

    #################################################
    # Report Created
    #################################################

    def test_report_created(self):

        self.run_program([
            self.test_directory
        ])

        self.assertTrue(
            os.path.isfile(
                "automation_report.txt"
            )
        )

    #################################################
    # Counts
    #################################################

    def test_total_file_count(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Total Files: 10",
            joined
        )

    def test_text_file_count(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Text Files: 3",
            joined
        )

    def test_python_file_count(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Python Files: 2",
            joined
        )

    def test_csv_file_count(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "CSV Files: 3",
            joined
        )

    def test_other_file_count(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Other Files: 2",
            joined
        )

    #################################################
    # Oldest/Newest
    #################################################

    def test_oldest_file(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Oldest File: notes.txt",
            joined
        )

    def test_newest_file(self):

        output = self.run_program([
            self.test_directory
        ])

        joined = "\n".join(output)

        self.assertIn(
            "Newest File: image.jpg",
            joined
        )

    #################################################
    # Report Contents
    #################################################

    def test_report_contents(self):

        self.run_program([
            self.test_directory
        ])

        with open(
            "automation_report.txt"
        ) as report_file:

            report = report_file.read()

        self.assertIn(
            "AUTOMATION REPORT",
            report
        )

        self.assertIn(
            "Total Files",
            report
        )

        self.assertIn(
            "Oldest File",
            report
        )

        self.assertIn(
            "Newest File",
            report
        )

    #################################################
    # Imports
    #################################################

    def test_os_import(self):

        with open(
            "automation_report.py"
        ) as source_file:

            code = source_file.read()

        self.assertIn(
            "import os",
            code
        )

    def test_datetime_import(self):

        with open(
            "automation_report.py"
        ) as source_file:

            code = source_file.read()

        self.assertIn(
            "import datetime",
            code
        )

    #################################################
    # Exception Handling
    #################################################

    def test_try_except_used(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        found_try = False

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.Try
            ):
                found_try = True

        self.assertTrue(
            found_try,
            "Program must use try/except."
        )

    #################################################
    # Function Count
    #################################################

    def test_function_count(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        function_count = 0

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.FunctionDef
            ):
                function_count += 1

        self.assertGreaterEqual(
            function_count,
            5,
            "Expected at least 5 functions."
        )

    #################################################
    # Function Names
    #################################################

    def test_no_placeholder_function_names(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        forbidden = {

            "function_one",
            "function_two",
            "function_three",
            "function_four",
            "example_function",
            "my_function",
            "func1",
            "func2"
        }

        found = []

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.FunctionDef
            ):

                if node.name in forbidden:
                    found.append(
                        node.name
                    )

        self.assertEqual(
            len(found),
            0,
            f"Replace placeholder names: {found}"
        )

    def test_function_names_descriptive(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        short_names = []

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.FunctionDef
            ):

                if node.name == "main":
                    continue

                if len(node.name) < 5:
                    short_names.append(
                        node.name
                    )

        self.assertEqual(
            len(short_names),
            0,
            f"Function names not descriptive: {short_names}"
        )

    #################################################
    # Globals
    #################################################

    def test_no_globals(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        globals_found = []

        for node in tree.body:

            if isinstance(
                node,
                ast.Assign
            ):
                globals_found.append(
                    node
                )

        self.assertEqual(
            len(globals_found),
            0,
            "Global variables are not allowed."
        )

    #################################################
    # Documentation
    #################################################

    def test_header_exists(self):

        with open(
            "automation_report.py"
        ) as source_file:

            code = source_file.read()

        required = [

            "# File:",
            "# Description:",
            "# Assignment Number:",
            "# Name:",
            "# Email:",
            "# Grader:"
        ]

        for item in required:

            self.assertIn(
                item,
                code
            )

    #################################################
    # Variable Names
    #################################################

    def test_meaningful_variable_names(self):

        with open(
            "automation_report.py"
        ) as source_file:

            tree = ast.parse(
                source_file.read()
            )

        short_names = []

        descriptive_count = 0

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.Assign
            ):

                for target in node.targets:

                    if isinstance(
                        target,
                        ast.Name
                    ):

                        variable_name = target.id

                        if len(variable_name) == 1:
                            short_names.append(
                                variable_name
                            )

                        if len(variable_name) >= 5:
                            descriptive_count += 1

        self.assertLessEqual(
            len(short_names),
            2
        )

        self.assertGreaterEqual(
            descriptive_count,
            3
        )

    #################################################
    # Function Length
    #################################################

    def test_function_lengths(self):

        with open(
            "automation_report.py"
        ) as source_file:

            lines = source_file.readlines()

        tree = ast.parse(
            "".join(lines)
        )

        for node in ast.walk(tree):

            if isinstance(
                node,
                ast.FunctionDef
            ):

                executable_lines = 0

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

                    if stripped.startswith("'''"):
                        continue

                    executable_lines += 1

                self.assertLessEqual(
                    executable_lines,
                    25,
                    f"{node.name} exceeds 25 executable lines."
                )


if __name__ == "__main__":
    unittest.main()