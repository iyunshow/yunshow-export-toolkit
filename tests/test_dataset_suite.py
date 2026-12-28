import json
import unittest
from pathlib import Path

from scripts.query_benchmark import format_output, load_benchmark, query_section
from scripts.verify_dataset import verify_all


class TestDatasetSuite(unittest.TestCase):
    def test_full_dataset_integrity(self) -> None:
        errors = verify_all()
        self.assertEqual(errors, [], f"Integrity errors found: {errors}")

    def test_multilingual_queries_all_sections(self) -> None:
        data = load_benchmark()
        for lang in ("en", "zh", "de", "es"):
            for section in ("summary", "regions", "verticals", "modes", "certs", "countries"):
                rows = query_section(data, section, lang=lang, top=5)
                self.assertTrue(len(rows) > 0, f"Empty output for {section}/{lang}")
                for fmt in ("table", "markdown", "json", "csv"):
                    rendered = format_output(rows, fmt=fmt, lang=lang)
                    self.assertTrue(len(rendered) > 10)
                    if fmt == "json":
                        parsed = json.loads(rendered)
                        self.assertEqual(len(parsed), len(rows))

    def test_dach_countries_present_and_accurate(self) -> None:
        data = load_benchmark()
        countries = {c["iso2"]: c["count"] for c in data["top_countries"]}
        self.assertEqual(countries["DE"], 38)
        self.assertEqual(countries["CH"], 31)
        self.assertEqual(countries["AT"], 13)
        self.assertEqual(countries["DE"] + countries["CH"] + countries["AT"], 82)

    def test_filter_case_insensitive_multilingual(self) -> None:
        data = load_benchmark()
        rows = query_section(data, "regions", lang="de", contains="europe")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["label"], "Europa")
        self.assertEqual(rows[0]["count"], 307)

    def test_invalid_top_raises_value_error(self) -> None:
        data = load_benchmark()
        with self.assertRaises(ValueError):
            query_section(data, "regions", lang="en", top=0)
        with self.assertRaises(ValueError):
            query_section(data, "regions", lang="en", top=-3)

    def test_workbooks_exist_for_all_four_languages(self) -> None:
        root = Path(__file__).resolve().parent.parent
        for name in (
            "templates/询盘检查清单-云秀互动.xlsx",
            "templates/rfq-handover-checklist-en.xlsx",
            "templates/rfq-handover-checklist-de.xlsx",
            "templates/rfq-handover-checklist-es.xlsx",
        ):
            self.assertTrue((root / name).is_file(), f"Missing workbook: {name}")


if __name__ == "__main__":
    unittest.main()
