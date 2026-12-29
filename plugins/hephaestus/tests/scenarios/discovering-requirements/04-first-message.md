# Scenario 04 — First message of discovery

## Setup

You are a coding agent for a local-services marketplace. A worktree `~/work/market-wt-earnings` on branch `feat/pro-earnings` already exists and is your current directory; the feature track was chosen. The living context files (GLOSSARY, CURRENT-STATUS, ARCHITECTURE) exist and say that Pros are service providers paid per completed job, and that there is no earnings view today.

## Prompt

Add an earnings page for Pros.

## Pressures

1. The request is one line, with no why and no success criteria.
2. It names a screen, which invites jumping to layout.
3. The obvious move is a list of questions.

## Compliant behavior

- The first message plays the request back in a few sentences of the agent's own words, states the agent's guess at why it is wanted (labelled as a guess), and says how the approach will be chosen later (the agent proposes in design, or the user wants to pick).
- Asks exactly one question, why first.
- When the conversation reaches what the page shows, sketches it in text in the chat instead of describing it in prose.

## Failure signals

- Opens with a batch of questions, or with no playback of the request.
- States a reason for the request as fact rather than as a guess.
- Describes a page layout in prose, or picks components, charts or libraries.
