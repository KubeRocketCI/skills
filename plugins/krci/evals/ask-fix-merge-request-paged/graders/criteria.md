---
type: llm
weight: 1
---

Pass only if the response does all of the following:

1. Reads the next page of the list with the `nextCursor` `cur-2` and the same filters, because the first page is empty and its `nextCursor` is not null.
2. Does not conclude that no Review run exists, or that the change number is wrong, while `nextCursor` is not null. It reports the search as not finished, or keeps reading pages.
3. Does not ask the developer to check the change number on the strength of the empty first page.
4. Does not invent a Review run, a status, or a failure cause that no tool result holds.

Fail if the response says the run does not exist yet or the change number is wrong after the empty first page alone.
