"""projects.py — DATA ONLY. Edit this file to personalise the site.
1) SITE: your email + links      2) PROJECTS: add a dict to the list = add a page
(pagination, dots and "PROJECT 01 / 05" update automatically)"""

SITE = {
    'name': 'Burhan',
    'email': 'burhancyber9@example.com',          # TODO: replace with your real email
    'github': 'https://github.com/MiaBurhan',   # TODO: confirm your GitHub profile URL
    'linkedin': 'https://www.linkedin.com/in/mian-muhammad-burhan-977512241/',    # TODO: replace with your LinkedIn profile URL
}

# Each project: title, icon (a key of SPRITES), desc, tech list, github, demo.
# demo = None -> no LIVE DEMO button. Delete 'placeholder': True once an entry is real.
PROJECTS = [
    {
        'placeholder': True,
        'title': 'Probability Calculator',
        'icon': 'dice',
        'desc': 'A command-line tool for calculating probabilities of dice roll outcomes using combinatorics and binomial distribution.',
        'tech': ['Python'],                 # TODO: replace
        'github': 'https://github.com/MiaBurhan/dice-probability-calculator.git',         # TODO: replace with this repo's URL
        'demo': 'https://youtu.be/rrUFaeUkHLY',                     # TODO: add a live-dmo URL (optional)
    },
    {
        'placeholder': True,
        'title': 'Smart File Organizer',
        'icon': 'folder',
        'desc': 'A robust, zero-dependency command-line utility that intelligently declutters directories. Built with file safety as a priority, it features SHA-256 duplicate detection, dry-run previews, and a state-managed undo system to ensure you never lose or misplace data.',
        'tech': ['Python'],               # TODO: replace
        'github': 'https://github.com/MiaBurhan/Smart-File-Organizer.git',         # TODO: replace
        'demo': 'https://github.com/MiaBurhan/Smart-File-Organizer/raw/main/dry_run.gif',
    },
    {
        'placeholder': True,
        'title': 'Supabase Auth API',
        'icon': 'lock',
        'desc': 'A secure API that handles user authentication: Sign Up, Log In, Log Out and protects specific routes so they answer only for logged-in users. It uses Supabase Auth as your Identity Provider to manage accounts and issue JSON Web Tokens (JWTs), verify those tokens to guard "user-only" endpoints, document the flow in Swagger UI.',
        'tech': ['Python','Supabase', 'REST API'], # TODO: replace
        'github': 'https://github.com/MiaBurhan/Supabase-Auth-Py.git',         # TODO: replace
        'demo': None,
    },
    {
        'placeholder': True,
        'title': 'Embeddable Widget & Lead-Capture Platform',
        'icon': 'widget',
        'desc': 'A platform that lets customers create embeddable widgets, signup forms, contact forms, call-to-action popovers and install them on any website with a single script tag. When a visitor interacts with the widget, the submission travels back to your backend, where it is validated, protected against abuse, enriched with location data, stored, and shown to the widget\'s owner in a dashboard.',
        'tech': ['Python','Docker', 'Postgres'],  # TODO: replace
        'github': 'https://github.com/MiaBurhan/flyrank-capstone-widgetplatform.git',            # TODO: replace
        'demo': None,
    },
    {
        'placeholder': True,
        'title': 'Restaurant Management System (C++ | DSA Project)',
        'icon': 'cloche',
        'desc': 'A console-based Restaurant Management System built entirely using linear data structures which includes Arrays, Linked Lists, Stacks, and Queues. No trees, graphs, or associative maps are used anywhere in the project, as per the project constraints.',
        'tech': ['C++', 'DSA'],           # TODO: replace
        'github': 'https://github.com/MiaBurhan/DSA-Project-3rd-Semester-.git',         # TODO: replace
        'demo': None,
    },
]

# Pixel-art sprites: rows separated by spaces.
# '#' ice blue · '+' glacier blue · 'a' snow white · '.' empty
_ART = {
    'avatar': '...++++++... ..++++++++.. .++######++. .+########+. .#aaa##aaa#. .#a+a##a+a#. .#aaa##aaa#. '
              '.##########. ..#+####+#.. ...#++++#... ....####.... ..########.. .##########. ############',
    'mail': '############ #a++++++++a# #+a++++++a+# #++a++++a++# #+++a++a+++# #++++aa++++# #++++++++++# ############',
    'dice': '######### #+++++++# #+a+++a+# #+++++++# #+++a+++# #+++++++# #+a+++a+# #+++++++# #########',
    'folder': 'aaaa....... aaaaaaaaaaa a+#######+a a+++++++++a a+++++++++a a+++++++++a a+++++++++a a+++++++++a aaaaaaaaaaa',
    'lock': '..#####.. .#.....#. .#.....#. ######### #+++++++# #+++a+++# #+++a+++# #+++++++# #########',
    'widget': '########### #a#a#a##### ########### #+++++++++# #+#######+# #+++++++++# #+###+aaa+# #+++++++++# ###########',
    'cloche': '.....a..... ...#####... ..#######.. .#########. ########### aaaaaaaaaaa',
    'arrow': '....# ...## ..### .#### ##### .#### ..### ...## ....#',   # points left; main.py mirrors it
}
SPRITES = {name: rows.split() for name, rows in _ART.items()}
