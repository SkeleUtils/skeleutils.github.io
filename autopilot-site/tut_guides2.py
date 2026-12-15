# How-to guides, part 2: developer, text, QR and security tools.
def _g(slug, title, track, mins, summary, tool, steps, fix, faq=None, level="Beginner"):
    GU(slug, title, track, level, mins, summary,
       ["What the tool does and when to use it", "The exact steps, start to finish", "How to fix the common problems"],
       steps, fix=fix, faq=faq or [],
       done="Open the tool: [%s](%s). More in the [how-to guides](/guides/)." % (tool[0], tool[1]))

DEV, QR = "Developer tools", "QR codes and security"

_g("how-to-format-and-validate-json", "How to format, minify and validate JSON", DEV, 3,
   "Pretty-print messy JSON, find the exact syntax error and minify it for production.", ("JSON Formatter", "/json-formatter/"),
   [("Paste your JSON", "Open the [JSON Formatter](/json-formatter/) and paste the text. If it is invalid, the tool shows the exact error so you can see where it breaks."),
    ("Format or minify", "Choose an indent (2 spaces, 4 spaces or a tab) and click **Format** to make it readable. Click **Minify** to remove whitespace for smaller files, such as API responses or configs."),
    ("Fix the common errors", "The usual causes of invalid JSON: a trailing comma after the last item, single quotes instead of double quotes, unquoted keys, comments (JSON has none) and a missing bracket. Fix the line the tool reports, then format again.")],
   [("Unexpected token", "Look at the character just before the position in the message. It is often a stray comma or quote."),
    ("It works in my code but not here", "Your code may accept relaxed JSON (comments, trailing commas). Standard JSON does not.")],
   [("Is my data sent anywhere?", "No. Formatting runs in your browser.")])

_g("how-to-test-regular-expressions", "How to test and debug a regular expression", DEV, 6,
   "Write a regex with live match highlighting and learn the pieces that matter most.", ("Regex Tester", "/regex-tester/"),
   [("Enter a pattern and some text", "Open the [Regex Tester](/regex-tester/), type a pattern and paste sample text. Matches are highlighted as you type, and capture groups are listed. The tester uses JavaScript regex syntax."),
    ("Learn the main parts", "- `.` any character, `\\d` a digit, `\\w` a word character, `\\s` whitespace\n- `*` zero or more, `+` one or more, `?` optional, `{3}` exactly three\n- `^` start, `$` end, `[abc]` any of a, b, c, `(a|b)` a or b\n- `( )` capture group\n- Flags: `g` all matches, `i` ignore case, `m` multiline\n\nExample: `^\\d{3}-\\d{4}$` matches `555-1234`."),
    ("Test the edge cases", "Add examples that should match and examples that should not. Check empty strings, extra spaces and long lines. Be careful with nested quantifiers like `(a+)+`, which can freeze on bad input.")],
   [("My pattern matches too much", "`.*` is greedy and takes as much as it can. Use `.*?` to take as little as possible, or a more specific class."),
    ("It does not match across lines", "Add the `m` flag for `^` and `$`, and use `[\\s\\S]` to match newlines.")],
   level="Intermediate")

_g("how-to-decode-a-jwt", "How to decode a JWT and read its claims", DEV, 3,
   "Inspect the header and payload of a JSON Web Token, and understand what it does and does not prove.", ("JWT Decoder", "/jwt-decoder/"),
   [("Paste the token", "Open the [JWT Decoder](/jwt-decoder/) and paste the token, the three-part string separated by dots. Header, payload and signature are shown."),
    ("Read the claims", "Common claims: `sub` (the subject, often a user id), `iat` (issued at), `exp` (expiry), `iss` (issuer) and `aud` (audience). Times are Unix timestamps, so convert them with the [timestamp converter](/guides/how-to-convert-unix-timestamps/)."),
    ("Know what decoding does not do", "Decoding only reads the Base64 text. It does **not** verify the signature, so a decoded token is not proof that it is genuine. Verification needs the secret or public key on your server.")],
   [("Invalid token", "A JWT has exactly three dot-separated parts. Remove spaces and the `Bearer ` prefix."),
    ("Is it safe to paste a real token?", "Decoding runs in your browser. Still, treat live tokens like passwords, and use expired or test tokens when you can.")],
   level="Intermediate")

