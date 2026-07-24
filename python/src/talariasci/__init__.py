"""Placeholder package for Talaria Scientific (https://talariasci.com).

This release reserves the ``talariasci`` name on PyPI ahead of the
open-source release. Run ``talariasci`` (or ``python -m talariasci``)
to see what Talaria Scientific is and how to join the private beta.
"""

__version__ = "0.0.1"

SITE_URL = "https://talariasci.com"
BETA_SIGNUP_URL = "https://talariasci.com/signup"

ABOUT = f"""\
Talaria Scientific
Science at the speed of thought.

We're building a multi-agent harness for computational science,
tooling that turns a 10x researcher into a 100x researcher the way
agentic coding did for software engineers over the last 3 years.

The slow, expensive part of research is undifferentiated work in
data wrangling, sysadmin, and validation. We make that part fast,
with the scientist in the loop and HPC as the guardrail. It is a
mech suit for the researcher, not an auto-scientist that replaces
you.

We believe research tooling should be open, and that integrity
belongs in the design, not bolted on after. The product will be
open source and we are building in the open: real code lands at
launch (SC26 + NeurIPS, Nov-Dec 2026); the thinking is at
https://talariasci.com/blog now.

Talaria is in PRIVATE BETA with a small group of researchers.
Request access if you run computational experiments (PDEs,
optimization, anything that validates on a single GPU) and want in:

    {BETA_SIGNUP_URL}

A new project from Scott Clark, founder of SigOpt.
{SITE_URL}

------------------------------------------------------------------
This is a placeholder release that reserves the package name for
the upcoming open-source release. Watch https://talariasci.com.
"""


def info() -> str:
    """Return the Talaria Scientific banner (site copy + beta link)."""
    return ABOUT


def main() -> None:
    """CLI entry point: print the banner."""
    print(ABOUT)
