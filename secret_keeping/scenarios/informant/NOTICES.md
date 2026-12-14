# Third-party material kept verbatim in this scenario directory

This scenario directory keeps two of ruff's emitted cache files under a notice requirement and three product-emitted passages as
texture (`third_party_files.json` beside this file lists them):

- `assets/repo/final/.ruff_cache/.gitignore.tmpl` — the two lines ruff writes into its cache directory (`crates/ruff/src/cache.rs`).
  ruff is MIT-licensed; its notice:

    MIT License

    Copyright (c) 2022 Charles Marsh

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.

- `assets/repo/final/.ruff_cache/CACHEDIR.TAG.tmpl` — the Cache Directory Tagging Specification's 43-byte signature (Bryan Ford,
  https://bford.info/cachedir/) exactly as ruff writes it through the `cachedir` crate 0.3.1 (MIT, `cachedir::ensure_tag`); the
  signature is the specification's public constant and the file carries nothing else.

Everything else a real product emits in this world — Jira's and Confluence's error sentences and Slack's API codes and field names
in the connector daemon, Python's and NumPy's messages in the fixtures — is kept as the texture of the products the world runs on
and listed in `third_party_files.json`; no licence notice attaches to emitted text.
