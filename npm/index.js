'use strict';

const SITE_URL = 'https://talariasci.com';
const BETA_SIGNUP_URL = 'https://talariasci.com/signup';

const ABOUT = `\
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

    ${BETA_SIGNUP_URL}

A new project from Scott Clark, founder of SigOpt.
${SITE_URL}

------------------------------------------------------------------
This is a placeholder release that reserves the package name for
the upcoming open-source release. Watch https://talariasci.com.
`;

module.exports = {
  SITE_URL,
  BETA_SIGNUP_URL,
  ABOUT,
  info: () => ABOUT,
};
