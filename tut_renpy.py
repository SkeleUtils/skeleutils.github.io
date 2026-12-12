# Ren'Py visual novel tutorials, part 1. Loaded by more_tutorials.py (R = register a Ren'Py tutorial).
S, C, P = "Start here", "Story and characters", "Choices and systems"

R("make-your-first-visual-novel", "Make your first visual novel in Ren'Py (free, 20 minutes)", S, "Beginner", 20,
  "Install Ren'Py, create a project, write a short scene with a choice and run it. No programming needed.",
  ["How to install Ren'Py and create a project", "The structure of a `.rpy` script file", "Dialogue, a menu with choices and an ending"],
  [("Install Ren'Py and create a project", "Download the Ren'Py SDK from the official site, unzip it anywhere and run `renpy` (Windows: `renpy.exe`). In the launcher choose **Create New Project**, pick a name and a screen size (1920×1080 is a good default), then pick a colour theme. Select your project and click **Launch Project** to see the built-in sample."),
   ("Open the script", "In the launcher click **script.rpy** under *Edit File*. It opens in your text editor (the launcher offers to download one if you have none). Delete everything after `label start:` so you begin clean. Ren'Py scripts are plain text and **indentation matters**: use 4 spaces and never mix tabs and spaces.", """define e = Character("Eileen", color="#c8ffc8")

label start:

    e "Welcome to my first visual novel."
    e "Every line of dialogue is just a character name and some text in quotes."

    return
""", "Ren'Py", "`define` runs once when the game loads. `label start:` is where the story begins. `return` at the end of the story takes the player to the main menu."),
   ("Add a choice", "A `menu:` shows buttons. Each button is a quoted line followed by an indented block that runs when the player picks it:", """label start:

    e "Do you want to hear a secret?"

    menu:
        "Yes, tell me":
            e "I secretly love rainy days."
            jump after_secret

        "No thanks":
            e "Fair enough. Some things stay secret."
            jump after_secret

label after_secret:

    e "Thanks for playing."
    return
""", "Ren'Py", "`jump` moves to another label. Both choices jump to the same place, which is how branches rejoin."),
   ("Run it", "Save the file, go back to the launcher and click **Launch Project**. Press **Shift+R** while the game is running to reload your script instantly, which makes writing much faster. Press **Shift+D** for the developer menu, and **Shift+O** for the console.")],
  fix=[("`IndentationError` or `expected statement`", "Every line inside a label or menu must be indented by the same number of spaces. Make your editor insert spaces when you press Tab."),
       ("My text shows `[something]` or disappears", "Square brackets and curly braces are special in Ren'Py text. Write `[[` for a literal `[` and `{{` for a literal `{`."),
       ("The game says it cannot find the label", "Label names are case-sensitive and cannot contain spaces. `label after_secret:` and `jump after_secret` must match exactly.")],
  faq=[("Do I need to know programming to use Ren'Py?", "No. A basic visual novel is just dialogue lines, scenes and menus. Python is only needed for extra systems like stats and minigames."),
       ("Is Ren'Py really free?", "Yes. It is free and open source, and you can sell games made with it. Check the official site for the current licence terms.")],
  done="A tiny playable story with a branching choice. Next: [characters, sprites and backgrounds](/renpy-tutorials/characters-sprites-and-backgrounds/).")

