# Power Dolls FX: English translation patch (test version)

An unofficial fan translation of *Power Dolls FX* (NEC PC-FX, Kogado Studio)
from Japanese to English. It covers the menus, mission briefings, radio
messages, conversations, mission results, equipment screens and staff roles.

**You need your own copy of the game.** No disc image is included.

## How to play

You need Python 3 and a .cue/.bin image of the Japanese disc with one .bin per
track. In that folder, run:

    python pdfx_english.py "Power Dolls FX (Japan).cue"

Then open the new `[English].cue` in your emulator. Your original files are not
changed. If your image differs from the expected one, the patcher stops and
writes nothing.

After changing to a newer version of the patch, load an in-game save, not an
emulator save state: save states bring back the old text.

## What stays in Japanese

- Voices and videos (there are no subtitles)
- The names of the real staff in the credits

## What has been tested

Seen working in the game: main menu, stage list, briefings, saving and loading,
equipment, pilot and machine names, early radio messages, the status screen, and
pages from three conversations.

**Not yet seen in the game:** mission results, bonuses on the attack screen,
special commands, later radio messages, the ending and the credits. These were
only checked with simulations, so screenshots are very welcome.

## How you can help

### 1. If you play: send screenshots
Report cut-off text, leftover Japanese, odd wording or crashes. Please say which
mission it was.

To see the conversations without playing each mission, add `before1`...`before9`
or `after1`...`after9`:

    python pdfx_english.py "Power Dolls FX (Japan).cue" after5

This makes a separate `[Preview after5]` disc. Start a new Campaign on it to see
the conversation that follows mission 5.

### 2. If you read Japanese: check the translation
The translation was made with AI (Claude) and **no Japanese speaker has reviewed
it yet**. The build step below makes `review.csv`, with the Japanese and the
English side by side.

These names are guesses from the Japanese spelling:

| Used now | Japanese | What it is |
|---|---|---|
| Wyler | ワイラー | lieutenant colonel |
| Haikaram | ハイカラム | dam |
| Yahal | ヤハル | place |
| Corbett | コルベット | mountain range |
| Hogan | ホーガン | valley |
| Julia Reiburg | レイバーグ | pilot |
| Selma Schere | シェーレ | pilot |
| Yao Feilun | フェイルン | pilot |
| Fan Quanmei | クァンメイ | pilot |

Pilot names, credits and names drawn as pictures are not in `review.csv`.

The official English DOS release of *Power Dolls* would be a good reference. If
you own it or its manual, please tell us the spellings it uses.

### 3. Edit the text and rebuild
You need Python 3.9 or newer and numpy (`pip install numpy`).

    cd source
    python build.py "path/to/Power Dolls FX (Japan).cue"

This rebuilds `pdfx_english.py` and writes `review.csv`. The English is in
`source/text`:

| File | Contents |
|---|---|
| `menus.py` | main menu, stage names, load prompts |
| `briefings.py` | briefings, equipment screen, save prompts |
| `conversations.py` | conversations between missions |
| `battle.py` | radio, results, reminders, pilot names, battle labels |
| `credits_roll.py` | staff roles |

The File and ID columns in `review.csv` tell you where each line is.

- Use plain English letters only, without accents.
- Lines wrap by themselves. A page holds 3 lines: 25 letters each in
  conversations, 31 in briefings, 32 in battle.
- In conversations and radio messages, keep the same number of pages. Voices and
  portraits depend on it.
- If something does not fit, the build stops and shows the text or its ID.
- Pilot name plates and equipment headings are pictures, made by `art_names.py`
  and `art_labels.py` in `source/tools`.

**Please do not publish `review.csv` or the `work` folder.** They contain the
original game's data. Share your edited files from `source/text` instead.

## Credits

- Original game: Kogado Studio
- Project and in-game testing: Ultraegos
- Translation and tools: made with Claude, an AI by Anthropic
- Fonts: X11 misc-fixed 6x12 and 5x7 (public domain)
- Proofreading: could be you

This project is not affiliated with or endorsed by the owners of the game.
The patch contains English text, small code changes and redrawn labels.

Free to modify and share, not for sale.
