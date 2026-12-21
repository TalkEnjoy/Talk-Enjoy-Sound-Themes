# Talk Enjoy Sound Themes

**Change how your screen reader sounds.** This repository holds the sound themes for [Talk Enjoy](https://play.google.com/store/apps/details?id=io.github.darkomilosevic86.talkenjoy), the Android screen reader. A sound theme replaces Talk Enjoy's sounds: moving between items, activating, opening a window and typing. Give your phone the click of a mechanical keyboard, a mouse, an old typewriter, or sounds you recorded yourself.

Sound themes are part of **Talk Enjoy Pro**.

> This guide is in English only. To read it in your language, paste it into a translator or an AI assistant such as Gemini or ChatGPT.

---

## Contents

- [Themes](#themes)
- [Using a theme](#using-a-theme)
- [Making your own theme](#making-your-own-theme)
  - [On the phone](#on-the-phone)
  - [On a computer](#on-a-computer)
  - [File names of the events](#file-names-of-the-events)
  - [Sound tips](#sound-tips)
- [Licences: what sounds you may use](#licences-what-sounds-you-may-use)
- [Adding your theme to this repository](#adding-your-theme-to-this-repository)
- [How it works](#how-it-works)
- [Privacy](#privacy)
- [Questions](#questions)
- [For the maintainer](#for-the-maintainer)

---

## Themes

| Theme | What it sounds like | Licence | Sounds by |
|---|---|---|---|
| **Mechanical keyboard** | Soft keys for moving around, clicky mechanical keys for typing. | CC0 1.0 | StavSounds, Sadiquecat, UberBosser |
| **Mouse clicks** | Mouse clicks for moving around, a double click for activating, an old typewriter for typing, with its bell for a new line. | CC0 1.0 | Masgame, Pixeliota, florianreichelt, pbimal, HunteR4708, Breviceps, cabled_mess, yottasounds, moodyfingers, ramsamba |

All sounds come from [freesound.org](https://freesound.org). Want to add a theme? See [Adding your theme to this repository](#adding-your-theme-to-this-repository).

## Using a theme

You don't need to download anything from this page.

1. Open **Talk Enjoy Settings → Sounds → Sound theme**.
2. Choose a theme from the list. Themes that are not on your phone yet say so, with their size.
3. Talk Enjoy downloads the theme, checks it and turns it on. This takes a few seconds.

Once downloaded, a theme works without the internet, even before you unlock the phone after a restart.

- **Updates:** when a theme gets a new version here, Talk Enjoy shows *A new version is available*. Choose **Update the theme**.
- **Freeing space:** **Remove from the phone** deletes a downloaded theme. It stays in the list, and you can download it again at any time.
- **Changing a theme:** themes from this repository cannot be changed. Choose **Make a copy to change**, and the copy is yours to edit.

You can also download a ZIP file from the [`zips`](zips) folder yourself and import it: **Sound theme → Import a theme from a ZIP file**.

## Making your own theme

### On the phone

This is the easiest way, and you don't need a computer.

1. **Sound theme → New theme.**
2. Type a name (required) and a description (optional). Name the authors of the sounds in the description.
3. Open an event, for example *Focus on an item*, and choose **Choose sound files**. Choose one file, or several to have them played at random.
4. Repeat for every event you want to change. Events without a sound keep Talk Enjoy's own.

To start from an existing theme, choose it, then **Make a copy to change**.

To share your theme, choose **Export to a ZIP file**.

### On a computer

A theme is a plain ZIP file, so you don't need any special tool.

1. Make a folder.
2. Put a text file named `theme.txt` in it:
   - **first line:** the theme's name (required);
   - **next lines:** the description, with the authors and licences of the sounds.

   ```
   Rainy day
   Soft raindrops for moving around and wooden knocks for typing.
   Sounds from freesound.org under CC0 by Jane and John.
   ```

3. Add the sounds, each named after its event (see the table below), for example `focus.ogg` or `key_enter.wav`.
4. **Several sounds for one event:** add a number, such as `key_1.ogg`, `key_2.ogg`, `key_3.ogg`. Talk Enjoy plays them at random and never the same one twice in a row. This makes typing sound natural.
5. Compress the folder into a ZIP file, copy it to the phone and choose **Sound theme → Import a theme from a ZIP file**.

```
rainy-day.zip
├── theme.txt
├── focus_1.ogg
├── focus_2.ogg
├── activate.ogg
├── key_1.ogg
├── key_2.ogg
├── key_space.ogg
└── key_enter.ogg
```

Folders inside the ZIP are ignored, and so are files Talk Enjoy doesn't know. File names may also use spaces, dashes or brackets: `key 2.ogg` and `key (2).ogg` work too.

### File names of the events

| File name | Event | Talk Enjoy's own sound |
|---|---|---|
| `focus` | Focus on an item | yes |
| `focus_actionable` | Focus on a button or link | yes |
| `activate` | Activating an item | yes |
| `window` | New screen or window | yes |
| `scroll` | Scrolling | yes |
| `boundary` | End of the screen or list | yes |
| `empty` | Nothing under the finger | yes |
| `actions` | Actions available | yes |
| `rotor` | Rotor | yes |
| `key` | Key typed | **none**, only themes give it one |
| `key_space` | Space typed | **none** |
| `key_enter` | New line typed | **none** |
| `key_delete` | Character deleted | **none** |
| `keyboard_shown` | Keyboard shown | yes |
| `keyboard_hidden` | Keyboard hidden | yes |
| `read_end` | Reading finished | yes |
| `passthrough` | Touch goes to the app | yes |
| `edge_step_1` | Edge gesture, first step | yes |
| `edge_step_2` | Edge gesture, second step | yes |
| `edge_back` | Edge gesture, step back | yes |
| `edge_cancel` | Edge gesture cancelled | yes |
| `menu_item` | Edge menu item | yes |
| `unknown` | Not recognized | yes |
| `error` | Error | yes |
| `on` | Turned on | yes |
| `off` | Turned off | yes |

In Talk Enjoy, **Sound theme → How to make a theme** shows this list too, in the app's language.

### Sound tips

- **Formats:** OGG, WAV, MP3, M4A, AAC, FLAC or Opus. OGG is small and works best.
- **Keep it short.** Navigation sounds work best under 0.2 seconds, because you hear them hundreds of times a day. Talk Enjoy plays at most 3 seconds of a sound.
- **Limits:** up to 2 MB per file, 300 files and 30 MB per theme.
- **You don't need to edit the sounds much.** Talk Enjoy cuts the silence at the start, mixes stereo to mono and makes all sounds equally loud.
- **Typing:** give `key` 5 to 20 different strokes, so that fast typing doesn't sound like a machine gun. Give `key_space`, `key_enter` and `key_delete` their own sounds, so you can hear what you typed.
- **Focus versus buttons:** make `focus_actionable` clearly different from `focus`, so you can tell a button from plain text by ear.
- **Listen on the phone.** The theme's screen plays every event when you double tap it.

## Licences: what sounds you may use

Talk Enjoy Pro is paid, so every sound here must allow commercial use and sharing.

| Licence | Allowed? |
|---|---|
| **CC0** (public domain) | ✅ Yes, the best choice |
| **CC BY** (attribution) | ✅ Yes. Name the author in `theme.txt` and `about.json` |
| **CC BY-NC** (non-commercial) | ❌ No |
| **CC BY-SA**, sampling+, "all rights reserved", unknown | ❌ No |
| Sounds you recorded or made yourself | ✅ Yes, under CC0 or CC BY |

On [freesound.org](https://freesound.org), use the licence filter and choose **Creative Commons 0** or **Attribution**. Each theme lists its licence in its description, in `themes/<id>/about.json` and in `index.json`.

## Adding your theme to this repository

Themes added here appear in Talk Enjoy for everyone. To add yours:

1. Make and test the theme on your phone.
2. Fork this repository and add the folder `themes/<id>/`. The folder name is the theme's id: lower-case letters, digits and `-`, for example `rainy-day`.
3. In the folder, put `theme.txt`, the sounds, and `about.json`:

   ```json
   {
     "license": "CC0 1.0",
     "authors": ["Jane", "John"],
     "source": "https://freesound.org",
     "freesound_ids": [123456, 234567]
   }
   ```

   `freesound_ids` is optional, but it helps us check the licences.
4. Open a pull request. Don't build the ZIP or edit `index.json`: the maintainer does that.

Not on GitHub? Open an issue, or send the ZIP file exported from Talk Enjoy together with a note on where the sounds come from.

A theme is accepted when:

- every sound is CC0, CC BY or your own work, and every author is named;
- the sounds are short and pleasant to hear many times a day;
- the name is unique and the description says what the theme sounds like.

## How it works

```
themes/<id>/         the theme's sounds, theme.txt and about.json (the source)
zips/<id>.zip        the theme as Talk Enjoy downloads it
index.json           the list of themes Talk Enjoy reads
tools/publish.py     builds zips/ and index.json from themes/
```

Each entry in `index.json` gives the theme's id, name, description, licence, authors, version, size, SHA-256 and download URL. Talk Enjoy downloads the ZIP from `raw.githubusercontent.com` and checks its size and SHA-256 before it installs the theme. When a theme changes, its version goes up and Talk Enjoy offers the update.

Theme names and descriptions are shown exactly as their authors wrote them. They are not translated.

## Privacy

Talk Enjoy connects to this repository only while **Settings → Sounds → Sound theme** is open. It reads `index.json` and downloads the themes you choose. It sends no account, no personal data and no usage data. GitHub, like any web server, sees the phone's IP address. Talk Enjoy never connects at start-up or in the background.

## Questions

**I don't hear any typing sound.**
Talk Enjoy's own theme has no typing sound. Choose a theme that has one, such as Mechanical keyboard or Mouse clicks.

**Does a theme change my keyboard's own key sound?**
No. Gboard and other keyboards have their own sound setting, separate from Talk Enjoy.

**The download failed.**
Check the internet connection and choose the theme again. A download that doesn't match `index.json` exactly is thrown away, never installed.

**Can I use a theme without Pro?**
No. Without Pro, Talk Enjoy plays its own sounds.

**Why English only?**
One clear guide is easier to keep correct than 72 translations. Translators and AI assistants (Gemini, ChatGPT and others) translate it well.

## For the maintainer

After adding or changing a theme in `themes/`:

```
python tools/publish.py
git add -A
git commit -m "..."
git push
```

`publish.py` checks each theme (name, licence, sizes, id), builds `zips/<id>.zip`, and writes `index.json`. The ZIPs are reproducible: a theme whose files did not change keeps its SHA-256 and its version, and a changed theme gets version + 1. A ZIP whose theme folder was removed is deleted.
