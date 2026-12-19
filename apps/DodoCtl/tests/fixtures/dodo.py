"""A dodo file with two tasks, for a trial of DodoCtl in SkillsGestalt: after needs hello."""


def task_hello():
    return {"actions": ["echo hello from doit"], "verbosity": 2}


def task_after():
    return {"actions": ["echo after"], "verbosity": 2}
