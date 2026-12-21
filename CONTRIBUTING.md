# Contributing to fixhunt

Thanks for helping! Bug reports, new presets and better policy rules are all welcome.

## Good first contributions

* **A new preset.** Add a list of repositories to `src/fixhunt/presets.py`, with a short title.
* **A policy the labels get wrong.** Open an issue with a link to the file and the line, and what the label should be. Even better, add the snippet to `tests/test_policy.py` and fix the rule.
* **A scoring idea.** Explain which issues it would move up or down and why.

## Run it

```bash
python -m unittest discover -s tests -t tests
PYTHONPATH=src python -m fixhunt --repo owner/name
```

Changing the web pages? `python scripts/build_site.py site public` builds them from the saved reports into `public/`
without a scan, and the `Web pages` workflow checks them in three browsers on your pull request.

The code uses only the Python standard library and must keep working on Python 3.9. Please keep it that way.

## AI tools

You can use AI tools here. Read and test what you send, and be able to explain every line of it in review.