_g("how-to-convert-unix-timestamps", "How to convert Unix timestamps to dates and back", DEV, 3,
   "Turn epoch seconds or milliseconds into a readable date, and the other way.", ("Unix Timestamp Converter", "/unix-timestamp-converter/"),
   [("What a Unix timestamp is", "It is the number of seconds since 1 January 1970 UTC. JavaScript and many APIs use **milliseconds** instead, which is 1,000 times larger. A 10-digit number is seconds, and a 13-digit number is milliseconds."),
    ("Convert", "Open the [Unix Timestamp Converter](/unix-timestamp-converter/). Paste a timestamp to see the date and time, or enter a date to get the timestamp."),
    ("Mind the time zone", "A timestamp is always UTC. The readable date depends on the time zone you display it in. Use the [time zone converter](/timezone-converters/) when you need to compare places.")],
   [("The date shows 1970", "You probably gave seconds where milliseconds are expected. Multiply by 1,000."),
    ("The date is in the far future", "You gave milliseconds where seconds are expected. Divide by 1,000.")])

_g("how-to-url-encode-and-decode", "How to URL encode and decode text", DEV, 2,
   "Make text safe for URLs, or read an encoded URL.", ("URL Encode / Decode", "/url-encode-decode/"),
   [("Why encode", "URLs allow only some characters. Spaces, `&`, `?`, `#` and non-English letters must be percent-encoded, like `%20` for a space."),
    ("Encode or decode", "Open [URL Encode / Decode](/url-encode-decode/), paste the text and choose encode or decode."),
    ("Use it correctly", "Encode each **value** in a query string, not the whole URL. If you encode the full address, the `:` and `/` characters get changed and the link breaks.")],
   [("I see %2520", "The text was encoded twice. Decode once to get `%20`."),
    ("A plus sign turned into a space", "In query strings `+` can mean space. Encode a literal plus as `%2B`.")])

_g("how-to-generate-a-uuid", "How to generate a UUID (and when to use one)", DEV, 2,
   "Create random unique IDs for databases, files and tests.", ("UUID Generator", "/uuid-generator/"),
   [("What a UUID is", "A UUID is a 128-bit identifier written like `550e8400-e29b-41d4-a716-446655440000`. Random (version 4) UUIDs are unique enough that you can create them anywhere without a central counter."),
    ("Generate", "Open the [UUID Generator](/uuid-generator/) and copy one or more."),
    ("Use them well", "UUIDs are good as database keys in distributed systems and as file names. They are not secret, so do not use them as passwords or security tokens. Use the [password generator](/guides/how-to-generate-a-strong-password/) for secrets.")],
   [("Random UUIDs slow down my database index", "Fully random keys scatter inserts. Consider time-ordered IDs if you have a large table."),
    ("Are two UUIDs ever the same?", "The chance for random version 4 UUIDs is astronomically small.")],
   level="Beginner")

_g("how-to-generate-a-hash", "How to generate a hash (MD5, SHA-256) and check a file", DEV, 3,
   "Create a checksum to verify a download or compare two pieces of text.", ("Hash Generator", "/hash-generator/"),
   [("What a hash is", "A hash is a fixed-length fingerprint of some data. The same input always gives the same hash, and any change gives a completely different one."),
    ("Generate it", "Open the [Hash Generator](/hash-generator/), enter your text and choose an algorithm. Compare the result with the checksum published by the download's author."),
    ("Choose the right one", "Use **SHA-256** or better for integrity checks. MD5 and SHA-1 are broken for security, but still show up as simple checksums. Never store passwords with a plain fast hash: use a password hashing function like bcrypt or Argon2.")],
   [("The hash does not match", "A single extra space or newline changes it. Check you hashed exactly the same text."),
    ("Can I reverse a hash?", "No. Hashes are one-way, though weak passwords can be guessed.")],
   level="Intermediate")

_g("how-to-compare-two-texts-diff", "How to compare two texts and see the differences", DEV, 2,
   "Find what changed between two versions of text, code or a config file.", ("Diff Checker", "/diff-checker/"),
   [("Paste both versions", "Open the [Diff Checker](/diff-checker/) and paste the original in one box and the changed version in the other."),
    ("Read the result", "Added and removed lines are highlighted. Scan the highlights instead of reading everything."),
    ("Clean up noise", "If every line is different, check for line-ending or whitespace changes. Use [remove duplicate lines](/remove-duplicate-lines/) or tidy the text first.")],
   [("The whole file is marked as changed", "Windows and Unix line endings differ. Normalize them in your editor."),
    ("I need to compare folders", "Use a command line tool like `diff -r` or your editor's compare feature.")])

_g("how-to-preview-markdown", "How to write and preview Markdown", DEV, 3,
   "Learn the basic Markdown syntax and see it rendered as you type.", ("Markdown Preview", "/markdown-preview/"),
   [("Open the preview", "Go to [Markdown Preview](/markdown-preview/) and start typing. The rendered result appears next to it."),
    ("Learn the basics", "`# Heading`, `## Subheading`, `**bold**`, `*italic*`, `- list item`, `1. numbered item`, `[text](url)`, `![alt](image-url)`, and triple backticks around code. Leave a blank line between paragraphs."),
    ("Copy it", "Copy the Markdown into GitHub, your README, a wiki or a static site. Different sites support slightly different extras like tables and task lists.")],
   [("My list does not render", "Leave a blank line before it and use consistent markers."),
    ("A line break is ignored", "End a line with two spaces, or leave a blank line for a new paragraph.")])

