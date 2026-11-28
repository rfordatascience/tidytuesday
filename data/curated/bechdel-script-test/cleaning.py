"""Build one row per screenplay from Bechdel Script Test's per-film analyses.

Source: https://github.com/JoeKarlsson/bechdel-test (MIT), the data/films/*.json
files, pinned to one commit so the numbers match the published article. Each
file is the parser's analysis of one screenplay.

Kept: the parser's Bechdel verdict, dialogue counts by the gender the parser
gave each speaking character, and bechdeltest.com readers' ratings (CC BY-NC
3.0, https://bechdeltest.com/) where the site has rated the film. For the 2,112
films whose English subtitles line up with the script (data/screen/*.json,
method in docs/page-vs-screen/METHODS.md), how much of the script was said on
screen and the Bechdel verdict scored again on what was said.

Left out on purpose:
- All script and subtitle text. The JSON holds a few quoted lines per film (the first and
  last line, passing exchanges); the screenplays belong to their writers.
- Character names, cast, crew, director and writer credits, genres, budgets,
  posters and plots, which come from TMDB and OMDb under terms that don't allow
  redistribution.
- IMDb, Metacritic and Rotten Tomatoes ratings, for the same reason.

Python dependencies: pandas, requests.
Install with: pip install pandas requests
"""

from __future__ import annotations

import json
import tarfile

import pandas as pd
import requests

COMMIT = "b999ccf86a3b459f73db07c505fbc65e10091ec0"
ARCHIVE_URL = f"https://codeload.github.com/JoeKarlsson/bechdel-test/tar.gz/{COMMIT}"
FILMS_DIR = f"bechdel-test-{COMMIT}/data/films/"
SCREEN_DIR = f"bechdel-test-{COMMIT}/data/screen/"
GENDER_LABELS = {"w": "woman", "m": "man"}


def read_analysis_files() -> tuple[list[dict], dict[str, dict]]:
    """Stream the repository archive: every data/films/*.json, and data/screen/*.json by film _id."""
    films, screens = [], {}
    with requests.get(ARCHIVE_URL, stream=True, timeout=300) as response:
        response.raise_for_status()
        response.raw.decode_content = True
        with tarfile.open(fileobj=response.raw, mode="r|gz") as archive:
            for member in archive:
                if not (member.isfile() and member.name.endswith(".json")):
                    continue
                if member.name.startswith(FILMS_DIR):
                    films.append(json.load(archive.extractfile(member)))
                elif member.name.startswith(SCREEN_DIR):
                    screen = json.load(archive.extractfile(member))
                    # Skip films whose subtitles match the script no better than chance.
                    if "excluded" not in screen:
                        screens[screen["_id"]] = screen
    return films, screens


def share(part: int, other: int) -> float | None:
    """part / (part + other), or None when both are zero."""
    total = part + other
    return round(part / total, 4) if total else None


def kept_share(counts: dict) -> float | None:
    """Share of a speaker group's script lines said word for word on screen."""
    return round(counts["kept"] / counts["lines"], 4) if counts["lines"] else None


def screen_columns(screen: dict | None) -> dict:
    """Script-vs-subtitle measures, all None for films without usable subtitles."""
    if screen is None:
        return dict.fromkeys(SCREEN_COLUMNS)
    return {
        "screen_matched": True,
        "script_words_kept": round(screen["words"]["kept"] / screen["words"]["page"], 4),
        "women_lines_kept": kept_share(screen["byGender"]["w"]),
        "men_lines_kept": kept_share(screen["byGender"]["m"]),
        "screen_score_strict": screen["bechdel"]["strict"]["score"],
        "screen_score_lenient": screen["bechdel"]["lenient"]["score"],
        "screen_verdict_change": screen["bechdel"]["change"],
        "screen_passing_seconds": (screen.get("passingConversations") or {}).get("seconds"),
        "runtime_minutes": round(screen["runtimeSeconds"] / 60, 1),
    }


SCREEN_COLUMNS = [
    "screen_matched", "script_words_kept", "women_lines_kept", "men_lines_kept",
    "screen_score_strict", "screen_score_lenient", "screen_verdict_change",
    "screen_passing_seconds", "runtime_minutes",
]


def film_row(film: dict, screen: dict | None) -> dict:
    results = film["bechdelResults"]
    script = film["script"]
    measures = script["measures"]
    words = measures["words"]
    speakers = script["speakers"]  # sorted by lines spoken, most first
    speaker_genders = [speaker["gender"] for speaker in speakers]
    readers = film.get("bechdelData") or {}
    women_speakers = speaker_genders.count("w")
    men_speakers = speaker_genders.count("m")
    return {
        "title": film["title"],
        "year": film["year"],
        "imdb_id": film["idIMDB"],
        "parser_score": results["bechdelScore"],
        "parser_pass": results["pass"],
        "bechdeltest_id": readers.get("id"),
        "bechdeltest_rating": readers.get("rating"),
        "bechdeltest_dubious": bool(readers["dubious"]) if "dubious" in readers else None,
        "dialogue_lines": script["dialogueLines"],
        "lines_women": results["totalLinesFemaleDialogue"],
        "lines_men": results["totalLinesMaleDialogue"],
        "words_women": words["w"],
        "words_men": words["m"],
        "words_unknown": words["unknown"],
        "women_word_share": share(words["w"], words["m"]),
        "speakers_women": women_speakers,
        "speakers_men": men_speakers,
        "speakers_unknown": len(speakers) - women_speakers - men_speakers,
        "women_speaker_share": share(women_speakers, men_speakers),
        "top_speaker_gender": GENDER_LABELS.get(speaker_genders[0]) if speakers else None,
        "women_conversations": measures["womenConversations"],
        "men_conversations": measures["menConversations"],
        "reverse_score": measures["reverseScore"],
        "first_woman_line": measures["firstWomanLine"],
        "longest_without_woman": measures["longestWithoutWoman"],
        "early_draft": "earlyDraft" in script,
        **screen_columns(screen),
    }


films, screens = read_analysis_files()
bechdel_screenplays = (
    pd.DataFrame([film_row(film, screens.get(film["_id"])) for film in films])
    .astype(
        {
            "bechdeltest_id": "Int64",
            "bechdeltest_rating": "Int64",
            "bechdeltest_dubious": "boolean",
            "first_woman_line": "Int64",
            "screen_matched": "boolean",
            "screen_score_strict": "Int64",
            "screen_score_lenient": "Int64",
        }
    )
    .sort_values(["year", "title", "imdb_id"])
    .reset_index(drop=True)
)

assert len(bechdel_screenplays) == 3711
assert bechdel_screenplays["screen_matched"].sum() == len(screens) == 2112
bechdel_screenplays["screen_matched"] = bechdel_screenplays["screen_matched"].fillna(False)
assert bechdel_screenplays["imdb_id"].is_unique
assert (bechdel_screenplays["parser_pass"] == (bechdel_screenplays["parser_score"] == 3)).all()

if __name__ == "__main__":
    # Write logicals as TRUE/FALSE so readr::read_csv() reads them as logical.
    logical_columns = ["parser_pass", "bechdeltest_dubious", "early_draft", "screen_matched"]
    bechdel_screenplays.astype({column: "string" for column in logical_columns}).replace(
        {"True": "TRUE", "False": "FALSE"}
    ).to_csv("bechdel_screenplays.csv", index=False, na_rep="NA", float_format="%.15g", lineterminator="\n")
