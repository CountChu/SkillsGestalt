"""The detect-secrets plugin of the scan secrets of publish_snapshot.py: a password that a note writes in its text.

The plugins of detect-secrets find keys and tokens by their form, and a password only in a quoted value of
code or a setting. A note writes a password as text, in English or in Chinese, with no quotes, as in a list
item that gives an account and its password, or in the option of a command line. NotePasswordDetector finds it
by the word before it, never by the password itself: no file has to know a password to find it.

A value that starts with ( < or { is a placeholder, such as "(removed; ask the team)" or "<your password>",
and is not a finding. publish_snapshot.py loads this file by its path; it is not run by itself.
"""
import re

from detect_secrets.plugins.base import RegexBasedDetector

# The words before a password, and what comes between the word and the value.
WORD = r'(?:password|passwd|pwd|密碼|口令)'
BETWEEN = r'\s*(?:[:=：]|是)\s*'


class NotePasswordDetector(RegexBasedDetector):
    """A password after a word such as password or its Chinese words, or in a /pass: option."""
    secret_type = 'Note Password'
    denylist = [
        # the word, then a separator, then the value up to a space, a quote or a backtick
        re.compile(r'(?i)' + WORD + BETWEEN + r'["\']?([^\s"\'`(<{]\S*?)["\'`]?(?=\s|$)'),
        # an option of a command line, such as cmdkey /pass:<value> or net use /password:<value>
        re.compile(r'(?i)/pass(?:word)?:([^\s"\'`(<{][^\s"\'`]*)'),
    ]
