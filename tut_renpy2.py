# Ren'Py visual novel tutorials, part 2.
S, C, P, F = "Start here", "Story and characters", "Choices and systems", "Polish and ship"

R("chapters-and-story-structure", "Chapters, call and return, and a day system in Ren'Py", C, "Intermediate", 25,
  "Organise a long story into files and labels, reuse scenes with arguments and build a simple day-by-day loop.",
  ["Splitting a story into several `.rpy` files", "`jump` vs `call`", "Labels with arguments and a day counter"],
  [("Split the script into files", "Ren'Py loads every `.rpy` file in `game/`. Make one file per chapter (`ch1.rpy`, `ch2.rpy`) and keep `script.rpy` for setup and the starting label:", """# script.rpy
define e = Character("Eileen", color="#c8ffc8")
default day = 1

label start:
    call chapter1
    call chapter2
    jump ending
""", "Ren'Py", "Labels are global, so a label in `ch1.rpy` can be called from anywhere."),
   ("Jump vs call", "`jump` never returns. `call` runs a label and comes back to the next line when it hits `return`. Use `call` for scenes that happen inside a bigger flow, such as a recurring location:", """label chapter1:
    "Chapter 1"
    call visit_cafe
    "You walk home."
    return

label visit_cafe:
    scene bg cafe
    e "Coffee?"
    return
""", "Ren'Py"),
   ("Labels with arguments", "A label can take arguments, so one scene can serve many characters:", """label visit(place, who):
    scene expression "bg " + place
    "You meet [who] at the [place]."
    return

label chapter2:
    call visit("park", "Lucas")
    call visit("library", "Eileen")
    return
""", "Ren'Py", "`scene expression` lets you build an image name from a string."),
   ("A day system", "Loop through days and offer the same menu each time:", """label week:
    while day <= 7:
        "Day [day]."
        menu:
            "Study":
                $ study += 1
            "Meet friends":
                $ friends += 1
            "Rest":
                pass
        $ day += 1
    return
""", "Ren'Py", "Declare `default study = 0` and `default friends = 0` first. `pass` means do nothing.")],
  fix=[("My game returns to the main menu too early", "A `return` with an empty call stack ends the game. Use `call` for parts that should come back and `jump` for one-way moves."),
       ("`label 'visit' is not defined`", "Check the spelling and that the file ends in `.rpy` and sits inside `game/`.")],
  done="A project that scales to thousands of lines. Next: [stat checks and dice rolls](/renpy-tutorials/stat-checks-and-dice-rolls/).")

R("stat-checks-and-dice-rolls", "Stat checks, dice rolls and a simple RPG layer in Ren'Py", P, "Intermediate", 20,
  "Add skill checks and randomness to a visual novel using Python in Ren'Py.",
  ["Using `renpy.random` so rollback works", "A skill check with a visible result", "Stats that grow over time"],
  [("Always use Ren'Py's random", "Use `renpy.random` instead of Python's `random`. It stays consistent when the player rolls back, so they cannot reload to change a roll:", """init python:
    def roll(sides=20):
        return renpy.random.randint(1, sides)
""", "Ren'Py"),
   ("A skill check", "", """default charm = 3

label negotiate:
    $ r = roll(20)
    "You roll a [r] and have charm [charm]."

    if r + charm >= 15:
        e "Fine. You've convinced me."
    else:
        e "No. Not a chance."
""", "Ren'Py"),
   ("Improve stats over time", "Reward actions with stat gains and show them in a screen that is always visible:", """default charm = 3
default brains = 2

screen stats():
    frame:
        xalign 1.0 yalign 0.0
        has vbox
        text "Charm: [charm]"
        text "Brains: [brains]"

label start:
    show screen stats
    $ charm += 1
""", "Ren'Py", "`show screen` keeps the overlay up until `hide screen stats`."),
   ("Avoid frustration", "Skill checks that block the story feel bad. Give a **soft fail**: the story continues, but with a different outcome (a worse deal, a slower route, a missed clue) rather than a game over.")],
  fix=[("My roll changes when I roll back", "That is `random.randint` from Python. Use `renpy.random.randint`."),
       ("`has vbox` fails", "`has` must be indented inside the container it follows, like a `frame` or `window`.")],
  done="Stats and randomness. Next: [custom screens and timed choices](/renpy-tutorials/custom-screens-and-menus/).")

