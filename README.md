# Talk Enjoy Sound Themes

Sound themes for [Talk Enjoy](https://play.google.com/store/apps/details?id=io.github.darkomilosevic86.talkenjoy), the Android screen reader. Sound themes are part of Talk Enjoy Pro.

[Srpski je ispod.](#srpski)

## For users

You don't need to download anything from this page. Open **Talk Enjoy Settings → Sounds → Sound theme**. The list there includes every theme from this repository. When you choose a theme that is not on your phone yet, Talk Enjoy downloads it, checks it and turns it on. When a theme here gets a newer version, the theme's options in Talk Enjoy offer an update.

Talk Enjoy connects to GitHub only while that screen is open. It reads `index.json` and then downloads the theme you choose. Nothing else is sent.

You can also download a ZIP file from the `zips` folder and import it on the phone: **Sound theme → Import a theme from a ZIP file**.

## Licences

Each theme has its own licence. You can find it in the theme's description, in `themes/<id>/about.json` and in `index.json`. Every sound in this repository can be shared: we accept only CC0 or CC BY sounds, never "non-commercial" ones.

| Theme | Licence | Authors |
|---|---|---|
| Mechanical keyboard | CC0 1.0 | StavSounds, Sadiquecat, UberBosser (freesound.org) |
| Mouse clicks | CC0 1.0 | Masgame, Pixeliota, florianreichelt, pbimal, HunteR4708, Breviceps, cabled_mess, yottasounds, moodyfingers, ramsamba (freesound.org) |

## How to make a theme

The easiest way is on the phone: **Sound theme → New theme**, then choose a sound file for each event. **Export to a ZIP file** turns it into a file you can share.

To make a theme on a computer:

1. Make a folder.
2. Put a text file named `theme.txt` in it. The first line is the theme's name; the lines after it are the description. Name the authors and licences of the sounds there.
3. Put the sounds in it, each named after its event (see below), for example `focus.ogg`. For several sounds of one event, add a number: `key_1.ogg`, `key_2.ogg` … Talk Enjoy plays them at random.
4. Compress the folder into a ZIP file and import it on the phone.

Sounds can be OGG, WAV, MP3, M4A, AAC, FLAC or Opus. Keep them short: Talk Enjoy plays up to 3 seconds, at most 2 MB a file and 30 MB a theme. Talk Enjoy cuts silence at the start and makes all sounds equally loud. An event without a sound keeps Talk Enjoy's own.

### File names of the events

| File | Event |
|---|---|
| `focus` | Focus on an item |
| `focus_actionable` | Focus on a button or link |
| `activate` | Activating an item |
| `window` | New screen or window |
| `scroll` | Scrolling |
| `boundary` | End of the screen or list |
| `empty` | Nothing under the finger |
| `actions` | Actions available |
| `rotor` | Rotor |
| `key` | Key typed (no Talk Enjoy sound) |
| `key_space` | Space typed (no Talk Enjoy sound) |
| `key_enter` | New line typed (no Talk Enjoy sound) |
| `key_delete` | Character deleted (no Talk Enjoy sound) |
| `keyboard_shown` | Keyboard shown |
| `keyboard_hidden` | Keyboard hidden |
| `read_end` | Reading finished |
| `passthrough` | Touch goes to the app |
| `edge_step_1` | Edge gesture, first step |
| `edge_step_2` | Edge gesture, second step |
| `edge_back` | Edge gesture, step back |
| `edge_cancel` | Edge gesture cancelled |
| `menu_item` | Edge menu item |
| `unknown` | Not recognized |
| `error` | Error |
| `on` | Turned on |
| `off` | Turned off |

In Talk Enjoy, **Sound theme → How to make a theme** shows this list in your language.

## Sending a theme to this repository

Open an issue or a pull request with your theme folder: `theme.txt`, the sounds and `about.json`:

```json
{
  "license": "CC0 1.0",
  "authors": ["Your name"],
  "source": "https://freesound.org"
}
```

The folder name is the theme's id: lower-case letters, digits and `-`. Use only sounds you made yourself or whose licence lets anyone share them (CC0, CC BY). Name every author.

## For the maintainer

After you add or change a theme in `themes/`, run:

```
python tools/publish.py
```

It builds `zips/<id>.zip` and `index.json` (size, sha256 and url of each ZIP). A changed theme gets a new version, and Talk Enjoy offers it as an update. Then commit and push.

---

## Srpski

### Za korisnike

Sa ove stranice ne morate ništa da preuzimate. Otvorite **Talk Enjoy podešavanja → Zvukovi → Zvučna tema**. Tamo su na listi sve teme iz ovog repozitorijuma. Kad izaberete temu koje još nema na telefonu, Talk Enjoy je preuzme, proveri i uključi. Kad tema ovde dobije novu verziju, Talk Enjoy u opcijama te teme ponudi ažuriranje.

Talk Enjoy se povezuje sa GitHub-om samo dok je taj ekran otvoren. Čita `index.json`, a zatim preuzima temu koju izaberete. Ništa drugo se ne šalje.

Možete i da preuzmete ZIP fajl iz fascikle `zips` i uvezete ga na telefonu: **Zvučna tema → Uvezi temu iz ZIP fajla**.

### Licence

Svaka tema ima svoju licencu. Piše u opisu teme, u `themes/<id>/about.json` i u `index.json`. Svi zvukovi ovde smeju da se dele: primamo samo zvukove pod CC0 ili CC BY licencom, nikad „nekomercijalne“.

### Kako napraviti temu

Najlakše je na telefonu: **Zvučna tema → Nova tema**, pa za svaki događaj izaberite zvučni fajl. **Izvezi u ZIP fajl** od nje napravi fajl koji možete da podelite.

Na računaru:

1. Napravite fasciklu.
2. U nju stavite tekstualni fajl `theme.txt`. U prvom redu je naziv teme, a u sledećim opis. U opisu navedite autore zvukova i licence.
3. U nju stavite zvukove, svaki nazvan po svom događaju (tabela iznad), na primer `focus.ogg`. Za više zvukova jednog događaja dodajte broj: `key_1.ogg`, `key_2.ogg` … Talk Enjoy ih pušta nasumično.
4. Spakujte fasciklu u ZIP fajl i uvezite ga na telefonu.

Zvukovi mogu biti OGG, WAV, MP3, M4A, AAC, FLAC ili Opus. Neka budu kratki: Talk Enjoy pušta najviše 3 sekunde, do 2 MB po fajlu i 30 MB po temi. Talk Enjoy odseca tišinu na početku i izjednačava jačinu svih zvukova. Događaj bez zvuka zadržava zvuk Talk Enjoy-a.

Spisak naziva fajlova na srpskom je u Talk Enjoy-u: **Zvučna tema → Kako se pravi tema**.

### Slanje teme u ovaj repozitorijum

Otvorite issue ili pull request sa fasciklom teme: `theme.txt`, zvuci i `about.json` (primer iznad). Naziv fascikle je id teme: mala slova, cifre i `-`. Koristite samo zvukove koje ste sami napravili ili čija licenca svima dozvoljava deljenje (CC0, CC BY). Navedite svakog autora.
