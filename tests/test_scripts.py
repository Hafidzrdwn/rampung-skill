"""Offline checks for papers.py and citecheck.py. Run: python -m unittest discover tests"""
import contextlib
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parents[1] / "skills" / "rampung" / "scripts"))
import citecheck  # noqa: E402
import papers  # noqa: E402


def cite(text, name="draft.md", bib=None):
    """Run citecheck on a text. Returns (exit code, output)."""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder, name)
        path.write_text(text, encoding="utf-8")
        argv = ["citecheck.py", str(path)]
        if bib is not None:
            Path(folder, "refs.bib").write_text(bib, encoding="utf-8")
            argv += ["--bib", str(Path(folder, "refs.bib"))]
        return run(argv)


def run(argv):
    out = io.StringIO()
    with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
        try:
            citecheck.main()
        except SystemExit as stop:
            return stop.code, out.getvalue()


class AuthorYear(unittest.TestCase):
    good = """Sampah naik (Sari & Putra, 2021). Menurut Wibowo dkk. (2020), dampaknya luas.
Badan Pusat Statistik (2023) mencatat hal sama (Lee et al., 2019; Sari & Putra, 2021).

## Daftar Pustaka

Badan Pusat Statistik. (2023). Statistik lingkungan hidup. BPS.

Lee, J., Kim, S., & Park, H. (2019). Waste in cities. Journal of Waste, 3(2), 1-9.

Sari, D., & Putra, A. (2021). Sampah kota. Jurnal Lingkungan, 4(1), 10-20.

Wibowo, B., Hadi, C., & Utami, E. (2020). Dampak sampah. Jurnal Kota, 2(1), 5-9.
"""

    def test_all_match(self):
        code, out = cite(self.good)
        self.assertEqual(code, 0, out)

    def test_missing_and_unused(self):
        code, out = cite(self.good.replace("(Lee et al., 2019; Sari & Putra, 2021)", "(Hidayat, 2018)"))
        self.assertEqual(code, 1)
        self.assertIn("(Hidayat, 2018)", out)
        self.assertIn("Lee, J.", out)

    def test_wrong_year_is_caught(self):
        code, out = cite(self.good.replace("Wibowo dkk. (2020)", "Wibowo dkk. (2012)"))
        self.assertEqual(code, 1)
        self.assertIn("2012", out)

    def test_and_in_two_languages_is_one_citation(self):
        self.assertEqual(len(citecheck.names_in("Sari dan Putra (2021) benar (Sari & Putra, 2021).")), 1)

    def test_dates_are_not_citations(self):
        self.assertEqual(citecheck.names_in("Data diambil (Januari 2020) dan pada tahun (2021). Versi (2.0, 2022)."), [])

    def test_entries_line_by_line(self):
        text = "Satu (Adi, 2020). Dua (Budi, 2021).\n\nReferences\nAdi, A. (2020). Satu. X.\nBudi, B. (2021). Dua. Y.\n"
        self.assertEqual(cite(text)[0], 0)

    def test_duplicate(self):
        entry = "Sari, D., & Putra, A. (2021). Sampah kota. Jurnal Lingkungan, 4(1), 10-20.\n"
        self.assertIn("look the same", cite(self.good + "\n" + entry)[1])


class Numeric(unittest.TestCase):
    listed = "\n\nReferences\n\n[1] A. One, 2020.\n\n[2] B. Two, 2021.\n\n[3] C. Three, 2022.\n"

    def test_ranges(self):
        self.assertEqual(citecheck.numbers_in("a [1], b [2, 4-6], c [1]-[3], d [7, p. 12], link [8](http://x)"),
                         [1, 2, 4, 5, 6, 1, 2, 3, 7])

    def test_match(self):
        self.assertEqual(cite("First [1], then [2], [3]." + self.listed)[0], 0)

    def test_missing_unused_and_order(self):
        code, out = cite("First [2], then [1] and [5]." + self.listed)
        self.assertEqual(code, 1)
        self.assertIn("- [5]", out)
        self.assertIn("[3] [3] C. Three", out)
        self.assertIn("not appear in order", out)

    def test_word_file_with_automatic_numbers(self):
        rows = ["Bab 1 [1] dan [2].", "DAFTAR PUSTAKA", "A. Satu, 2020.", "B. Dua, 2021.", "C. Tiga, 2022.", "LAMPIRAN", "Tabel [9]"]
        body = "".join(f"<w:p><w:r><w:t>{r}</w:t></w:r></w:p>" for r in rows)
        xml = f'<w:document xmlns:w="{citecheck.WORD[1:-1]}"><w:body>{body}</w:body></w:document>'
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "a.docx")
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("word/document.xml", xml)
            code, out = run(["citecheck.py", str(path)])
        self.assertEqual(code, 1)
        self.assertIn("[3] C. Tiga", out)


