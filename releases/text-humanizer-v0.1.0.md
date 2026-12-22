# Text Humanizer 0.1.0

The humanizer has a new method, written from scratch. It fits on one page and an agent follows it directly, in one step.

- Three depths, chosen from the request: errors only, clearer, rewrite.
- Before rewriting it lists what must survive, then tells the text again from that list. Nothing is added: no thanks, promise, feeling or closing line that the source does not have.
- The result comes first, in full, followed by at most three lines: what changed on purpose and what only the author can check.
- With a file, it shows the result and asks whether to overwrite it, save a copy or leave it.
- Registers, the pattern catalogue, the Italian profile and the quality score are gone. No text or licence of another project is carried.

- Moves text-humanizer from commit c4d8276 to commit 39c5db0.
- Removes the instructions file reader-editing.md.
- The catalog is 1 capability from 1 input.

Released from `text-humanizer.mp` (SHA-256 `d107ee0c58bfdce6c9def4419ab0bebb84cde0c6ad5e4d86dc7ca9053da9fedd`) as pushed to acaprino/text-humanizer at commit `2228506af045d421db033760a5c840699bc8db3c`; the store was written by Mukade at commit `da9a3364ee2f5169f04e7e2c20011b1fa0adb786`.
