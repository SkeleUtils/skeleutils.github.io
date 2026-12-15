# Ren'Py tutorials, part 3.
S, C, P, F = "Start here", "Story and characters", "Choices and systems", "Polish and ship"

R("phone-text-message-screen", "A phone text-message chat screen in Ren'Py", C, "Intermediate", 25,
  "Show a conversation as chat bubbles on a phone, one message at a time.",
  ["A list of messages kept in a variable", "A `screen` that draws the bubbles", "Adding messages from the story"],
  [("Keep the messages in a list", "Store each message as a pair of sender and text. A list defined with `default` is saved and rolled back correctly:", """default chat = []

init python:
    def say_text(who, msg):
        chat.append((who, msg))
""", "Ren'Py", "`chat.append(...)` changes a list in place, and Ren'Py tracks that for rollback when the list is created with `default`."),
   ("Draw the bubbles", "", """screen phone():
    frame:
        xalign 0.5 yalign 0.5
        xsize 520 ysize 900
        background "#111"
        viewport:
            mousewheel True
            yinitial 1.0
            vbox:
                spacing 14
                for who, msg in chat:
                    frame:
                        xmaximum 400
                        padding (18, 12)
                        if who == "me":
                            xalign 1.0
                            background Solid("#2b7cff")
                        else:
                            xalign 0.0
                            background Solid("#333")
                        text msg size 28 color "#fff"
""", "Ren'Py", "`yinitial 1.0` starts the viewport scrolled to the bottom so the newest message is visible."),
   ("Use it in the story", "Show the screen once, then add messages with a pause between them:", """label text_scene:
    show screen phone
    $ say_text("her", "Are you coming tonight?")
    pause 1.0
    $ say_text("me", "Wouldn't miss it.")
    pause 1.0
    menu:
        "Reply: See you at eight":
            $ say_text("me", "See you at eight.")
        "Reply: I might be late":
            $ say_text("me", "I might be late, sorry.")
    pause 1.0
    hide screen phone
    return
""", "Ren'Py", "Screens that are shown with `show screen` redraw when a variable they read changes, so you do not need to hide and show the screen after each message.")],
  fix=[("The newest message is cut off", "Keep `yinitial 1.0` and make the viewport taller than the content area, or add `spacing` and `padding` to the last frame."),
       ("Names in `who` do not match", "The comparison `who == \"me\"` is case-sensitive. Use the same string everywhere.")],
  done="A chat screen for any modern-day story. See also [NVL mode](/renpy-tutorials/nvl-mode-for-narration/).")

R("side-images-and-layered-sprites", "Side images and layered sprites (outfits and expressions) in Ren'Py", C, "Intermediate", 25,
  "Show a small face next to the dialogue, and combine outfits and expressions without drawing every combination.",
  ["Side images tied to a character", "`layeredimage` with groups of attributes", "Showing and changing attributes"],
  [("Side images", "A side image is a small portrait shown next to the textbox. Link it to a character with the `image` argument and name the images `side tag attribute`:", """define e = Character("Eileen", image="eileen")

image side eileen happy = "eileen_face_happy.png"
image side eileen sad = "eileen_face_sad.png"

label start:
    show eileen happy
    e "The portrait follows the sprite's expression."
""", "Ren'Py", "Side images use the attributes you show on the full sprite. Check your GUI file: the side image position is set by `gui.side_image_...` styles in `screens.rpy`."),
   ("Layered images", "Instead of one PNG for every outfit and face, draw layers and let Ren'Py combine them. Put the files in `game/images` and use the same canvas size for each:", """layeredimage eileen:
    always "eileen_base.png"

    group outfit:
        attribute casual default "eileen_casual.png"
        attribute formal "eileen_formal.png"

    group face:
        attribute happy default "eileen_face_happy.png"
        attribute sad "eileen_face_sad.png"
        attribute angry "eileen_face_angry.png"
""", "Ren'Py", "Three outfits and five faces is eight layers instead of fifteen full images."),
   ("Show attributes", "Name only the attributes that change. The rest stay as they were:", """label scene1:
    show eileen casual happy
    e "Good morning."
    show eileen sad
    e "Then I saw the news."
    show eileen formal
    e "I changed for the meeting."
""", "Ren'Py", "`show eileen sad` changes only the face group because `sad` belongs to the `face` group.")],
  fix=[("Layers do not line up", "Every layer image must be exported at the same canvas size with the character in the same position, with transparent padding."),
       ("`Unknown attribute` error", "The attribute you showed does not exist in any group. Check spelling in the `layeredimage` block.")],
  done="Many looks, few files. Back to [characters and sprites](/renpy-tutorials/characters-sprites-and-backgrounds/).")

