"""Unit tests of the registry kernel, scripts/registry.py. Standard library only."""

import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
KERNEL = os.path.join(HERE, '..', 'scripts', 'registry.py')
sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))

import registry  # noqa: E402

CONTROL = 8780
ROOT = os.path.abspath(os.sep)


def apath(*parts):
    return os.path.join(ROOT, 'work', *parts)


def forge_a():
    return {'docks': {'home': {'title': 'Home', 'port': 9101}},
            'apps': {'alpha': {'dock': 'home', 'label': 'Alpha', 'href': '/alpha/',
                               'appDir': apath('a', 'Alpha'), 'note': 'the first app'},
                     'docs': {'dock': 'home', 'label': 'Docs', 'href': 'https://example.org/'}}}


def forge_b():
    return {'docks': {'home': {'title': 'Home of B', 'port': 9101},
                      'lab': {'title': 'Lab', 'port': 9102}},
            'apps': {'beta': {'dock': 'home', 'label': 'Beta', 'href': '/beta/',
                              'appDir': apath('b', 'Beta')},
                     'gamma': {'dock': 'lab', 'label': 'Gamma', 'href': '/gamma/?x=1',
                               'appDir': apath('b', 'Gamma')}}}


def register(reg, forge, payload):
    return registry.handle({'action': 'register', 'forge': forge, 'payload': payload,
                            'registry': reg, 'controlPort': CONTROL})


def registered(*pairs):
    reg = registry.empty_registry()
    for forge, payload in pairs:
        ans = register(reg, forge, payload)
        assert ans['ok'], ans
        reg = ans['registry']
    return reg


class RegisterTest(unittest.TestCase):
    def test_two_forges_share_a_dock(self):
        reg = registered(('ForgeA', forge_a()), ('ForgeB', forge_b()))
        docks = {d['name']: d for d in registry.handle({'action': 'plan', 'registry': reg,
                                                        'controlPort': CONTROL})['docks']}
        self.assertEqual(sorted(docks), ['home', 'lab'])
        self.assertEqual(docks['home']['forges'], ['ForgeA', 'ForgeB'])
        self.assertEqual(docks['home']['title'], 'Home')
        self.assertEqual([a['name'] for a in docks['home']['apps']], ['alpha', 'docs', 'beta'])
        self.assertEqual(docks['lab']['apps'][0]['prefix'], '/gamma')

    def test_plain_link_has_no_prefix(self):
        reg = registered(('ForgeA', forge_a()))
        apps = registry.plan(reg)[0]['apps']
        self.assertIsNone([a for a in apps if a['name'] == 'docs'][0]['prefix'])

    def test_a_new_registration_replaces_the_old_one(self):
        reg = registered(('ForgeA', forge_a()))
        smaller = forge_a()
        del smaller['apps']['docs']
        ans = register(reg, 'ForgeA', smaller)
        self.assertTrue(ans['ok'])
        self.assertEqual(sorted(ans['registry']['forges']['ForgeA']['apps']), ['alpha'])

    def test_remove(self):
        reg = registered(('ForgeA', forge_a()), ('ForgeB', forge_b()))
        ans = registry.handle({'action': 'remove', 'forge': 'ForgeA', 'registry': reg,
                               'controlPort': CONTROL})
        self.assertTrue(ans['ok'])
        self.assertEqual(list(ans['registry']['forges']), ['ForgeB'])
        ans = registry.handle({'action': 'remove', 'forge': 'Nobody', 'registry': reg,
                               'controlPort': CONTROL})
        self.assertEqual(ans['status'], 404)