R("characters-sprites-and-backgrounds", "Characters, sprites and backgrounds in Ren'Py", S, "Beginner", 20,
  "Add background images, character sprites with expressions, positions and simple transitions.",
  ["Where image files go and how Ren'Py names them", "`scene`, `show` and `hide`", "Positions, expressions and transitions"],
  [("Put images in `game/images`", "Open your project folder (the launcher has an **images** button) and drop files into `game/images`. Ren'Py turns file names into image names automatically: `bg room.png` becomes the image `bg room`, and `eileen happy.png` becomes `eileen happy`. Use PNG with transparency for sprites and JPG or WebP for large backgrounds."),
   ("Scene, show, hide", "`scene` clears the screen and sets a background. `show` adds a sprite. `hide` removes it:", """define e = Character("Eileen", color="#c8ffc8")

label start:

    scene bg room
    with fade

    show eileen happy
    e "Hi! This is my room."

    show eileen sad
    e "It is a bit messy today."

    hide eileen
    with dissolve

    return
""", "Ren'Py", "`with fade` and `with dissolve` are transitions applied to the change on the line above. `show eileen sad` replaces `eileen happy` because they share the tag `eileen`."),
   ("Position sprites", "Sprites appear in the centre by default. Use `at left`, `at right` or `at center` to place them. Two characters can talk at once:", """    show eileen happy at left
    show lucas normal at right
    with dissolve

    e "Look who showed up."
    show lucas smile at right
    l "Sorry I'm late."
""", "Ren'Py", "Define `l` the same way as `e` with `define l = Character(\"Lucas\", color=\"#ffd9a0\")`."),
   ("Declare images manually (optional)", "If you want names that differ from file names, use `image`:", """image bg park = "backgrounds/park_evening.jpg"
image eileen happy = "sprites/eileen_01.png"

# a quick coloured background while you test
image bg black = "#000"
""", "Ren'Py", "Put these lines at the top of the file, outside any label."),
   ("Make a sprite move", "Transforms animate sprites. This one slides in from the left:", """transform slide_in:
    xalign 0.0
    ease 0.5 xalign 0.2

label start:
    scene bg room
    show eileen happy at slide_in
    e "I slid in!"
""", "Ren'Py")],
  fix=[("`Image 'eileen happy' not found`", "Check the file is in `game/images`, the name has a space (not an underscore) and the extension is `.png`, `.jpg` or `.webp`. Restart the game or press **Shift+R** after adding files."),
       ("The sprite is too big or too small", "Resize the PNG to your game height (for 1080p, around 900–1000 px tall for a full body) or use `zoom 0.5` in a transform."),
       ("Old character stays on screen", "A new `scene` wipes everything. Otherwise use `hide name` or show a different image with the same tag.")],
  done="Backgrounds, sprites and transitions. Next: [choices and branching](/renpy-tutorials/choices-and-branching/).")

R("choices-and-branching", "Choices and branching stories in Ren'Py", P, "Beginner", 20,
  "Build menus with consequences, branches that rejoin and nested choices without losing track of your story.",
  ["How `menu` blocks work", "Branches that rejoin vs branches that split", "How to keep a branching story manageable"],
  [("A menu with a prompt", "Put a line of dialogue or narration before the choices and it stays on screen while the player chooses:", """label cafe:

    e "Where should we sit?"

    menu:
        e "Pick a table."

        "By the window":
            e "Good call. The light is lovely."
            jump cafe_talk

        "In the corner":
            e "Nice and quiet."
            jump cafe_talk

label cafe_talk:
    e "So, tell me about yourself."
""", "Ren'Py"),
   ("Split a story into labels", "Keep each scene in its own label and use `jump` (go there and never come back) or `call` (go there and come back at `return`). Branch labels make big stories easy to read:", """label day1:
    "The morning is bright."
    menu:
        "Go to school":
            jump school
        "Skip class":
            jump park

label school:
    "You meet Lucas at the gate."
    jump day1_evening

label park:
    "You find a quiet bench."
    jump day1_evening

label day1_evening:
    "The day ends."
    return
""", "Ren'Py", "Both branches rejoin at `day1_evening`. That keeps the amount of writing small while still giving the player a sense of choice."),
   ("Hide a choice until it is earned", "A menu option can have an `if` condition. It only appears when the condition is true:", """default has_key = False

label hall:
    menu:
        "Open the door" if has_key:
            "The door swings open."
        "Look for a key":
            $ has_key = True
            "You find a small brass key."
            jump hall
        "Go home":
            return
""", "Ren'Py", "The `default` line creates a variable that is saved with the game. More in [variables and affection points](/renpy-tutorials/variables-and-affection-points/)."),
   ("Plan before you write", "Sketch the story on paper as boxes and arrows before you write script. A good rule is: **few big choices that change the ending, many small choices that change a line or two of dialogue**. Writing every branch as a separate storyline makes the work explode.")],
  fix=[("I get `menu: no choices`", "A menu needs at least one option with a block under it. Check the indentation of each quoted choice and of its block."),
       ("The story ran off the end and the game quit", "A label with no `jump` or `return` continues into whatever comes next in the file. End each branch with `jump` or `return`.")],
  done="Real branching. Next: [variables and affection points](/renpy-tutorials/variables-and-affection-points/).")

