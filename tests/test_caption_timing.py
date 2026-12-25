import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from caption_timing import split_phrases, time_phrases


def test_split_and_time():
    phrases = split_phrases("Hook line here. Second beat! Third?")
    assert phrases == ["Hook line here.", "Second beat!", "Third?"]
    timed = time_phrases(phrases, 12.0)
    assert timed[0][0] == 0.0
    assert abs(timed[-1][1] - 12.0) < 0.01
    assert all(end > start for start, end, _ in timed)


if __name__ == "__main__":
    test_split_and_time()
    print("ok")