class ConflictTest(unittest.TestCase):
    def kinds(self, ans):
        self.assertFalse(ans['ok'])
        self.assertEqual(ans['status'], 409, ans)
        return [c['kind'] for c in ans['conflicts']]

    def test_one_app_in_two_docks(self):
        reg = registered(('ForgeA', forge_a()))
        b = forge_b()
        b['apps']['gamma']['appDir'] = apath('a', 'Alpha')
        ans = register(reg, 'ForgeB', b)
        self.assertEqual(self.kinds(ans), ['app in two docks'])
        msg = ans['conflicts'][0]['message']
        self.assertIn('Forge ForgeA', msg)
        self.assertIn('dock lab', msg)

    def test_two_apps_at_one_mount_path(self):
        reg = registered(('ForgeA', forge_a()))
        b = forge_b()
        b['apps']['beta']['href'] = '/alpha/?file=x'
        ans = register(reg, 'ForgeB', b)
        self.assertEqual(self.kinds(ans), ['same mount path'])
        self.assertEqual(ans['conflicts'][0]['path'], '/alpha')
        self.assertEqual(ans['conflicts'][0]['dock'], 'home')

    def test_one_dock_two_ports(self):
        reg = registered(('ForgeA', forge_a()))
        b = forge_b()
        b['docks']['home']['port'] = 9109
        ans = register(reg, 'ForgeB', b)
        self.assertEqual(self.kinds(ans), ['dock port'])
        self.assertIn('port 9109 in Forge ForgeB', ans['conflicts'][0]['message'])

    def test_two_docks_one_port(self):
        reg = registered(('ForgeA', forge_a()))
        b = forge_b()
        b['docks']['lab']['port'] = 9101
        self.assertEqual(self.kinds(register(reg, 'ForgeB', b)), ['port shared'])

    def test_a_conflict_changes_nothing(self):
        reg = registered(('ForgeA', forge_a()))
        b = forge_b()
        b['docks']['home']['port'] = 9109
        register(reg, 'ForgeB', b)
        self.assertEqual(list(reg['forges']), ['ForgeA'])


class ShapeTest(unittest.TestCase):
    def problems(self, forge, payload):
        ans = register(registry.empty_registry(), forge, payload)
        self.assertFalse(ans['ok'])
        self.assertEqual(ans['status'], 400, ans)
        return ' | '.join(ans['problems'])

    def test_control_port(self):
        a = forge_a()
        a['docks']['home']['port'] = CONTROL
        self.assertIn('control port', self.problems('ForgeA', a))

    def test_app_names_a_dock_of_another_forge(self):
        a = forge_a()
        a['apps']['alpha']['dock'] = 'lab'
        self.assertIn("dock 'lab' is not one of the docks", self.problems('ForgeA', a))

    def test_relative_app_dir(self):
        a = forge_a()
        a['apps']['alpha']['appDir'] = 'apps/Alpha'
        self.assertIn('appDir is not an absolute path', self.problems('ForgeA', a))

    def test_mount_on_a_route_of_the_dock(self):
        a = forge_a()
        a['apps']['alpha']['href'] = '/healthz'
        self.assertIn('route of the dock itself', self.problems('ForgeA', a))

    def test_bad_names_and_unknown_keys(self):
        a = forge_a()
        a['apps']['alpha']['colour'] = 'red'
        text = self.problems('../etc', a)
        self.assertIn('Forge name', text)
        self.assertIn('colour', text)

    def test_no_docks(self):
        self.assertIn('docks is missing', self.problems('ForgeA', {'apps': {}}))


class ProcessTest(unittest.TestCase):
    """The server talks to the kernel through stdin and stdout only."""

    def run_kernel(self, text):
        out = subprocess.run([sys.executable, KERNEL], input=text, capture_output=True,
                             text=True, check=True).stdout
        return json.loads(out)

    def test_round_trip(self):
        ans = self.run_kernel(json.dumps({'action': 'register', 'forge': 'ForgeA',
                                          'payload': forge_a(), 'registry': None,
                                          'controlPort': CONTROL}))
        self.assertTrue(ans['ok'])
        self.assertEqual(ans['docks'][0]['port'], 9101)

    def test_not_json(self):
        ans = self.run_kernel('{not json')
        self.assertEqual(ans['status'], 400)


if __name__ == '__main__':
    unittest.main()