R("custom-screens-and-menus", "Custom choice screens and timed choices in Ren'Py", P, "Intermediate", 25,
  "Replace the default menu with your own design and add choices with a countdown timer.",
  ["The `screen` language basics", "A custom `choice` screen", "A choice that picks for the player when time runs out"],
  [("How screens work", "A screen is a layout built from containers (`vbox`, `hbox`, `frame`) and widgets (`text`, `textbutton`, `bar`, `imagebutton`). Screens refresh when the variables they show change. The default screens live in `screens.rpy`. Copy the one you want to change, edit it, and keep the original name."),
   ("Restyle the choice menu", "In `screens.rpy` find `screen choice(items)` and change it, for example to a centred column with a bigger gap:", """screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.45
        spacing 24

        for i in items:
            textbutton i.caption action i.action
""", "Ren'Py", "Style it with `style choice_button` and `style choice_button_text` at the bottom of the file, with properties like `background`, `hover_background`, `xminimum` and `padding`."),
   ("A timed choice", "A separate screen with a `timer` returns a default value when time runs out:", """screen timed_choice(options, seconds=5):
    modal True
    vbox:
        xalign 0.5 yalign 0.5 spacing 20
        for text_label, value in options:
            textbutton text_label action Return(value)
    timer seconds action Return(options[-1][1])
    bar value AnimatedValue(0.0, 1.0, seconds, 1.0) xsize 400 xalign 0.5 yalign 0.8

label chase:
    "Footsteps behind you. Quick!"
    $ choice = renpy.call_screen("timed_choice", [("Run", "run"), ("Hide", "hide")], 5)
    if choice == "run":
        "You sprint through the alley."
    else:
        "You press yourself into the shadows."
""", "Ren'Py", "The last option is the default when the timer runs out. Warn players in your game's options about timed choices and consider an accessibility setting to disable them."),
   ("Test it", "Run the game and play to the choice. If the timer bar does not animate, make sure you use `AnimatedValue` with the same number of seconds as the timer.")],
  fix=[("Screen language syntax error", "Colons and indentation matter here as much as in the script. A property like `xalign 0.5` goes on its own line or after another property on the same line, but not after a colon-opening line."),
       ("Choice buttons are invisible", "A custom `textbutton` still needs text colours that contrast with the background. Check `style choice_button_text` colours.")],
  done="Custom UI and tension. Next: [galleries and unlockables](/renpy-tutorials/gallery-and-unlockables/).")

R("gallery-and-unlockables", "CG gallery and unlockable endings in Ren'Py", P, "Intermediate", 25,
  "Unlock artwork when the player sees it and show it in a gallery screen that remembers across playthroughs.",
  ["Marking CGs as seen with `persistent`", "Using Ren'Py's `Gallery` object", "A button on the main menu"],
  [("Mark the CG when it is shown", "When the CG appears in the story, set a persistent flag:", """label scene_beach:
    scene cg_beach with dissolve
    $ persistent.cg_beach = True
    e "What a view."
""", "Ren'Py", "Put your CG at `game/images/cg_beach.png` so the image name is `cg_beach`."),
   ("Define the gallery", "", """init python:
    g = Gallery()
    g.locked_button = "gui/gallery_locked.png"

    g.button("beach")
    g.condition("persistent.cg_beach")
    g.image("cg_beach")

    g.button("night")
    g.condition("persistent.cg_night")
    g.image("cg_night")
""", "Ren'Py", "Each `button` is a thumbnail. `condition` says when it is unlocked. `image` lists what shows when it is clicked."),
   ("The gallery screen", "", """screen cg_gallery():
    tag menu
    add "#000"

    hbox:
        xalign 0.5 yalign 0.4 spacing 30
        add g.make_button("beach", "gui/thumb_beach.png", xalign=0.5, yalign=0.5)
        add g.make_button("night", "gui/thumb_night.png", xalign=0.5, yalign=0.5)

    textbutton "Back" action Return() xalign 0.5 yalign 0.95
""", "Ren'Py"),
   ("Add it to the menu", "In `screens.rpy`, inside `screen navigation()`, add a button that opens the screen:", """            textbutton _("Gallery") action ShowMenu("cg_gallery")
""", "Ren'Py", "Make thumbnails by resizing the CGs to around 320×180 pixels and saving them in `game/gui/`.")],
  fix=[("All thumbnails stay locked", "The flag is set only when the line `$ persistent.cg_beach = True` runs. Play that scene once, then reopen the gallery."),
       ("I want to reset unlocks while testing", "In the launcher choose **Delete Persistent** for your project.")],
  done="Replay value and collectables. Next: [customise the GUI and fonts](/renpy-tutorials/customise-gui-and-fonts/).")