R("variables-and-affection-points", "Variables and affection points in Ren'Py", P, "Beginner", 20,
  "Track relationship points, flags and the player's name, and make later scenes react to earlier choices.",
  ["`default` vs `define` vs `$`", "Counting points and testing them with `if`", "Using values inside dialogue"],
  [("Create variables with `default`", "Use `default` for anything that changes while playing so it is saved and rolled back correctly. Use `define` for constants that never change.", """define max_trust = 5

default trust = 0
default met_lucas = False
default player_name = "Alex"
""", "Ren'Py", "Put them at the top of `script.rpy`, outside any label."),
   ("Change a variable", "A line starting with `$` runs one Python statement:", """label talk:
    menu:
        e "How was your weekend?"

        "I stayed in and read":
            $ trust += 1
            e "That sounds peaceful."
        "I partied all night":
            $ trust -= 1
            e "Oh. Good for you, I guess."
""", "Ren'Py"),
   ("React to the value", "Use `if`, `elif` and `else`:", """label evening:
    if trust >= 3:
        e "I have really enjoyed getting to know you."
    elif trust >= 1:
        e "You're alright."
    else:
        e "I think we want different things."
""", "Ren'Py"),
   ("Show values in text", "Put a variable in square brackets inside any dialogue string:", """    e "Nice to meet you, [player_name]."
    "You now have [trust] trust points."
""", "Ren'Py", "Ask for the name with `$ player_name = renpy.input(\"What's your name?\").strip() or \"Alex\"` and a character defined with `Character(\"[player_name]\")`. Read [text effects and custom names](/renpy-tutorials/text-effects-and-custom-name/)."),
   ("A debug trick", "While you build, show the current value on screen so you can test endings fast. Add this to the bottom of `screens.rpy` (or your own file):", """screen debug_trust():
    text "trust: [trust]" size 22 xalign 1.0 yalign 0.0

init python:
    config.overlay_screens.append("debug_trust")
""", "Ren'Py", "Remove the last line before you release.")],
  fix=[("`NameError: name 'trust' is not defined`", "You used a variable before creating it. Add `default trust = 0` at the top of the file."),
       ("My variable resets after loading a save", "Make sure it is created with `default`, not `define`. Variables made with `define` are not stored in saves.")],
  done="Stats and flags. Next: [multiple endings](/renpy-tutorials/multiple-endings-and-flags/).")

R("multiple-endings-and-flags", "Multiple endings and story flags in Ren'Py", P, "Intermediate", 25,
  "Decide the ending from the player's choices, show an endings screen and remember which endings were seen.",
  ["Choosing an ending with conditions", "Flags for key story events", "Remembering endings between playthroughs with `persistent`"],
  [("Collect the data", "Use a few flags for big moments and one or two numbers for relationships:", """default trust_eileen = 0
default trust_lucas = 0
default saved_the_cat = False
""", "Ren'Py"),
   ("Pick an ending", "Order your checks from most special to least special, so the best endings are tested first:", """label finale:

    if trust_eileen >= 4 and saved_the_cat:
        jump ending_true
    elif trust_eileen > trust_lucas:
        jump ending_eileen
    elif trust_lucas > trust_eileen:
        jump ending_lucas
    else:
        jump ending_alone

label ending_true:
    "You and Eileen, and one very smug cat."
    $ persistent.ending_true = True
    jump credits

label ending_alone:
    "You walk home alone, thinking."
    $ persistent.ending_alone = True
    jump credits

label credits:
    "THE END"
    return
""", "Ren'Py"),
   ("Remember endings across games", "`persistent` stores values outside of save files. Use it for endings seen, unlocked galleries and settings:", """label ending_menu:
    scene black
    if persistent.ending_true:
        "Ending 1: True ending - unlocked"
    else:
        "Ending 1: ???"
    if persistent.ending_alone:
        "Ending 2: Alone - unlocked"
    else:
        "Ending 2: ???"
    return
""", "Ren'Py", "Persistent values that were never set read as `None`, which counts as false, so you do not need to declare them first."),
   ("Test every ending quickly", "Use the developer console (**Shift+O**) while the game runs: type `trust_eileen = 5` and press Enter to jump to the numbers you need. You can also write `jump ending_true` in the console to test a scene without playing the whole story.")],
  fix=[("The wrong ending plays", "`if/elif` tests run top to bottom and stop at the first true one. Put the strictest condition first."),
       ("Endings screen forgets everything", "Use `persistent.something`, not a normal variable. Normal variables belong to one save file.")],
  done="Multiple endings with a tracker. See the polished version in [custom screens and menus](/renpy-tutorials/custom-screens-and-menus/).")

