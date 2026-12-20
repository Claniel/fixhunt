import unittest

import _path  # noqa: F401
from fixhunt.policy import classify, html_to_text, is_policy_file, mentions_ai, policy_links

TOWNY_TEMPLATE = """## Description
<!-- Describe the change -->

- [ ] In making this pull request, I declare that I have not used an AI toolset to design or code this pull request, and that I am a human who coded this without the help of AI.
"""

ENGINEHUB = """# Contributing

Only submit changes that you have personally reviewed and verified to the best of your ability.

No AI co-authors. While we do not have a hard rule against AI-assisted development, we ask that all code
is vetted by a human contributor before submission.

Write clear prose. Communication should be written by you; do not use AI as a proxy for the conversation.

AI Disclosure. Disclose meaningful AI involvement as part of your pull request description. If the
committed code in your PR is more than 50% directly written by AI, you should disclose your best estimate
of that percentage. PRs that are more than 90% AI generated have a higher chance of being rejected.
"""

GRIEFPREVENTION = """# Contributing

## AI

- AI must follow all instructions in [AGENTS.md](AGENTS.md).

> Reading AI output is extra effort. It's verbose and frequently contains all too plausible nonsense.

> By all means, prompt AI. But don't just relay the output. Read it, understand it, validate it, and then write a response in your own words.
"""

PLAIN = """# Contributing to the plugin

Please maintain the existing code style and send an email to the maintainers if you are unsure.
Use the Daily builds to test. Pull requests need a short description and tests where possible.
AIR blocks and the OpenAPI spec live in the api module.
"""


