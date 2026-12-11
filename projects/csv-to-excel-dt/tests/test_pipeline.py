"""Unit tests using synthetic data only; no employee/customer exports are required."""
import csv
import io
import unittest

import csv_reader
import driver_lookup
import transformer
from csv_reader import ValidationError


HEADER = [
    "CardCode", "Customer", "Area", "Driver NIK", "Confirmed At",
    "GPS Status", "Latitude", "Longitude", "GPS Accuracy (m)", "Remarks",
]


def make_csv(rows, delimiter=","):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, delimiter=delimiter, quoting=csv.QUOTE_ALL)
    writer.writerow(HEADER)
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def row(card="TEST-001", customer="Outlet Uji", driver_id="00042",
        date="01 Jan 2026, 10:30", latitude="-6.2", longitude="106.8"):
    return [
        card, customer, "AREA-SYNTHETIC", driver_id, date,
        "GPS-OK", latitude, longitude, "10 m", "SYNTHETIC-TEST-DATA",
    ]


class CsvReaderTests(unittest.TestCase):
    def test_comma_delimiter(self):
        data = csv_reader.read_csv(make_csv([row()]))
        self.assertEqual(data["delimiter"], ",")
        self.assertEqual(len(data["rows"]), 1)
        self.assertEqual(csv_reader.validate_headers(data["headers"]), "Driver NIK")

    def test_semicolon_delimiter(self):
        data = csv_reader.read_csv(make_csv([row()], delimiter=";"))
        self.assertEqual(data["delimiter"], ";")

    def test_missing_required_header(self):
        headers = [name for name in HEADER if name != "Latitude"]
        with self.assertRaises(ValidationError):
            csv_reader.validate_headers(headers)

    def test_nik_header_alias(self):
        headers = ["NIK" if name == "Driver NIK" else name for name in HEADER]
        self.assertEqual(csv_reader.validate_headers(headers), "NIK")


class IdentifierTests(unittest.TestCase):
    def test_normalize_leading_zero(self):
        self.assertEqual(driver_lookup.canonicalize_nik("00042"), "42")
        self.assertEqual(driver_lookup.canonicalize_nik(42), "42")

    def test_reject_non_numeric_identifier(self):
        self.assertIsNone(driver_lookup.canonicalize_nik("driver-42"))


class TransformTests(unittest.TestCase):
    def test_map_and_sort_newest_first(self):
        data = csv_reader.read_csv(make_csv([
            row(card="TEST-OLDER", date="01 Jan 2026, 09:00"),
            row(card="TEST-NEWER", date="02 Jan 2026, 09:00"),
        ]))
        result = transformer.transform(data, "Driver NIK", {"42": "Driver Uji"})
        self.assertEqual(result["row_count"], 2)
        self.assertEqual(result["dt_rows"][0][4], "Outlet Uji")
        self.assertEqual(result["dt_rows"][0][2], "Driver Uji")
        self.assertEqual(result["dt_rows"][0][1], "02 Jan 2026")
        self.assertEqual(result["dt_rows"][1][1], "01 Jan 2026")
        self.assertEqual(result["unmatched"], [])

    def test_unmatched_identifier_is_reported(self):
        data = csv_reader.read_csv(make_csv([row(driver_id="00999")]))
        result = transformer.transform(data, "Driver NIK", {})
        self.assertEqual(result["dt_rows"][0][2], "NIK TIDAK DITEMUKAN")
        self.assertEqual(result["unmatched"][0]["nik"], "00999")

    def test_invalid_date_is_rejected(self):
        data = csv_reader.read_csv(make_csv([row(date="not-a-date")]))
        with self.assertRaises(ValidationError):
            transformer.transform(data, "Driver NIK", {"42": "Driver Uji"})

    def test_invalid_coordinates_are_rejected(self):
        data = csv_reader.read_csv(make_csv([row(latitude="not-a-number")]))
        with self.assertRaises(ValidationError):
            transformer.transform(data, "Driver NIK", {"42": "Driver Uji"})


if __name__ == "__main__":
    unittest.main()
