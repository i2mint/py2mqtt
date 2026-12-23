# About this build

This documentation was built on **2026-12-23 21:10 UTC** from commit 8bd8481 on branch main, for **py2mqtt 0.0.2** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 8bd8481c52f5f229329ca559c039ff22554e1263 |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2mqtt        |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2mqtt                                                                |
| Run          | 51438682140                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 8bd8481c52f5f229329ca559c039ff22554e1263 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #894200                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.2, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/py2mqtt && cd py2mqtt
git checkout 8bd8481c52f5f229329ca559c039ff22554e1263
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
