"""Ready made lists of projects to scan.

A plain "owner/name" string is a GitHub repository. A dict names a project on
another tracker, with the same fields as the command line options.

A preset can also have a "search": a GitHub repository search run once per
language, where {language} is the language and {since} is the date
"pushed_days" ago. "limit" is how many repositories each search takes.

Or "bounties": True, a search for paid bounties on GitHub issues instead of a
list of projects (see bounties.py).

Or a "following" walk, like --following-of: "seeds" are the people to start
from, and "depth", "max_people", "limit", "min_stars", "with_followers" and
"with_stars" work like the command line options (which win when given).
"""

PRESETS = {
    "minecraft": {
        "title": "Minecraft server plugins and tools",
        "targets": [
            "EssentialsX/Essentials",
            "LuckPerms/LuckPerms",
            "ViaVersion/ViaVersion",
            "ViaVersion/ViaBackwards",
            "dmulloy2/ProtocolLib",
            "GeyserMC/Geyser",
            "GeyserMC/Floodgate",
            "PlayPro/CoreProtect",
            "TownyAdvanced/Towny",
            "GriefPrevention/GriefPrevention",
            "CitizensDev/Citizens2",
            "AuthMe/AuthMeReloaded",
            "plan-player-analytics/Plan",
            "lucko/spark",
            "DiscordSRV/DiscordSRV",
            "DecentSoftware-eu/DecentHolograms",
            "SkinsRestorer/SkinsRestorer",
            "NEZNAMY/TAB",
            "BlueMap-Minecraft/BlueMap",
            "pop4959/Chunky",
            "Multiverse/Multiverse-Core",
            "BentoBoxWorld/BentoBox",
            "PlaceholderAPI/PlaceholderAPI",
            "IntellectualSites/FastAsyncWorldEdit",
            "IntellectualSites/PlotSquared",
            "EngineHub/WorldEdit",
            "EngineHub/WorldGuard",
            "PaperMC/Paper",
            "PaperMC/Velocity",
            "mcMMO-Dev/mcMMO",
        ],
    },
    "newcomers": {
        "title": "Newcomer friendly projects outside GitHub",
        "days": 730,
        "targets": [
            {"source": "gitlab", "host": "gitlab.gnome.org", "project": "GNOME/gnome-calendar", "labels": ["4. Newcomers"]},
            {"source": "gitlab", "host": "gitlab.gnome.org", "project": "GNOME/gnome-text-editor"},
            {"source": "gitlab", "host": "gitlab.com", "project": "inkscape/inbox"},
            {"source": "gitea", "host": "codeberg.org", "project": "forgejo/forgejo", "labels": ["good first issue"]},
            {"source": "gitea", "host": "codeberg.org", "project": "Codeberg/pages-server"},
            {"source": "bugzilla", "host": "bugzilla.mozilla.org", "product": "Firefox", "keywords": ["good-first-bug"], "max_issues": 100},
            {"source": "bugzilla", "host": "bugzilla.mozilla.org", "product": "Core", "keywords": ["good-first-bug"], "max_issues": 100},
            {"source": "bugzilla", "host": "bugs.kde.org", "name": "KDE junior jobs", "keywords": ["junior-jobs"]},
            {"source": "bugzilla", "host": "bugs.kde.org", "product": "okular"},
            {
                "source": "jira",
                "host": "issues.apache.org/jira",
                "name": "Apache newcomer bugs",
                "jql": "resolution = Unresolved AND issuetype = Bug AND "
                "labels in (newbie, beginner, beginners, starter, easy, \"newbie++\") ORDER BY updated DESC",
            },
            {"source": "jira", "host": "issues.apache.org/jira", "project": "KAFKA"},
            {"source": "launchpad", "project": "neutron", "labels": ["low-hanging-fruit"]},
            {"source": "launchpad", "project": "horizon"},
        ],
    },
    "popular": {
        "title": "Popular projects that ask for help",
        "targets": [],
        "search": {
            "query": "language:{language} stars:>3000 help-wanted-issues:>2 pushed:>{since} archived:false",
            "languages": ["Python", "TypeScript", "JavaScript", "Go", "Rust", "Java", "Kotlin", "C++", "C#", "PHP"],
            "pushed_days": 14,
            "limit": 8,
        },
    },
    "people": {
        "title": "Projects found through who follows whom",
        "targets": [],
        # Long time maintainers in five ecosystems who follow hundreds of other developers:
        # Node.js and Fastify, CPython and Pillow, Rust, Go and Vim, Vite and Vue.
        "following": {
            "seeds": ["@mcollina", "@hugovk", "@steveklabnik", "@mattn", "@antfu"],
            "depth": 2,
            "max_people": 40,
            "limit": 20,
            "min_stars": 200,
            "with_stars": True,
        },
    },
    "bounties": {
        "title": "Paid bounties on GitHub issues, with scams filtered out",
        "targets": [],
        # Not a list of projects: searches GitHub for issues with a bounty (see bounties.py).
        "bounties": True,
    },
}