R("customise-gui-and-fonts", "Customise the look: GUI, fonts, colours and textbox in Ren'Py", F, "Beginner", 20,
  "Change the textbox, fonts and colours so your novel does not look like the template.",
  ["Using the launcher's GUI tool", "Editing `gui.rpy` values", "A custom textbox image"],
  [("Start with the launcher", "In the launcher choose **Change/Update GUI**. It lets you pick an accent colour and a light or dark theme, and regenerates every button and bar image to match. Do this early, before manual edits, because it overwrites generated images."),
   ("Edit `gui.rpy`", "Open `game/gui.rpy`. The most useful lines:", """define gui.accent_color = "#e0407a"
define gui.text_font = "fonts/Quicksand.ttf"
define gui.name_text_font = "fonts/Quicksand.ttf"
define gui.interface_text_font = "fonts/Quicksand.ttf"
define gui.text_size = 32
define gui.name_text_size = 40
define gui.textbox_height = 260
""", "Ren'Py", "Put font files in `game/fonts/`. Use fonts whose licences allow games."),
   ("Make a custom textbox", "Replace `game/gui/textbox.png` with your own artwork at the same size. Keep it semi-transparent so backgrounds show through. Then adjust `gui.textbox_yalign` (1.0 means the bottom) and `gui.dialogue_xpos` so text sits inside your art."),
   ("Window icon and title", "In `options.rpy`:", """define config.name = _("My Visual Novel")
define gui.show_name = True
define config.version = "1.0"
define build.name = "MyVisualNovel"
""", "Ren'Py", "Replace `game/gui/window_icon.png` with your logo.")],
  fix=[("My font does not change", "After editing `gui.rpy`, fully quit and relaunch the game. Also check the path is relative to `game/` and the file is `.ttf` or `.otf`."),
       ("Text overflows the box", "Lower `gui.text_size` or raise `gui.textbox_height`.")],
  done="A project with its own identity. Last step: [release it on PC, Android and the web](/renpy-tutorials/release-on-pc-android-and-web/).")

R("release-on-pc-android-and-web", "Release your Ren'Py game on PC, Mac, Android and the web", F, "Intermediate", 20,
  "Build distributions from the launcher and publish them on itch.io.",
  ["Pre-release checklist", "Building PC, Mac and Linux packages", "Android and web builds in short", "Publishing on itch.io"],
  [("Pre-release checklist", "- Play the whole game once with the **Shift+D** console closed.\n- Check every ending and every menu option.\n- In `options.rpy` set `config.name`, `build.name` and `config.version`.\n- Replace the window icon and default screens.\n- Back up the project folder (or use Git)."),
   ("Build PC packages", "In the launcher, click **Build Distributions**. Tick the platforms (Windows, Linux, Mac) and press **Build**. Ren'Py produces zip files in a folder next to your project. Upload those directly to itch.io or Steam. Windows and Mac builds show an unknown-publisher warning unless you sign them, which is normal for indie games."),
   ("Android and web", "The launcher has **Build Android Package** and **Build Web Application**. Android needs the Android build tools and a signing key, which the launcher helps you set up the first time (follow its prompts). The web build gives you an HTML folder you can zip and upload. Web builds are larger and limited by browser memory, so keep audio compressed (OGG at a moderate bitrate) and images WebP when possible. Always check the official documentation for current requirements."),
   ("Publish on itch.io", "Create a project, choose **HTML** for the web zip or **Downloadable** for the desktop zips, upload, set a price or pay-what-you-want and publish. Add screenshots, a content-warning line, and a short description of choices and endings so players know what to expect.")],
  fix=[("The build says `no packages selected`", "Tick at least one platform in the list under **Build Distributions**."),
       ("The web build is blank", "Test it on a local web server rather than opening the file directly, and check the browser console for missing files.")],
  done="A shipped game. For ideas on engines, see [visual novels in Godot and Unity](/visual-novel-tutorials/).")

