# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Redact a request log before you share it

    **Two-minute practice · Total Adblock Concierge**

    You stopped a shop's sale emails. Another one arrived. A friend can help
    you check your settings without seeing your inbox. What would you show them?

    Use the fictional record below. Leave out real messages and personal details.
    Ticking a box adds that line to the practice note. The exercise won't
    contact the shop or change your settings.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    dates = mo.ui.checkbox(label="May 4 · Opted out of sale emails. May 8 · New sale email.")
    inbox = mo.ui.checkbox(label="Recipient · shopper [at] example [dot] invalid")
    case = mo.ui.checkbox(label="Shop reference · SAMPLE-27")
    link = mo.ui.checkbox(label="Personal unsubscribe link · [hidden]")
    question = mo.ui.checkbox(label="Which email preference should I check next?")
    mo.vstack([mo.md("### Choose what your friend needs"), dates, inbox, case, link, question])
    return case, dates, inbox, link, question


@app.cell(hide_code=True)
def _():
    def practice_note(dates, inbox, case, link, question):
        options = [
            (dates, "I opted out of sale emails on May 4. Another sale email arrived on May 8."),
            (inbox, "Recipient · shopper [at] example [dot] invalid"),
            (case, "Shop reference · SAMPLE-27"),
            (link, "Personal unsubscribe link · [hidden]"),
            (question, "Which email preference should I check next?"),
        ]
        lines = [line for chosen, line in options if chosen]
        if inbox or case or link:
            hint = "Keep the recipient, reference and personal link private. A link may identify your subscription."
        elif not dates:
            hint = "Include the dates so your friend can put the two events in order."
        elif not question:
            hint = "Add the question so your friend knows what you need."
        else:
            hint = "Ready for a friend. Your note explains the timing and the question without identifying the account."
        return lines, hint
    return (practice_note,)


@app.cell(hide_code=True)
def _(case, dates, inbox, link, mo, practice_note, question):
    _lines, _hint = practice_note(
        dates.value, inbox.value, case.value, link.value, question.value
    )
    _preview = "\n\n".join(_lines) or "_Choose a line above to begin._"
    mo.vstack([
        mo.md("### Your practice note"),
        mo.callout(mo.md(_preview), kind="neutral"),
        mo.md(f"**Quick check** · {_hint}"),
    ])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### What stays in your own file?

    Keep the original confirmation and later email privately. Check whether
    the newer message went to a second address or a different mailing list.
    The dates alone can't tell you why it arrived.

    [Which dates and email details to save privately](https://totaladblock.us/privacy-guides/emails-still-arriving-after-unsubscribe#local-evidence-checklist)
    """)
    return


if __name__ == "__main__":
    app.run()