class Keys(unittest.TestCase):
    bib = "@article{a1,\n title={X}}\n@book{b2, title={Y}}\n"

    def test_latex(self):
        code, out = cite(r"See \citep[p.~3]{a1} and \textcite{b2,c3}. % \cite{old}", "p.tex", self.bib)
        self.assertEqual(code, 1)
        self.assertIn("- c3", out)
        self.assertNotIn("old", out)

    def test_pandoc(self):
        self.assertEqual(cite("Text [@a1; @b2, p. 3]. Mail me@site.com", bib=self.bib)[0], 0)


class NothingFound(unittest.TestCase):
    def test_no_list(self):
        self.assertEqual(cite("Only text (Adi, 2020).")[0], 2)


class Papers(unittest.TestCase):
    item = papers.record(doi="10.1/x", title="Waste in Cities: A Review", authors=[("Lee", "Jin"), ("Kim", "S")], year=2019,
                         type="journal-article", venue="Waste & Us", pages="1-9")

    def test_ids(self):
        for text, want in {"https://doi.org/10.1073/PNAS.1.": "10.1073/pnas.1", "arXiv:2604.03136v6": "10.48550/arxiv.2604.03136",
                           "https://arxiv.org/abs/2604.03136": "10.48550/arxiv.2604.03136", "2604.03136": "10.48550/arxiv.2604.03136",
                           "10.48550/arXiv.2604.03136": "10.48550/arxiv.2604.03136", "10.1234/2604.03136": "10.1234/2604.03136",
                           "hello": None}.items():
            self.assertEqual(papers.bare_id(text), want, text)

    def test_compare(self):
        good = {"title": "Waste in cities", "author": "Lee, Jin and Kim, S", "year": "2019"}
        self.assertEqual(papers.compare({**good, "title": "Waste in cities: a review"}, self.item), [])
        self.assertIn("title", papers.compare({**good, "title": "Water in villages and towns"}, self.item)[0])
        self.assertIn("year", papers.compare({**good, "title": self.item["title"], "year": "2012"}, self.item)[0])
        self.assertIn("author", papers.compare({**good, "title": self.item["title"], "author": "Park, H"}, self.item)[0])

    def test_unknown_doi_is_a_problem_and_silence_is_not(self):
        with mock.patch.object(papers, "fetch_json", return_value=None):
            self.assertEqual(papers.check_one({"doi": "10.1234/none"})[1], "problem")
        with mock.patch.object(papers, "fetch_json", side_effect=papers.Unreachable("down")):
            self.assertEqual(papers.check_one({"doi": "10.1234/none"})[1], "unknown")

    def test_dead_service_is_left_alone(self):
        calls = []

        def dead(*_, **__):
            calls.append(1)
            raise OSError("no connection")

        with mock.patch.object(papers.urllib.request, "urlopen", dead), mock.patch.object(papers.time, "sleep"):
            for _ in range(10):
                with self.assertRaises(papers.Unreachable):
                    papers.fetch("https://dead.example/x")
        self.assertEqual(len(calls), 6)

    def test_slow_drip_is_cut(self):
        drip = mock.Mock(read1=mock.Mock(return_value=b"x"))
        with self.assertRaises(TimeoutError):
            papers.read_all(drip, None, 0.05)

    def test_typed_reference(self):
        good = "Lee, J., & Kim, S. (2019). Waste in cities: A review. Waste & Us, 1-9. https://doi.org/10.1/2012"
        self.assertEqual(papers.compare_entry(good, self.item), [])
        self.assertEqual(papers.compare_entry(good.replace(": A review", ""), self.item), [])
        wrong = papers.compare_entry("Park, H. (2011). Water in villages. X.", self.item)
        self.assertEqual([w.split()[0] for w in wrong], ["title", "year", "first"])

    def test_retraction(self):
        self.assertIn("RETRACTED in 2010", papers.warnings({**self.item, "notices": [("retraction", "10.1/r", 2010)]})[0])
        self.assertEqual(papers.warnings({**self.item, "notices": [("correction", "10.1/c", 2010)]}), [])

    def test_bib_round_trip(self):
        entry = papers.bib_entries(papers.as_bib(self.item, "lee2019waste") + '@misc{q, title = "Quoted, here", year = 2020}')
        self.assertEqual(entry[0]["title"], "Waste in Cities: A Review")
        self.assertEqual(entry[0]["author"], "Lee, Jin and Kim, S")
        self.assertEqual((entry[1]["title"], entry[1]["year"]), ("Quoted, here", "2020"))

    def test_merge_and_name(self):
        twin = papers.record(title="Waste in cities, a review", pdf="https://x/y.pdf", places=["OpenAlex"])
        found = papers.merge([[{**self.item, "places": ["Crossref"]}], [twin]])
        self.assertEqual((len(found), found[0]["places"], found[0]["pdf"]), (1, ["Crossref", "OpenAlex"], "https://x/y.pdf"))
        self.assertEqual(papers.file_name(self.item), "lee-2019-waste-in-cities-a-review.pdf")


if __name__ == "__main__":
    unittest.main()