R("fix-common-renpy-errors", "Fix common Ren'Py errors: indentation, names and images", S, "Beginner", 10,
  "The most frequent Ren'Py script errors, what they mean and how to fix them.",
  ["How to read a Ren'Py error", "The ten mistakes beginners hit most"],
  [("Read the traceback", "Ren'Py shows the file name and line number. Go to that line, then also look at the line above it, because missing colons and quotes make the error appear one line late. Press **Shift+R** after each fix to reload."),
   ("Errors and fixes", "- **`IndentationError: unindent does not match`**: you mixed tabs and spaces, or indented a block by a different amount. Use four spaces everywhere.\n- **`expected a name` / `expected statement`**: usually a missing colon after `label`, `menu`, `if` or an option.\n- **`Could not find image`**: image names are file names without extension and with spaces, not underscores.\n- **`NameError: name 'x' is not defined`**: create the variable with `default x = 0`.\n- **`Sayer 'e' is not defined`**: add `define e = Character(\"Eileen\")` at the top.\n- **`end of line expected`**: two statements on one line, or a stray character after a string.\n- **Text shows `[ ]` oddly**: escape with `[[`.\n- **Changes don't appear**: press **Shift+R**, and if images are new, restart.\n- **Saves broken after an update**: add `define config.version = \"1.1\"` and keep variables created with `default`."),
   ("Lint your game", "In the launcher click **Check Script (Lint)**. It lists missing images, unused labels, undefined characters and text problems for the whole project. Run it before every release.")],
  fix=[("I still can't find the problem", "Copy the error line and the five lines above it into a fresh test project. A small repro usually reveals the typo.")],
  done="A faster edit-and-fix loop. Back to [your first visual novel](/renpy-tutorials/make-your-first-visual-novel/) or [choices](/renpy-tutorials/choices-and-branching/).")

R("nvl-mode-for-narration", "NVL mode: full-screen text for novel-style narration in Ren'Py", C, "Intermediate", 15,
  "Switch from the bottom textbox to full-screen novel text for heavy narration.",
  ["What NVL mode is", "Defining NVL characters", "Clearing the page and mixing styles"],
  [("What NVL is", "ADV mode (the default) shows one line at a time in a box at the bottom. NVL mode fills the screen with a page of text, like a book. It suits narration-heavy or long scenes. You can switch between them in the same game."),
   ("Define NVL characters", "", """define narrator_nvl = Character(None, kind=nvl)
define e_nvl = Character("Eileen", kind=nvl, color="#c8ffc8")

label diary:
    scene bg desk
    narrator_nvl "Dear diary. Today I finally went to the old library."
    e_nvl "It smelled of dust and cedar."
    nvl clear
    narrator_nvl "The page turned, but there was no writing."
""", "Ren'Py", "`nvl clear` ends the current page. Text appears on the same page until you clear it or it is full."),
   ("Mix with normal dialogue", "A character defined without `kind=nvl` goes back to the textbox. Use NVL for the diary or prologue and ADV for the rest. Menus work inside NVL too: use `menu:` as usual and the choices appear on the NVL page.")],
  fix=[("Text stays on the page forever", "Add `nvl clear` between pages."),
       ("NVL looks wrong with my background", "Edit `screen nvl` in `screens.rpy` and make its background semi-transparent.")],
  done="Two styles in one project. Next: [customise the GUI](/renpy-tutorials/customise-gui-and-fonts/).")