_g("how-to-convert-number-bases", "How to convert binary, decimal and hexadecimal", DEV, 3,
   "Switch between base 2, 8, 10 and 16, and understand how they relate.", ("Number Base Converter", "/number-base-converter/"),
   [("Know the digits", "Binary uses 0 and 1, octal 0 to 7, decimal 0 to 9 and hexadecimal 0 to 9 plus A to F. Hex is popular because one hex digit is exactly four bits: `FF` is `11111111`, which is 255."),
    ("Convert", "Open the [Number Base Converter](/number-base-converter/), enter a number and choose its base. All the other bases are shown."),
    ("Use it", "Hex shows up in color codes (`#FF8800`), memory addresses and file bytes. Check colors with the [Color Converter](/color-converter/).")],
   [("A letter makes it invalid", "Letters are only valid in base 11 and higher. In binary only 0 and 1 are allowed."),
    ("Negative numbers look odd in binary", "Computers use two's complement for negative integers, so the bit pattern depends on the number of bits.")])

_g("how-to-change-text-case", "How to change text case: camelCase, snake_case and more", DEV, 2,
   "Convert text between uppercase, lowercase, title case and programming cases.", ("Case Converter", "/case-converter/"),
   [("Paste your text", "Open the [Case Converter](/case-converter/) and paste your text."),
    ("Choose a case", "Pick UPPER, lower, Title Case, Sentence case, camelCase, PascalCase, snake_case or kebab-case, depending on what the tool offers."),
    ("Know where each case is used", "camelCase for JavaScript variables, PascalCase for classes and Unity C# types, snake_case for Python and GDScript, kebab-case for URLs and CSS classes.")],
   [("Acronyms look odd in camelCase", "Decide a rule, like `parseHtml` or `parseHTML`, and be consistent."),
    ("Title Case lowercases small words wrongly", "Fix words like \"of\" and \"the\" by hand, since style guides differ.")])

_g("how-to-count-words-and-characters", "How to count words, characters and reading time", DEV, 2,
   "Check the length of an essay, a tweet, a meta description or an app store listing.", ("Word Counter", "/word-counter/"),
   [("Paste your text", "Open the [Word Counter](/word-counter/) and paste or type."),
    ("Read the counts", "You get words, characters (with and without spaces), sentences and paragraphs."),
    ("Know the targets", "Meta descriptions are about 150 to 160 characters, page titles about 50 to 60, and a short social post depends on the network. Use the [character counter](/character-counter/) for exact limits, and the [typing speed test](/typing-speed-test/) to find your own words per minute.")],
   [("The count differs from my word processor", "Tools treat hyphens, numbers and symbols differently. Small differences are normal."),
    ("I need reading time", "Divide the word count by about 200 to 250 words per minute.")])

_g("how-to-check-color-contrast", "How to check color contrast for accessible text", DEV, 3,
   "Make sure your text is readable against its background and passes WCAG.", ("Contrast Checker", "/contrast-checker/"),
   [("Enter two colors", "Open the [Contrast Checker](/contrast-checker/) and enter the text color and the background color. Use the [Color Converter](/color-converter/) if you have RGB values instead of HEX."),
    ("Read the ratio", "WCAG asks for at least **4.5:1** for normal text and **3:1** for large text (about 24 px, or 19 px bold). Higher is easier to read."),
    ("Fix failures", "Darken the text or lighten the background until it passes. Check placeholder text, disabled buttons and text on images as well, since those fail often.")],
   [("Brand color fails on white", "Use a darker shade of the brand color for text and keep the lighter one for decoration."),
    ("It passes but still looks hard to read", "Thin fonts and small sizes need more contrast than the minimum.")])

_g("how-to-look-up-http-status-codes", "HTTP status codes explained: 200, 301, 404, 500 and more", DEV, 4,
   "What the main response codes mean and what to do when you see them.", ("HTTP Status Codes", "/http-status-codes/"),
   [("The five groups", "**1xx** informational, **2xx** success, **3xx** redirect, **4xx** the client made a mistake, **5xx** the server failed. The first digit tells you who to blame."),
    ("The ones you will meet", "- **200 OK**: it worked.\n- **301 / 302**: redirect, permanent or temporary.\n- **400 Bad Request**: the request is malformed.\n- **401 Unauthorized**: you need to log in.\n- **403 Forbidden**: you are logged in but not allowed.\n- **404 Not Found**: no page at that address.\n- **429 Too Many Requests**: you hit a rate limit.\n- **500 Internal Server Error**: the server crashed.\n- **503 Service Unavailable**: the server is overloaded or down."),
    ("Look up any code", "Use the [HTTP Status Codes reference](/http-status-codes/) for the full list with explanations.")],
   [("404 on a page that exists", "Check the URL's capital letters and trailing slash. On GitHub Pages file names are case-sensitive."),
    ("403 from a script but not the browser", "The server may block unknown user agents, or you may be missing an API key.")])

