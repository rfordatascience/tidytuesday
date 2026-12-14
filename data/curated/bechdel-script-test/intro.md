Every Bechdel test dataset I know of, including TidyTuesday's [2021-03-09](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-03-09) week, is one yes or no per film from someone who watched it. This one reads the screenplay itself, counts every line by who says it, and then checks the script against what was actually said on screen.

A film passes the test if it has at least two named women who talk to each other about something other than a man. I ran 3,711 screenplays through [Bechdel Script Test](https://bechdel.joekarlsson.com/), a parser I started building with my sister in 2015. It splits each script into scenes and speakers, gives each character a gender from the film's cast, and checks the three rules scene by scene. So for every film you get the verdict and the reason behind it: how many lines, words and speaking parts go to women and men, who has the most lines, and how long the film goes without a woman speaking.

Then I lined 2,112 of those scripts up, word for word, with the English subtitles of the released films. That shows how much of the script made it to the screen (the median film keeps 42% of its dialogue as written) and lets the same parser score the test a second time on what was actually said. The verdict holds for 1,762 films. 167 pass on the page and fail on screen, and 39 go the other way.

For the 2,314 films people have rated by hand on [bechdeltest.com](https://bechdeltest.com/), their rating sits next to the parser's. They agree on 77% of films, and the parser is more generous: 62% of the screenplays pass by the parser, 53% of the rated films pass by readers. The reader ratings are licensed [CC BY-NC 3.0](https://creativecommons.org/licenses/by-nc/3.0/) by bechdeltest.com. The [code](https://github.com/JoeKarlsson/bechdel-test) is MIT licensed, the method for the subtitle comparison is in its [docs](https://github.com/JoeKarlsson/bechdel-test/blob/main/docs/page-vs-screen/METHODS.md), and I wrote up what I found in two posts: [the Bechdel results](https://www.joekarlsson.com/blog/bechdel-test-movie-scripts/) and [what happens between script and screen](https://www.joekarlsson.com/blog/script-vs-screen/).

> The better fans rate a movie, the more likely it is to fail the Bechdel test, at least in the 3,711 scripts I've checked. Critics' favorites don't fail more.

There's no script or subtitle text in the data. Cast, crew, genre and rating-site data (IMDb, Metacritic, TMDB) are left out because their terms don't allow redistribution; join them on `imdb_id` from a source you have access to. 223 of the screenplays are early drafts (`early_draft`), which tend to differ more from the film.

- Which films pass on the page and fail on screen, and what got cut?
- Do women's lines survive from script to screen as often as men's?
- How has women's share of the dialogue changed by release decade, and does it move with the pass rate?
- Where do the parser and bechdeltest.com readers disagree most, and at which rule?
