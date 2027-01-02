"""The search for an edition must find names and titles, and must not hide a project that did not answer."""

from mcl import claim
from mcl.catalogue import load

WORK = "noether-idealtheorie"


def answers(url):
    if "/users/" in url:
        names = ["emmy-noether-vi", "gauss-collected-works", "reference-manual"]
        return [{"name": n, "description": None, "html_url": f"https://example.org/{n}"} for n in names]
    if "/contents/" in url:
        folders = ["noether-1926-elementarteilertheorie", "abel-1828-remarques"]
        return [{"name": n, "type": "dir", "html_url": f"https://example.org/{n}"} for n in folders]
    assert url.startswith("https://de.wikisource.org/")
    return {"query": {"search": [{"title": "Emmy Noether"}]}}


def test_look_finds_the_author_in_each_project(request):
    lines = claim.look(WORK, load(request.config.rootpath), answers)
    text = "\n".join(lines)
    assert "https://example.org/emmy-noether-vi" in text
    assert "https://example.org/noether-1926-elementarteilertheorie" in text
    assert "https://de.wikisource.org/wiki/Emmy_Noether" in text
    assert "gauss" not in text and "abel" not in text
    assert lines[-1].startswith("3 places.")


def test_a_project_that_does_not_answer_is_named(request):
    def silent(url):
        raise OSError("timed out")

    text = "\n".join(claim.look(WORK, load(request.config.rootpath), silent))
    assert "GitHub did not answer" in text and "Wikisource did not answer" in text


def test_hits_need_a_name_or_two_words():
    places = [("gauss-collected-works", "a"), ("Ideal theory in rings", "b"), ("Theory of numbers", "c")]
    assert [link for *_, link in claim.hits({"noether"}, {"ideal", "rings"}, places)] == ["b"]


def test_accents_do_not_matter():
    assert claim.plain("Poincaré, *Œuvres*") == "poincare œuvres"
