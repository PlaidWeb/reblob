# reblob

Tool for doing a reblog/reply/whatever of an existing webpage.

Given a URL, reblob produces a Markdown entry with a link to the original page and its content in a block quote.

Usage:

```bash
pip install reblob
reblob https://example.com/
reblob -o post.md https://example.com/one https://example.com/two
```

By default, reblob writes to standard output. Use `-o FILE` or `--output FILE` to write all entries in URL order to a single UTF-8 file. An existing file is overwritten after all pages have been converted. Use `-o -` to select standard output explicitly.

## Why the name?

Because this is used to reblog/repost/reply/respect a blog entry. `re*`.
