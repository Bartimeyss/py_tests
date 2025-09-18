import pytest
from findpref import bruteForce, dictFind


def parse_output(out: str):
    parts = out.strip().split()
    if len(parts) == 1:
        parts += ["", "", ""]
    elif len(parts) == 2:
        parts += ["", ""]
    elif len(parts) == 3:
        parts += [""]
    elif len(parts) > 4:
        parts = parts[:3] + [" ".join(parts[3:])]
    maxLen = int(parts[0])
    return maxLen, parts[1], parts[2], parts[3]


def run_and_capture(func, words, capsys):
    func(words)
    out = capsys.readouterr().out
    return parse_output(out)


def test_no_overlap_all_disjoint(capsys):
    words = ["aaa", "bbb", "ccc"]
    m1 = run_and_capture(bruteForce, words, capsys)
    assert m1 == (0, "", "", "")
    m2 = run_and_capture(dictFind, words, capsys)
    assert m2 == m1


def test_single_word_input(capsys):
    words = ["alone"]
    m1 = run_and_capture(bruteForce, words, capsys)
    assert m1 == (0, "", "", "")
    m2 = run_and_capture(dictFind, words, capsys)
    assert m2 == m1


def test_self_pair_not_allowed(capsys):
    words = ["aaaa", "aa", "baaab"]
    m1 = run_and_capture(bruteForce, words, capsys)
    m2 = run_and_capture(dictFind, words, capsys)
    assert m2 == m1
    _, w1, w2, _ = m1
    assert w1 != "" and w2 != "" and w1 != w2


def test_suffix_echoed_correctly(capsys):
    words = ["xxabc", "abcYY", "abZ"]
    m1 = run_and_capture(bruteForce, words, capsys)
    assert m1 == (3, "xxabc", "abcYY", "abc")
    m2 = run_and_capture(dictFind, words, capsys)
    assert m2 == m1


@pytest.mark.parametrize(
    "words",
    [
        ["ab", "b", "ba", "aba"],
        ["cab", "abx", "cad", "adq", "zzz"],
        ["k", "kk", "kkk", "kkkk"],
        ["prefix", "suf", "fix", "pre"],
        ["endSTART", "STARTmid", "midEND", "nope"],
        ["a", "b", "c", "d", "e"],
        ["abcabc", "bc", "cabc", "xabc"],
    ],
)
def test_fast_matches_bruteforce(words, capsys):
    assert run_and_capture(dictFind, words, capsys) == run_and_capture(bruteForce, words, capsys)
