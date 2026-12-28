|variable               |class     |description                           |
|:----------------------|:---------|:-------------------------------------|
|title                  |character |Film title, e.g. `Avatar`. |
|year                   |double    |Year of release, e.g. `2009`. |
|imdb_id                |character |IMDb ID of the film, e.g. `tt0499549`. Use it to join other film data, including TidyTuesday's 2021-03-09 Bechdel week. |
|parser_score           |double    |The last Bechdel rule the screenplay passes by the parser's reading, 0 to 3, on the same scale as bechdeltest.com: `0` fewer than two named women speak, `1` they speak but never to each other, `2` they talk to each other but every exchange mentions a man, `3` passes. |
|parser_pass            |logical   |`TRUE` when `parser_score` is 3. |
|bechdeltest_id         |double    |The film's ID on bechdeltest.com, e.g. `582`; its page is `https://bechdeltest.com/view/<id>/`. Missing for the 1,397 films bechdeltest.com readers haven't rated. |
|bechdeltest_rating     |double    |bechdeltest.com readers' rating, 0 to 3, on the same scale as `parser_score`. Missing where readers haven't rated the film. Licensed CC BY-NC 3.0 by bechdeltest.com. |
|bechdeltest_dubious    |logical   |`TRUE` when bechdeltest.com readers marked the rating as disputed. Missing where readers haven't rated the film. |
|dialogue_lines         |double    |Lines of dialogue the parser found in the screenplay, e.g. `779`. |
|lines_women            |double    |Lines spoken by characters the parser identified as women. |
|lines_men              |double    |Lines spoken by characters the parser identified as men. |
|words_women            |double    |Words of dialogue spoken by characters identified as women. |
|words_men              |double    |Words of dialogue spoken by characters identified as men. |
|words_unknown          |double    |Words of dialogue spoken by characters the parser couldn't give a gender, such as crowds, voices and minor parts not in the cast list. |
|women_word_share       |double    |`words_women / (words_women + words_men)`, from 0 to 1, e.g. `0.3414`. Words by characters of unknown gender are left out. |
|speakers_women         |double    |Speaking characters identified as women. |
|speakers_men           |double    |Speaking characters identified as men. |
|speakers_unknown       |double    |Speaking characters the parser couldn't give a gender. |
|women_speaker_share    |double    |`speakers_women / (speakers_women + speakers_men)`, from 0 to 1. |
|top_speaker_gender     |character |Gender of the character with the most lines: `woman` or `man`. Missing for the 8 films whose top speaker has no gender. |
|women_conversations    |double    |Exchanges between two named women: runs of consecutive lines in one scene spoken only by named women, at least two of them. |
|men_conversations      |double    |The same count for two named men. |
|reverse_score          |double    |The Bechdel test run the other way, 0 to 3: two named men who talk to each other about something other than a woman. |
|first_woman_line       |double    |Line of dialogue (1 is the first) on which a woman first speaks. Missing for the 35 films where no woman speaks. |
|longest_without_woman  |double    |Longest run of consecutive lines of dialogue with no woman speaking. |
|early_draft            |logical   |`TRUE` when the screenplay is marked as a first or early draft, so it may differ from the released film. |
|screen_matched         |logical   |`TRUE` for the 2,112 films whose English subtitles line up with the screenplay, so the screen columns below are filled. `FALSE` when no usable subtitles were found or they matched the script no better than chance. |
|script_words_kept      |double    |Share of the screenplay's dialogue words said word for word on screen, from lining the script up with the film's English subtitles, e.g. `0.42` (the median film). A reworded line counts as not kept. |
|women_lines_kept       |double    |Share of women's scripted lines said on screen as written. |
|men_lines_kept         |double    |Share of men's scripted lines said on screen as written. |
|screen_score_strict    |double    |Bechdel score (0 to 3, like `parser_score`) of what was actually said on screen, with subtitle lines of unknown speaker read as a man, which breaks a conversation between women. |
|screen_score_lenient   |double    |Bechdel score of what was said on screen, with lines of unknown speaker left out. |
|screen_verdict_change  |character |How the verdict moved from page to screen: `same`, `page-pass-screen-fail`, `page-fail-screen-pass`, or `unclear` when the strict and lenient readings disagree. |
|screen_passing_seconds |double    |Total screen time, in seconds, of the conversations that pass the test under the strict reading. Missing when the film doesn't pass on screen. |
|runtime_minutes        |double    |Running time of the subtitle version used, in minutes. |
