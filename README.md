# devtool-py-unified-diff-stats — Unified Git Patch Parser, Risk Scorer & Hunk Reviewer CLI

> Parses unified git diffs into structured file/hunk AST objects, calculates churn metrics, flags sensitive auth/migration paths, and scores PR review risk.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses unified git diffs into structured file/hunk AST objects, calculates churn metrics, flags sensitive auth/migration paths, and scores PR review risk.

**AR (محلل فروقات الكود Git Diff ومقيّم مخاطر المراجعة البرمجية):** يفكك ملفات Git Diff لحساب حجم التعديلات وتنبيه المراجع عند المساس بملفات الصلاحيات أو قواعد البيانات الحساسة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-unified-diff-stats.git
cd devtool-py-unified-diff-stats
git diff main...HEAD | python core.py
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-unified-diff-stats)
