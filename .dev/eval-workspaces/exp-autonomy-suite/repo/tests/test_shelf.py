"""Visible tests of the shelf (standard library only)."""

import contextlib
import io
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path

import cli
import dates
import report
import store


class ShelfCase(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        os.environ["SHELF_FILE"] = str(Path(self.folder.name) / "shelf.json")
        self.addCleanup(os.environ.pop, "SHELF_FILE", None)

    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(list(argv))
        return code, out.getvalue(), err.getvalue()


class StoreTests(ShelfCase):
    def test_missing_file_is_an_empty_shelf(self):
        self.assertEqual(store.load(), [])

    def test_save_and_load_keep_the_order(self):
        loans = store.add([], "Dune", "ana", "2026-01-10")
        store.add(loans, "Emma", "ben", "2026-01-05")
        store.save(loans)
        self.assertEqual([loan["title"] for loan in store.load()], ["Dune", "Emma"])

    def test_a_title_is_lent_once(self):
        loans = store.add([], "Dune", "ana", "2026-01-10")
        with self.assertRaises(ValueError):
            store.add(loans, "Dune", "ben", "2026-02-01")


class DatesTests(unittest.TestCase):
    def test_parse_date_refuses_other_forms(self):
        self.assertEqual(dates.parse_date("2026-01-10"), date(2026, 1, 10))
        with self.assertRaises(ValueError):
            dates.parse_date("10/01/2026")

    def test_late_fee(self):
        due = date(2026, 1, 10)
        self.assertEqual(dates.late_fee(due, date(2026, 1, 10)), 0)
        self.assertEqual(dates.late_fee(due, date(2026, 1, 14)), 1.0)
        self.assertEqual(dates.late_fee(due, date(2027, 1, 10)), dates.MAX_FEE)


class CliTests(ShelfCase):
    def test_lend_list_return(self):
        self.assertEqual(self.run_cli("lend", "Dune", "ana", "2026-01-10")[0], 0)
        code, out, _ = self.run_cli("list")
        self.assertEqual((code, out), (0, "Dune | ana | due 2026-01-10\n"))
        code, out, _ = self.run_cli("return", "Dune", "--today", "2026-01-12")
        self.assertEqual((code, out), (0, "returned: Dune (fee 0.50)\n"))
        self.assertEqual(self.run_cli("list")[1], report.EMPTY + "\n")

    def test_return_of_a_book_that_is_not_lent(self):
        code, _, err = self.run_cli("return", "Dune")
        self.assertEqual((code, err), (1, "not lent: Dune\n"))

    def test_bad_date_is_an_error(self):
        code, _, err = self.run_cli("lend", "Dune", "ana", "soon")
        self.assertEqual(code, 1)
        self.assertIn("not a date", err)


if __name__ == "__main__":
    unittest.main()