_g("how-to-make-a-qr-code", "How to make a QR code for free (no expiry, no tracking)", QR, 3,
   "Create a QR code for a link or text that never expires.", ("QR Code Generator", "/qr-code-generator/"),
   [("Enter the content", "Open the [QR Code Generator](/qr-code-generator/) and enter a URL or text. Short URLs make simpler, easier-to-scan codes."),
    ("Choose size and error correction", "Pick a size (256, 512 or 1024 px) and an error correction level. Higher levels survive scuffs and logos but make the code denser. For print, use the largest size and keep a blank margin around the code."),
    ("Test before you print", "Scan the code with at least two phones from the distance people will use. Static codes like these contain the data itself, so they work forever and cannot be tracked or switched off.")],
   [("It will not scan", "Increase the contrast (dark on light), enlarge it and keep the margin. Do not invert colors, since many scanners do not read them."),
    ("I want to change the link later", "A static code cannot change. Point it at a short link that you control.")])

_g("how-to-make-a-wifi-qr-code", "How to make a Wi-Fi QR code so guests can join", QR, 3,
   "Let people connect to your Wi-Fi by scanning instead of typing the password.", ("Wi-Fi QR Code Generator", "/wifi-qr-code-generator/"),
   [("Enter your network details", "Open the [Wi-Fi QR Code Generator](/wifi-qr-code-generator/) and enter the network name (SSID), the password and the security type (WPA/WPA2 for most home networks)."),
    ("Generate and print", "Download or print the code and put it where guests can see it, like the fridge or a frame."),
    ("Scan to test", "Open the camera on a phone and scan it. It should offer to join the network. The code is made in your browser, so the password is not sent anywhere.")],
   [("The phone says wrong password", "Check for typos and capital letters, and that the security type matches your router."),
    ("Hidden network", "Tick the hidden network option if the tool offers it.")])

_g("how-to-scan-a-qr-code-from-an-image", "How to scan a QR code from a picture or screenshot", QR, 2,
   "Read a QR code from an image file or your camera without installing an app.", ("QR Code Scanner", "/qr-code-scanner/"),
   [("Open the scanner", "Go to the [QR Code Scanner](/qr-code-scanner/) and allow the camera, or upload a picture of the code."),
    ("Read the result", "The decoded text or link appears. Look at it before you open it."),
    ("Stay safe", "QR codes can hide malicious links. Check the address, especially on stickers placed on posters or parking meters, and never enter passwords on a page you reached from an unknown code.")],
   [("It cannot find the code", "Crop the screenshot to the QR code, make sure it is sharp and not too small."),
    ("The camera does not start", "Allow camera access in the site settings, and use HTTPS.")])

_g("how-to-generate-a-strong-password", "How to generate a strong password (and keep it safe)", QR, 3,
   "Create long random passwords and the habits that make them useful.", ("Password Generator", "/password-generator/"),
   [("Generate one", "Open the [Password Generator](/password-generator/). It uses your browser's secure random generator, and nothing is sent anywhere. Choose a length of **16 or more** characters and include letters, numbers and symbols."),
    ("Use a password manager", "Store the password in a manager, so you can use a different long password for every account. The one you have to remember is the manager's master password. Make that a long passphrase of several random words."),
    ("Turn on two-factor authentication", "A strong password plus a second factor, ideally an authenticator app or a hardware key, protects you even if one password leaks.")],
   [("A site rejects my symbols", "Some sites limit special characters. Make it longer instead, which matters more than symbols."),
    ("Is a random password better than a clever one?", "Yes. Long and random beats a pattern that attackers can guess.")])

_g("how-to-make-a-vcard-qr-code", "How to make a contact (vCard) QR code for a business card", QR, 3,
   "Let people save your name, phone and email by scanning.", ("vCard QR Code Generator", "/vcard-qr-code-generator/"),
   [("Fill in your details", "Open the [vCard QR Code Generator](/vcard-qr-code-generator/) and enter your name, phone, email and website."),
    ("Generate and download", "Download the code at a large size and put it on your business card or email signature."),
    ("Test", "Scan with iPhone and Android cameras. Both should offer to add the contact.")],
   [("The code is too dense to scan", "Put in fewer fields. Name, phone and email are usually enough."),
    ("Details change often", "A static code cannot be edited. Print a new one when your number changes.")])