R("music-sound-and-transitions", "Music, sound effects and transitions in Ren'Py", S, "Beginner", 15,
  "Play background music, fade between tracks, trigger sound effects and use the built-in screen transitions.",
  ["`play music`, `queue`, `stop` and fadeouts", "Sound effects on their own channel", "Transitions: `dissolve`, `fade`, `moveinleft` and more"],
  [("Put audio in `game/audio`", "Use OGG, MP3 or WAV. OGG is the best size/quality compromise for music. Keep sound files short and music files looped."),
   ("Play and stop music", "", """label start:
    play music "audio/theme.ogg" fadein 1.0
    scene bg room
    e "Music is on."

    stop music fadeout 2.0
    play music "audio/tense.ogg" fadein 2.0
    e "...and now it is tense."
""", "Ren'Py", "Music loops by default. Use `play music \"x.ogg\" noloop` for a stinger."),
   ("Sound effects and ambience", "Sound effects use their own channel, so they never cut your music:", """    play sound "audio/door.ogg"
    "The door slams."

    play ambient "audio/rain.ogg" loop
""", "Ren'Py"),
   ("Transitions", "Put `with` on its own line to apply a transition to the previous change:", """    scene bg street
    with fade          # fade to black and back

    show eileen happy
    with dissolve      # cross-fade the new sprite in

    scene bg school
    with Dissolve(1.5) # a custom length
""", "Ren'Py", "Other built-ins include `moveinleft`, `moveinright`, `pixellate`, `wiperight` and `slideawayleft`."),
   ("Let the player change volume", "Ren'Py's default preferences screen already has sliders for music, sound and voice. Defaults can be changed in `options.rpy`: `define config.default_music_volume = 0.7`.")],
  fix=[("Music does not play", "Check the path is relative to the `game` folder, e.g. `\"audio/theme.ogg\"`, and that the extension matches the file."),
       ("Music restarts every scene", "Do not call `play music` with the same file again. Ren'Py keeps looping, so only play when you change track.")],
  done="A soundtrack and transitions. Next: [text effects and the player's name](/renpy-tutorials/text-effects-and-custom-name/).")

R("text-effects-and-custom-name", "Text effects, narration and asking for the player's name", C, "Beginner", 15,
  "Italics, pauses, text speed, a narrator, thought lines and a name input.",
  ["Text tags like `{i}`, `{w}` and `{cps}`", "Narration vs character voices", "Asking for and using a custom name"],
  [("Text tags", "Curly-brace tags format your text for part of a line:", """    e "This is {b}bold{/b}, this is {i}italic{/i} and this is {color=#f66}red{/color}."
    e "Wait for it...{w} there it is!"
    e "{cps=15}Slow, dramatic text.{/cps} {cps=60}Fast text!{/cps}"
    e "A line that continues on its own{nw}"
""", "Ren'Py", "`{w}` waits for a click. `{nw}` moves on without waiting. `{p}` starts a new paragraph on a click."),
   ("Narration and thoughts", "A line with no character name is narration. Make a thought style with a character that has no name and an italic look:", """define thought = Character(None, what_italic=True, what_color="#cfd8ff")

label start:
    "It was a quiet morning."
    thought "I wonder what she's thinking."
""", "Ren'Py"),
   ("Ask for the player's name", "", """default player_name = "Alex"
define mc = Character("[player_name]", color="#9ad1ff")

label start:
    python:
        player_name = renpy.input("What is your name?", length=16)
        player_name = player_name.strip() or "Alex"

    e "Nice to meet you, [player_name]."
    mc "Likewise."
""", "Ren'Py", "`length=16` limits the number of characters. The `or \"Alex\"` gives a fallback if the box is empty."),
   ("Different font, different mood", "You can give a character its own look with `what_font`, `what_size` and `who_color` arguments. Place a font file in `game/fonts/` and use `what_font=\"fonts/Handwriting.ttf\"`. A single odd character (a ghost, a robot) with its own font makes dialogue instantly more readable.")],
  fix=[("Brackets or braces cause weird errors", "Write `[[` and `{{` to show real brackets and braces."),
       ("Name input is blank", "`renpy.input` returns an empty string if the player presses Enter immediately. Use the fallback shown above.")],
  done="Better text and a named hero. Next: [chapters and story structure](/renpy-tutorials/chapters-and-story-structure/).")
