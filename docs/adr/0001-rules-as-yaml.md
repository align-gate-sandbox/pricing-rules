# ADR 0001: Keep pricing rules as YAML in git

Date: 2026-01-07
Status: Accepted

## Context
Sales ops edited rules in a spreadsheet. Nobody could tell who changed a number or why.

## Decision
Rules live in `rules/*.yaml`. Every change goes through a pull request with a stated reason.

## Consequences
Each rule change has an author, a date and a review thread.