R("point-and-click-scenes", "Clickable scenes and point-and-click exploration in Ren'Py", P, "Intermediate", 25,
  "Let the player click objects in a room, with hover effects, and track what they have seen.",
  ["`imagebutton` for clickable hotspots", "`call screen` to wait for a click", "Remembering which items are done"],
  [("A room screen", "Put `door_idle.png`, `door_hover.png`, `desk_idle.png` and `desk_hover.png` in `game/images`. Position each with `xpos` and `ypos`:", """screen room():
    add "bg room"

    imagebutton:
        idle "door_idle.png"
        hover "door_hover.png"
        xpos 1500 ypos 280
        focus_mask True
        action Jump("look_door")

    imagebutton:
        idle "desk_idle.png"
        hover "desk_hover.png"
        xpos 400 ypos 600
        focus_mask True
        action Jump("look_desk")
""", "Ren'Py", "`focus_mask True` makes only the non-transparent pixels respond, so the hotspot matches the shape of the object."),
   ("The exploration loop", "`call screen` pauses the story until an action runs. Each hotspot jumps to a label that ends by returning to the room:", """default seen_desk = False
default seen_door = False

label room_loop:
    call screen room

label look_desk:
    "A note: 'The key is under the plant.'"
    $ seen_desk = True
    jump room_loop

label look_door:
    if seen_desk:
        "You find the key and leave. Escaped!"
        return
    "The door is locked."
    jump room_loop
""", "Ren'Py"),
   ("Hide what is finished", "Wrap a hotspot in `if not seen_desk:` inside the screen to remove it, or switch to a different image. For a hint system, add a `textbutton \"Hint\"` that calls a label with a clue.")],
  fix=[("The hotspot does nothing", "Check the label name inside `Jump(\"...\")` exactly matches the label."),
       ("Clicks land in the wrong place", "`xpos` and `ypos` are in the game's coordinate space (for example 1920×1080), not the picture's size. Check `gui.init`.")],
  done="Simple adventure-game scenes inside a visual novel. Try [stat checks](/renpy-tutorials/stat-checks-and-dice-rolls/) next.")

R("translate-your-visual-novel", "Translate your visual novel into other languages in Ren'Py", F, "Intermediate", 20,
  "Use Ren'Py's built-in translation system and let players switch language in preferences.",
  ["Marking strings for translation", "Generating translation files from the launcher", "A language selector"],
  [("Mark interface strings", "Dialogue is translated automatically. Interface strings you write in Python or screens must be wrapped in `_()`:", """screen shop():
    text _("Gold: [gold]")
    textbutton _("Buy potion") action Jump("buy")

define config.name = _("My Visual Novel")
""", "Ren'Py", "The default GUI screens already use `_()`."),
   ("Generate translation files", "In the launcher choose **Generate Translations** and type a language name such as `french`. Ren'Py creates `game/tl/french/` with files that list every line in your script. Translate the strings inside them without touching the originals:", """translate french intro_a1b2c3d4:

    # e "Welcome to my first visual novel."
    e "Bienvenue dans mon premier roman visuel."
""", "Ren'Py", "Leave the commented original in place. The hash in the label is generated; do not edit it."),
   ("Let players choose", "Add buttons to the preferences screen:", """    textbutton "English" action Language(None)
    textbutton "Français" action Language("french")
""", "Ren'Py", "Non-Latin languages need a font that supports them. Set it per language with `translate japanese style default: font \"fonts/NotoSansJP.ttf\"`.")],
  fix=[("Some lines stay in English", "Those lines changed after generating the files. Run **Generate Translations** again, which adds the new lines without overwriting."),
       ("Text appears as squares", "The font has no glyphs for the language. Add a suitable font and apply it with a `translate ... style` block.")],
  done="A game that reaches more readers. Finish with [releasing it](/renpy-tutorials/release-on-pc-android-and-web/).")

