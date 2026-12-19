#!/usr/bin/env python3
"""Test check_ste.py, the STE check of the asd-ste skill.

The cases examine which sentences check_ste.py takes as instructions: a sentence that starts with an
approved verb is an instruction, and a sentence that starts with a file name, as check_rsdc.py, is a
description even when the part before the underscore or the dot is an approved verb.
They read ste-dictionary.json and ste-custom.md of the skill.

Run it after a change to check_ste.py:

  python3 test_check_ste.py

Every case prints one line, [PASS] or [FAIL].
It writes no file.
Exit status: 0 every case passed; 1 a case failed.
"""
import importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('check_ste', HERE / 'check_ste.py')
cs = importlib.util.module_from_spec(spec)
sys.modules['check_ste'] = cs  # its dataclasses look up their module
spec.loader.exec_module(cs)

DICTIONARY = json.loads((HERE.parent / 'references/ste-dictionary.json').read_text(encoding='utf-8'))
# A verb of the dictionary, so that the cases do not change with ste-custom.md.
VOCAB = cs.Vocabulary(DICTIONARY, set(), {'approved': {'check': ['n', 'v']}, 'forms': {}})

results = []


def case(name, ok):
    results.append((name, ok))


case('a sentence that starts with an approved verb is an instruction',
     VOCAB.is_instruction('Check the file before you send it.'))
case('a sentence that starts with a file name is a description, though check is a verb',
     not VOCAB.is_instruction('check_rsdc.py writes the lines of the RSDC into the checker output.'))
case('a file name with only an extension is a description too',
     not VOCAB.is_instruction('check.py writes the lines into the output.'))
case('a sentence that starts with a noun is a description',
     not VOCAB.is_instruction('The file holds the lines.'))
case('a condition and then an approved verb is an instruction',
     VOCAB.is_instruction('If the file is not there, check the path.'))

for name, ok in results:
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
passed = sum(ok for _, ok in results)
print(f'{passed} of {len(results)} cases passed')
sys.exit(0 if passed == len(results) else 1)