class PolicyTest(unittest.TestCase):
    def test_towny_forbids(self):
        policy = classify({".github/pull_request_template.md": TOWNY_TEMPLATE})
        self.assertEqual(policy.label, "forbids")
        self.assertEqual(policy.evidence[0].line, 4)
        self.assertIn("I declare", policy.evidence[0].text)

    def test_enginehub_requires_disclosure(self):
        policy = classify({"CONTRIBUTING.md": ENGINEHUB})
        self.assertEqual(policy.label, "disclosure")
        signals = {e.signal for e in policy.evidence}
        self.assertNotIn("forbids", signals, "a rule about conversation or co-author lines is not a ban")

    def test_griefprevention_allows_with_rules(self):
        policy = classify({"CONTRIBUTING.md": GRIEFPREVENTION, "AGENTS.md": "# Agents\n\nRead the code first."})
        self.assertEqual(policy.label, "conditions")
        self.assertTrue(any("own words" in e.text for e in policy.evidence))

    def test_no_policy(self):
        policy = classify({"CONTRIBUTING.md": PLAIN})
        self.assertEqual(policy.label, "none")
        self.assertEqual(policy.evidence, [])
        self.assertEqual(policy.files_checked, ["CONTRIBUTING.md"])

    def test_agent_file_alone(self):
        policy = classify({"CONTRIBUTING.md": PLAIN, "AGENTS.md": "# Guide\n\nRun ./gradlew test before you finish."})
        self.assertEqual(policy.label, "agents")
        self.assertEqual(policy.evidence[0].file, "AGENTS.md")

    def test_false_positives(self):
        for text in ("maintain", "email", "AIR", "Daily", "OpenAPI", "said", "certain", "MAIN"):
            self.assertFalse(mentions_ai(text), text)
        for text in ("Mob AI goals are in the ai package", "the entity AI ticks every second", "villager AI pathfinding"):
            self.assertFalse(mentions_ai(text), text)
        for text in ("AI", "LLM generated code", "ChatGPT", "AI-assisted changes", "Copilot", "large language models"):
            self.assertTrue(mentions_ai(text), text)

    def test_plain_bans(self):
        for text in (
            "We do not accept AI-generated pull requests.",
            "Contributions written by LLMs are not allowed.",
            "Pull requests generated with ChatGPT or similar tools will be closed.",
            "No AI generated code, please.",
        ):
            self.assertEqual(classify({"CONTRIBUTING.md": text}).label, "forbids", text)

    def test_not_a_ban(self):
        for text in (
            "We don't ban AI tools, but you must review the code you submit.",
            "Using AI for code is not prohibited, you are responsible for it.",
        ):
            self.assertEqual(classify({"CONTRIBUTING.md": text}).label, "conditions", text)

    def test_ai_heading_gives_context(self):
        text = "# Contributing\n\n## Use of AI tools\n\nWe do not accept such contributions.\n\n## Style\n\nWe do not accept tabs in code."
        policy = classify({"CONTRIBUTING.md": text})
        self.assertEqual(policy.label, "forbids")
        self.assertEqual([e.line for e in policy.evidence if e.signal == "forbids"], [5])

    def test_misuse_rules_are_not_bans(self):
        geyser = (
            "- When submitting PRs, be transparent about which AI tools were used, and for what purpose.\n"
            "- Pull requests must always be tested by a human before opening, regardless of AI usage.\n\n"
            "Excessive use of misused AI will result in closed PRs or bans from contributing to GeyserMC.\n"
        )
        self.assertEqual(classify({"AI_POLICY.md": geyser}).label, "disclosure")
        bluemap = (
            "## Creating a Pull-Request\n\n### Don't...\n"
            "- ... mainly use AI to generate your code changes.\n"
            "- ... create PR's that only change formatting.\n"
        )
        policy = classify({"CONTRIBUTING.md": bluemap})
        self.assertEqual(policy.label, "conditions")
        self.assertEqual(policy.evidence[0].text, "Do not mainly use AI to generate your code changes.")

    def test_optional_disclosure(self):
        bentobox = (
            "## Code (pull requests)\n\nAnyone contributing can use AI tools. There is no restriction or limitation.\n\n"
            "If you used AI, feel free to tell us, we will assume you did anyway.\n"
        )
        self.assertEqual(classify({"AI_POLICY.md": bentobox}).label, "conditions")
        general = "# Project AI Policy\n\nPRs are always welcome, but if they are rubbish, they will be rejected.\n"
        self.assertEqual(classify({"AI_POLICY.md": general}).label, "conditions")

    def test_disclosure_line_in_pr_description(self):
        plan = 'Add "This PR was generated by AI: {Agent name and version}" to the end of the PR description.'
        self.assertEqual(classify({"AGENTS.md": plan}).label, "disclosure")

    def test_agent_file_title_is_not_an_ai_section(self):
        copilot = "# Copilot Instructions for BentoBox\n\n- Do not submit PRs that only reformat code; they will be rejected.\n"
        self.assertEqual(classify({".github/copilot-instructions.md": copilot}).label, "agents")

    def test_wrapped_lines_are_one_sentence(self):
        text = "# Tools\n\nBe transparent about\nhow AI tools contributed to your work.\n"
        policy = classify({"CONTRIBUTING.md": text})
        self.assertEqual(policy.label, "disclosure")
        self.assertEqual(policy.evidence[0].line, 3)
        self.assertIn("how AI tools contributed", policy.evidence[0].text)

    def test_code_blocks_are_ignored(self):
        text = "# Build\n\n```\n# we do not accept AI code\n```\n"
        self.assertEqual(classify({"CONTRIBUTING.md": text}).label, "none")

    def test_policy_files_and_links(self):
        for name in ("CONTRIBUTING.md", "contributing.rst", "AGENTS.md", "CLAUDE.md", "copilot-instructions.md",
                     "pull_request_template.md", "AI_POLICY.md", ".cursorrules"):
            self.assertTrue(is_policy_file(name), name)
        for name in ("README.md", "CODE_OF_CONDUCT.md", "build.gradle", "maintainers.md"):
            self.assertFalse(is_policy_file(name), name)
        links = policy_links("See https://enginehub.org/contributing and https://example.com/logo.png and https://x.org/docs/guidelines.")
        self.assertEqual(links, ["https://enginehub.org/contributing", "https://x.org/docs/guidelines"])

    def test_html_to_text(self):
        page = "<html><head><style>p{}</style></head><body><nav>menu</nav><h2>AI Disclosure</h2><p>Disclose AI use.</p></body></html>"
        text = html_to_text(page)
        self.assertIn("## AI Disclosure", text)
        self.assertNotIn("menu", text)
        self.assertEqual(classify({"page": text}).label, "disclosure")


if __name__ == "__main__":
    unittest.main()