R("voice-acting-and-lip-flap", "Voice acting, auto-voice and lip flap in Ren'Py", F, "Intermediate", 20,
  "Play recorded voice lines, auto-assign them by filename and animate a mouth while a character speaks.",
  ["The `voice` statement", "Automatic voice file names", "A simple mouth animation"],
  [("Play a voice line", "Put OGG files in `game/audio/voice/` and place `voice` before the line it belongs to:", """label start:
    voice "audio/voice/eileen_001.ogg"
    e "Welcome back."

    voice "audio/voice/eileen_002.ogg"
    e "I knew you would come."
""", "Ren'Py", "A voice stops when the player advances. The Voice volume slider in preferences controls it separately from music and sound."),
   ("Auto voice", "To avoid writing `voice` before every line, give each line a stable id and let Ren'Py find files by name:", """define config.auto_voice = "audio/voice/{id}.ogg"
""", "Ren'Py", "Run **Extract Dialogue** in the launcher to export script lines with their ids for the voice actor's recording list."),
   ("Lip flap", "Make a mouth-closed image and a mouth-open image, then switch between them depending on whether a voice is playing:", """image eileen talking = ConditionSwitch(
    "renpy.music.get_playing(channel='voice')", "eileen_open.png",
    "True", "eileen_closed.png")

define e = Character("Eileen", image="eileen")

label start:
    show eileen talking
    voice "audio/voice/eileen_001.ogg"
    e "Hello there."
""", "Ren'Py", "This is the simple approach: the mouth is open for the whole voice clip. For subtler results, switch images on a timer with an ATL animation."),
   ("Mix the audio", "Record at a consistent loudness and export mono OGG at a moderate bitrate. Test with the voice slider at half volume to make sure music does not drown the dialogue.")],
  fix=[("The voice is cut off", "Ren'Py stops the voice when the line ends. Use `voice sustain` on following lines if you want it to continue."),
       ("Auto voice does nothing", "File names must match the generated ids. Check the id in the extracted dialogue file.")],
  done="Voiced lines. Related: [music and sound](/renpy-tutorials/music-sound-and-transitions/).")

R("saves-rollback-and-autosave", "Saves, rollback and autosave explained in Ren'Py", F, "Intermediate", 20,
  "Understand what is saved, what rollback does and how to avoid save-breaking mistakes.",
  ["`default` vs `define` vs `persistent`", "How rollback works", "Autosave settings and updating a live game"],
  [("What is stored where", "- `default` variables are saved in each save file and rolled back.\n- `define` values are constants, set once at load, and not saved.\n- `persistent.x` is shared by all saves and not rolled back.\n- Variables set in `init python` are not saved unless they are created with `default`."),
   ("Rollback", "Scrolling the mouse wheel up undoes lines and choices. This works for any `default` variable and any Python object stored in one. It cannot undo changes to objects created with `define` or global Python variables, so a rollback after the player changes such state may get out of sync. Keep all game state in `default` variables.", """# Run something only once, even when rolled back past it
label first_time:
    $ renpy.block_rollback()
    "Past this line the player cannot roll back."
""", "Ren'Py", "Use `block_rollback` sparingly, for example before a big irreversible reveal or an input prompt."),
   ("Autosave", "Autosave is on by default. Tune it in `options.rpy`:", """define config.has_autosave = True
define config.autosave_frequency = 120
define config.autosave_slots = 5
define config.save_directory = "MyVisualNovel-1234567890"
""", "Ren'Py", "Set `config.save_directory` once, before release, and never change it, or players lose their saves."),
   ("Updating a released game", "Add new variables with `default` and Ren'Py gives them their default value when an old save loads. If you rename or remove variables, add an `after_load` label:", """label after_load:
    if not hasattr(store, "new_stat"):
        $ new_stat = 0
    return
""", "Ren'Py", "Ren'Py calls a label named `after_load` automatically after every load. Test an old save before every update.")],
  fix=[("A variable does not roll back", "It was created in an `init python` block or with `define`. Create it with `default`."),
       ("Old saves crash after an update", "A new variable has no value in an old save. Create it with `default`, or set it in the after-load label.")],
  done="Safer saves. Next: [customise the GUI](/renpy-tutorials/customise-gui-and-fonts/).")
