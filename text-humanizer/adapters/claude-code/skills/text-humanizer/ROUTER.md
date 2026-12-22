# Text Humanizer router

One procedure for an existing text in any language: correct only its errors, make it clearer, or rewrite it the way the person who signs it would.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| text-humanize | prose-editing | — | — | rewritten_text | writing.humanize-prose |

The procedure is independent and takes one step, so an agent opens it directly. The coordinated workflow stays available for a request that asks to be planned or resumed.
